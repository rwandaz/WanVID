"""Validasi 1 perintah untuk hasil render wanvid2.
Pemakaian:
  python3 cek_hasil.py hasil.mp4 [--vo vo_atau_x1.15.wav] [--intro 2.65] [--sheet hasil_sheet_final.jpg]
"""
import argparse, os, re, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RETENTION = os.path.join(os.path.dirname(HERE), "assets", "retention_check.py")


def env(path, off=0.0):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "1000", "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    a = np.abs(np.frombuffer(raw, np.float32))
    pad = int(off * 1000)
    if pad > 0:
        a = np.r_[np.zeros(pad, np.float32), a]
    return np.convolve(a, np.ones(100) / 100.0, mode="same")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--vo", default=None)
    ap.add_argument("--intro", type=float, default=2.65)
    ap.add_argument("--sheet", default="hasil_sheet_final.jpg")
    args = ap.parse_args()

    # 1. Retention check
    rc = subprocess.run([sys.executable, RETENTION, args.mp4, "--intro", str(args.intro)],
                        capture_output=True, text=True)
    ret_line = (rc.stdout + rc.stderr).strip().replace("\n", " | ")
    print(f"RETENSI : {ret_line}")

    # 2. Loudness & true peak
    eb = subprocess.run(
        ["ffmpeg", "-i", args.mp4, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    summary = eb.split("Summary:")[-1]
    m_i = re.search(r"I:\s+([-\d.]+)\s+LUFS", summary)
    m_p = re.search(r"Peak:\s+([-\d.]+)\s+dBFS", summary)
    lufs = m_i.group(1) if m_i else "?"
    peak = m_p.group(1) if m_p else "?"
    print(f"AUDIO   : I={lufs} LUFS | Peak={peak} dBFS")

    # 3. VO envelope correlation
    if args.vo and os.path.exists(args.vo):
        a = env(args.mp4)
        b = env(args.vo, args.intro)
        n = min(len(a), len(b))
        corr = float(np.corrcoef(a[:n], b[:n])[0, 1]) if n > 10 else 0.0
        status = "OK" if corr >= 0.4 else "RENDAH"
        print(f"VO CORR : {corr:.3f} ({status})")

    # 4. Contact sheet 12 frame
    cap = cv2.VideoCapture(args.mp4)
    tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    idxs = np.linspace(0, max(0, tot - 2), 12, dtype=int)
    frs = []
    for idx in idxs:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(idx))
        ok, fr = cap.read()
        if ok:
            frs.append(cv2.resize(fr, (240, 427)))
    cap.release()
    while len(frs) % 4:
        frs.append(np.zeros_like(frs[0]))
    if frs:
        rows = [np.hstack(frs[i:i + 4]) for i in range(0, len(frs), 4)]
        cv2.imwrite(args.sheet, np.vstack(rows))
    print(f"SHEET   : {args.sheet} ({tot} frame)")


if __name__ == "__main__":
    main()
