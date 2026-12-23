#!/usr/bin/env python3
"""buat_paket_stills.py — Lengkapi paket Langkah 2 wanvid5 (persis wanvid4):
   1. thumbnail.png + thumb_meta.json (via thumb_fyp4.py)
   2. thumbnail_zona_aman.png (via thumb_fyp4.pratinjau)
   3. outro_preview.png (via outro_wandrone.py)
   4. Tempel frame outro ke akhir sheet.jpg (grid 4 kolom, 240x427)
"""
import argparse
import os
import sys
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import thumb_fyp4
import outro_wandrone


def cari_kelas_outro():
    for nama in ("OutroWanDrone", "OutroWandrone", "Outro"):
        if hasattr(outro_wandrone, nama):
            return getattr(outro_wandrone, nama)
    raise RuntimeError("Kelas outro tidak ditemukan di outro_wandrone.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hero", required=True, help="Path frame RGB hero 720x1280 dari Three.js")
    ap.add_argument("--dir", required=True, help="Folder proyek video")
    ap.add_argument("--judul", required=True, help='Judul thumbnail, mis. "Legenda *PELABUHAN DALAM*|di Sungai Ogan!"')
    ap.add_argument("--chip-label", default="Kisah Sungai Ogan")
    ap.add_argument("--chip-value", default="Pemulutan")
    ap.add_argument("--tema", default="sungai")
    ap.add_argument("--sheet", default="", help="Jika diisi, tambahkan frame outro ke sheet.jpg (grid 4 kolom 240x427)")
    args = ap.parse_args()

    out_dir = os.path.abspath(args.dir)
    os.makedirs(out_dir, exist_ok=True)

    hero_rgb = np.asarray(Image.open(args.hero).convert("RGB"))
    if hero_rgb.shape[:2] != (1280, 720):
        hero_rgb = cv2.resize(hero_rgb, (720, 1280))

    # 1. Thumbnail 1080x1920 & meta + 2. Zona aman
    thumb_png = os.path.join(out_dir, "thumbnail.png")
    thumb_meta = os.path.join(out_dir, "thumb_meta.json")
    zona_png = os.path.join(out_dir, "thumbnail_zona_aman.png")
    thumb_fyp4.buat(
        hero_rgb, args.judul, thumb_png, thumb_meta,
        chip_label=args.chip_label, chip_value=args.chip_value, tema=args.tema,
    )
    thumb_fyp4.pratinjau(thumb_png, zona_png)
    print("Thumbnail:", thumb_png)
    print("Zona aman:", zona_png)

    # 3. Outro WanDrone Palembang (tl=2.65 -> logo + IG + TikTok + Follow)
    OutroCls = cari_kelas_outro()
    outro = OutroCls(profil={
        "nama": "WanDrone Palembang",
        "instagram": "wan.drone.plg",
        "tiktok": "wan.drone",
    }, W=720, H=1280)
    outro_rgb = outro.frame(hero_rgb, 2.65)
    outro_png = os.path.join(out_dir, "outro_preview.png")
    Image.fromarray(outro_rgb).save(outro_png)
    print("Outro:", outro_png)

    # 4. Tambahkan frame outro ke akhir sheet.jpg (kolom=4, tile=240x427)
    if args.sheet and os.path.exists(args.sheet):
        sheet_im = np.asarray(Image.open(args.sheet).convert("RGB"))
        sh, sw = sheet_im.shape[:2]
        tw, th, cols = 240, 427, 4
        tiles = []
        for r in range(0, sh, th):
            for c in range(0, sw, tw):
                t = sheet_im[r:r + th, c:c + tw]
                if t.shape[:2] == (th, tw) and t.mean() > 5:
                    tiles.append(t)
        tiles.append(cv2.resize(outro_rgb, (tw, th)))
        while len(tiles) % cols:
            tiles.append(np.zeros((th, tw, 3), dtype=np.uint8))
        rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
        Image.fromarray(np.vstack(rows)).save(args.sheet, quality=90)
        print(f"Sheet diperbarui ({len(tiles)} slot termasuk outro, 4 kolom x 240x427):", args.sheet)


if __name__ == "__main__":
    main()
