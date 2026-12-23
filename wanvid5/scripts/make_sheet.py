#!/usr/bin/env python3
"""Build a clean wanvid4-style contact sheet (edge-to-edge grid, default 4 columns)."""
import argparse
import os
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", nargs="+", required=True, help="Frame image paths in order")
    ap.add_argument("--cols", type=int, default=4, help="Columns per row (default 4, like wanvid4)")
    ap.add_argument("--tile-w", type=int, default=270, help="Tile width in px")
    ap.add_argument("--tile-h", type=int, default=480, help="Tile height in px")
    ap.add_argument("--labels", nargs="*", default=None, help="Ignored in wanvid4 clean sheet mode (kept for CLI compatibility)")
    ap.add_argument("--title", default=None, help="Ignored in wanvid4 clean sheet mode (kept for CLI compatibility)")
    ap.add_argument("--out", required=True, help="Output JPG path")
    args = ap.parse_args()

    tw, th = args.tile_w, args.tile_h
    cols = max(1, args.cols)
    tiles = [Image.open(fp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS) for fp in args.frames]
    while len(tiles) % cols != 0:
        tiles.append(Image.new("RGB", (tw, th), (0, 0, 0)))

    rows = len(tiles) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    for i, im in enumerate(tiles):
        r, c = i // cols, i % cols
        sheet.paste(im, (c * tw, r * th))

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    sheet.save(args.out, "JPEG", quality=90)
    print(f"Saved wanvid4-style sheet: {args.out} ({cols}x{rows}, {len(args.frames)} frames)")


if __name__ == "__main__":
    main()
