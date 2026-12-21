#!/usr/bin/env python3
"""fyp - audit retensi MP4 hasil render: cari 'detik mati' tempat penonton cenderung swipe.

Pemakaian:
  python3 retention_check.py hasil.mp4 [--edl edl.json] [--intro 1.0] [--max-dur 120] [--json laporan.json]
  --intro: durasi intro thumbnail di awal (dtk). Frame akhir dibandingkan dengan frame pertama SETELAH intro.

Yang diperiksa (exit code 1 bila ada yang melanggar):
  1. Frame pertama (t=0) tidak kosong/hitam dan sudah ada suara dalam 0,5 dtk pertama.
  2. Tidak ada jendela visual statis > MAX_STATIC dtk (selisih antar frame ~0).
  3. Tidak ada hening audio > MAX_SILENCE dtk (di mana pun, termasuk akhir video).
  4. Akhir video tidak fade ke hitam dan frame akhir mirip frame awal (loop mulus).
  5. Durasi total <= --max-dur dtk (default 120; video panjang di atas 1 menit diperbolehkan, tapi tiap detik tetap harus berisi).
  6. (opsional, dengan --edl) jarak antar event overlay <= MAX_EVENT_GAP dtk.
"""
import argparse, json, subprocess, sys
import numpy as np

MAX_STATIC, MAX_SILENCE, MAX_DUR, MAX_EVENT_GAP = 1.2, 0.45, 120.0, 2.2
FPS, SR = 8, 8000
STATIC_THR = 0.9      # rata-rata |selisih| piksel (0-255) di bawah ini dianggap diam
SILENCE_DB = -48.0

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, check=True).stdout

def duration(path):
    out = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.decode().strip())

def load_frames(path):
    w, h = 72, 128
    raw = sh(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={w}:{h}:flags=area",
              "-pix_fmt", "gray", "-f", "rawvideo", "-"])
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    return a

def load_audio(path):
    raw = sh(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

def runs(flags, step, min_len):
    """Kembalikan [(mulai, akhir)] untuk deretan True yang lebih panjang dari min_len dtk."""
    out, s = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and s is None: s = i
        if not f and s is not None:
            if (i - s) * step >= min_len: out.append((round(s * step, 2), round(i * step, 2)))
            s = None
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--edl"); ap.add_argument("--json")
    ap.add_argument("--intro", type=float, default=0.0); ap.add_argument("--max-dur", type=float, default=MAX_DUR)
    a = ap.parse_args()
    rep, bad = {}, []
    dur = duration(a.video); rep["durasi"] = round(dur, 2)
    fr = load_frames(a.video); au = load_audio(a.video)

    # 5. durasi
    if a.intro > 3.05: bad.append(f"Intro thumbnail {a.intro:.2f} dtk > 3 dtk: pendekkan.")
    if dur > a.max_dur: bad.append(f"Durasi {dur:.1f} dtk > {a.max_dur:.0f} dtk: potong naskah/adegan.")

    # 1. detik 0
    f0 = fr[0]
    if f0.std() < 12 or f0.mean() < 18:
        bad.append("Frame pertama kosong/gelap: taruh hook + ilustrasi penuh sejak t=0.")
    n05 = int(0.5 * SR); rms0 = float(np.sqrt(np.mean(au[:n05] ** 2) + 1e-12))
    if 20 * np.log10(rms0 + 1e-9) < SILENCE_DB:
        bad.append("Tidak ada suara di 0,5 dtk pertama: mulai VO/SFX pada t=0.")

    # 2. visual statis
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    st = runs(d < STATIC_THR, 1 / FPS, MAX_STATIC); rep["visual_statis"] = st
    for s, e in st: bad.append(f"Visual nyaris diam {s}-{e} dtk: tambah event/gerak (zoom punch, coretan, kartu, transisi).")

    # 3. hening audio
    blk = int(0.1 * SR); n = len(au) // blk
    db = 20 * np.log10(np.sqrt((au[: n * blk].reshape(n, blk) ** 2).mean(axis=1)) + 1e-9)
    si = runs(db < SILENCE_DB, 0.1, MAX_SILENCE); rep["hening_audio"] = si
    for s, e in si: bad.append(f"Hening audio {s}-{e} dtk: isi VO/SFX/ambient (jangan ada dead air).")

    # 4. akhir video
    last = fr[-1]; mid = fr[len(fr) // 2]
    if last.mean() < 0.5 * max(mid.mean(), 1):
        bad.append("Akhir video fade ke gelap: set fade_out 0 supaya loop mulus.")
    ref = fr[min(len(fr) - 1, int(a.intro * FPS) + 1)]; loop = float(np.abs(fr[-1] - ref).mean()); rep["selisih_frame_akhir_awal"] = round(loop, 1)
    if loop > 35: bad.append(f"Frame akhir beda jauh dari frame awal ({loop:.0f}): rancang penutup yang nyambung ke hook (loop).")

    # 6. celah event dari EDL
    if a.edl:
        edl = json.load(open(a.edl)); ts = sorted(float(o["t"]) for o in edl.get("overlays", []) if "t" in o)
        ts = [0.0] + ts + [dur]; gaps = [(round(x, 2), round(y, 2)) for x, y in zip(ts, ts[1:]) if y - x > MAX_EVENT_GAP]
        rep["celah_event"] = gaps
        for s, e in gaps: bad.append(f"Tidak ada event overlay {s}-{e} dtk (> {MAX_EVENT_GAP} dtk).")

    rep["masalah"] = bad
    print(f"Durasi {dur:.1f} dtk | selisih frame akhir-awal {loop:.1f}")
    print("LOLOS: tidak ada detik mati." if not bad else "PERLU DIPERBAIKI:")
    for b in bad: print(" -", b)
    if a.json: json.dump(rep, open(a.json, "w"), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
