#!/usr/bin/env python3
"""Mix voiceover + sidechain-ducked ambient BGM & Foley, master to -14 LUFS (no scipy)."""
import argparse
import os
import subprocess
import tempfile
import wave
import numpy as np

SR = 48000


def read_audio_stereo(path: str, target_len: int) -> np.ndarray:
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        tmp = tf.name
    try:
        subprocess.run([
            "ffmpeg", "-y", "-i", path, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", tmp
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with wave.open(tmp, "rb") as wf:
            raw = wf.readframes(wf.getnframes())
        data = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
        data = data.reshape(-1, 2)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    out = np.zeros((target_len, 2), dtype=np.float64)
    n = min(len(data), target_len)
    out[:n] = data[:n]
    return out


def add_stereo(buf: np.ndarray, start_s: float, sig: np.ndarray, gain: float = 1.0, pan: float = 0.0):
    i0 = int(max(0, round(start_s * SR)))
    n = min(len(sig), len(buf) - i0)
    if n <= 0:
        return
    left = gain * np.cos((pan + 1.0) * np.pi / 4.0)
    right = gain * np.sin((pan + 1.0) * np.pi / 4.0)
    buf[i0 : i0 + n, 0] += sig[:n] * left
    buf[i0 : i0 + n, 1] += sig[:n] * right


def synth_bgm(n_samples: int) -> np.ndarray:
    dur = n_samples / SR
    t = np.linspace(0, dur, n_samples, endpoint=False)
    buf = np.zeros((n_samples, 2), dtype=np.float64)
    palette = [
        [146.83, 220.00, 293.66, 349.23],
        [174.61, 220.00, 261.63, 349.23],
        [130.81, 196.00, 261.63, 329.63],
        [146.83, 196.00, 293.66, 392.00],
        [174.61, 261.63, 329.63, 440.00],
        [146.83, 220.00, 293.66, 392.00],
    ]
    seg = max(6.0, dur / len(palette))
    for i, freqs in enumerate(palette):
        start = i * seg
        length = min(seg + 1.0, dur - start)
        if length <= 0.5:
            break
        n = int(SR * length)
        lt = np.linspace(0, length, n, endpoint=False)
        env = np.minimum(lt / 1.5, 1.0) * np.minimum((length - lt) / 1.5, 1.0)
        for idx, f in enumerate(freqs):
            det = 1.0 + (idx - 1.5) * 0.0018
            sig = (0.55 * np.sin(2 * np.pi * f * lt) + 0.25 * np.sin(2 * np.pi * f * det * lt + 0.4)) * env * 0.045
            pan = -0.35 + (idx / max(1, len(freqs) - 1)) * 0.7
            add_stereo(buf, start, sig, gain=1.0, pan=pan)

    rng = np.random.default_rng(407)
    smooth = np.convolve(rng.standard_normal(n_samples), np.ones(180) / 180.0, mode="same")
    lfo = 0.7 + 0.3 * np.sin(2 * np.pi * 0.1 * t)
    buf[:, 0] += smooth * 0.02 * lfo
    buf[:, 1] += np.roll(smooth, 240) * 0.02 * lfo
    buf *= (np.minimum(t / 1.0, 1.0) * np.minimum((dur - t) / 1.5, 1.0))[:, None]
    return buf


def sfx_whoosh(dur=0.45):
    rng = np.random.default_rng(11)
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    return np.convolve(rng.standard_normal(n), np.ones(45) / 45.0, mode="same") * (np.sin(np.pi * t / dur) ** 1.6) * 0.22


def sfx_chime(freq=587.33, dur=1.6):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    return (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 1.5 * t)) * (np.exp(-t * 2.8) * np.minimum(t / 0.012, 1.0)) * 0.09


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vo", default=None, help="Path to voiceover MP3/WAV (optional)")
    ap.add_argument("--dur", type=float, required=True, help="Total duration in seconds")
    ap.add_argument("--out", required=True, help="Output mastered WAV path")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    n_samples = int(round(args.dur * SR))
    bgm = synth_bgm(n_samples)

    if args.vo and os.path.exists(args.vo):
        vo = read_audio_stereo(args.vo, n_samples)
        vo_env = np.abs(vo).mean(axis=1)
        win = int(SR * 0.18)
        vo_smooth = np.convolve(vo_env, np.ones(win) / win, mode="same")
        duck = np.where(vo_smooth > 0.015, 0.35, 1.0)
        duck = np.convolve(duck, np.ones(int(SR * 0.25)) / int(SR * 0.25), mode="same")
        bgm *= duck[:, None]
        mix = vo + bgm
    else:
        mix = bgm

    add_stereo(mix, 0.1, sfx_whoosh(), gain=0.55)
    add_stereo(mix, max(1.0, args.dur - 6.5), sfx_chime(659.25, 1.8), gain=0.7)

    peak = np.max(np.abs(mix))
    if peak > 0.96:
        mix = mix * (0.96 / peak)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        raw_wav = tf.name
    try:
        pcm = (np.clip(mix, -1.0, 1.0) * 32767.0).astype(np.int16)
        with wave.open(raw_wav, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(pcm.tobytes())
        subprocess.run([
            "ffmpeg", "-y", "-i", raw_wav,
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le",
            args.out,
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        if os.path.exists(raw_wav):
            os.remove(raw_wav)
    print(f"Mastered audio OK: {args.out}")


if __name__ == "__main__":
    main()
