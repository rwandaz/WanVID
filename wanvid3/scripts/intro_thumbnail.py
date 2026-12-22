#!/usr/bin/env python3
"""fyp - intro thumbnail di awal video (thumbnail jadi bagian video, tidak perlu unduh PNG).

Urutan (total INTRO = 2,65 dtk, semua konstanta bisa disetel):
  0,00        thumbnail 9x16 penuh (frame pertama = cover Reels)
  0,10-0,70   kursor muncul dan meluncur pelan ke pojok KIRI-ATAS blok judul
  0,70        KLIK (SFX klik mouse) + riak
  0,70-1,40   kursor MENYERET ke pojok KANAN-BAWAH blok judul: terbentuk SATU kotak biru transparan
              yang menyeleksi (ngeblok) seluruh tulisan judul
  1,40-2,40   JEDA 1 dtk: kotak biru ditahan (berdenyut halus), teks tetap terbaca
  2,40        WHOOSH (SFX) + thumbnail meluncur ke atas dan memudar, video asli sudah ada di bawahnya
  2,65        video asli berjalan (t_video = 0)

Pemakaian:
  python3 make_thumbnail.py ... --out thumb.png --meta thumb_meta.json
  from intro_thumbnail import Intro, INTRO, T_CLICK, T_DRAG_END, T_WHOOSH
  intro = Intro("thumb.png", "thumb_meta.json", 720, 1280)
  img = intro.frame(t, under_rgb_array_or_None)      # t dalam detik 0..INTRO, hasil: PIL RGB
SFX: klik mouse di T_CLICK, pop halus di T_DRAG_END, whoosh di T_WHOOSH (lihat SKILL.md).
"""
import json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

INTRO, T_APPEAR, T_CLICK, T_DRAG_END, T_WHOOSH = 2.65, 0.10, 0.70, 1.40, 2.40
BLUE = (38, 132, 255)

def _cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def _e_io(x): x = _cl(x); return x * x * (3 - 2 * x)
def _e_out(x): x = _cl(x); return 1 - (1 - x) ** 3
def _comp(dst, src, x, y):
    x, y = int(x), int(y); w, h = src.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, dst.size[0]), min(y + h, dst.size[1])
    if x1 > x0 and y1 > y0: dst.alpha_composite(src.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
def _fade(img, k):
    out = img.copy(); out.putalpha(out.getchannel("A").point(lambda v: int(v * _cl(k)))); return out

def make_cursor():
    S = 4; im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0)); pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S)); im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255), outline=(13, 20, 48, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)

class Intro:
    def __init__(self, thumb_png, meta_json, W=720, H=1280):
        self.W, self.H = W, H
        self.thumb = Image.open(thumb_png).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
        meta = json.load(open(meta_json)); s = W / meta["width"]
        ls = [(l["x0"] * s, l["y0"] * s, l["x1"] * s, l["y1"] * s) for l in meta["lines"]]
        pad = 12
        self.tl = (min(l[0] for l in ls) - pad, min(l[1] for l in ls) - pad); self.br = (max(l[2] for l in ls) + pad, max(l[3] for l in ls) + pad)
        self.cur = make_cursor(); self.begin = (W * 0.86, H * 0.80)

    def frame(self, t, under=None):
        W, H = self.W, self.H; L = self.thumb.copy(); tl, br = self.tl, self.br
        p = _e_io((t - T_CLICK) / (T_DRAG_END - T_CLICK))
        if t >= T_CLICK:
            sel = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sel)
            x1 = tl[0] + (br[0] - tl[0]) * p; y1 = tl[1] + (br[1] - tl[1]) * p
            pulse = 1.0 + (0.12 * math.sin((t - T_DRAG_END) * 2 * math.pi * 1.5) if t > T_DRAG_END else 0)
            if x1 - tl[0] > 2 and y1 - tl[1] > 2:
                d.rounded_rectangle([tl[0], tl[1], x1, y1], radius=10, fill=(*BLUE, int(88 * pulse)), outline=(*BLUE, 240), width=3)
            if p >= 0.999:
                for cx, cy in ((tl[0], tl[1]), (br[0], tl[1]), (tl[0], br[1]), (br[0], br[1])):
                    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255, 255), outline=(*BLUE, 255), width=3)
            L.alpha_composite(sel)
        if t >= T_APPEAR:
            if t < T_CLICK:
                u = _e_io((t - T_APPEAR) / (T_CLICK - T_APPEAR)); a, b, c = self.begin, tl, (self.W * 0.5, self.H * 0.62)
                pos = ((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1])
            elif t < T_DRAG_END: pos = (tl[0] + (br[0] - tl[0]) * p, tl[1] + (br[1] - tl[1]) * p)
            else:
                k = (t - T_DRAG_END); pos = (br[0] + 5 * math.sin(k * 3.0), br[1] + 4 * math.sin(k * 2.2))
            ks = 0.88 if T_CLICK <= t < T_CLICK + 0.12 else 1.0
            cs = self.cur.resize((int(50 * ks), int(56 * ks)), Image.BILINEAR)
            _comp(L, _fade(cs, _cl((t - T_APPEAR) / 0.15)), pos[0] - 4 * ks, pos[1] - 2 * ks)
            if T_CLICK <= t < T_CLICK + 0.3:
                u = (t - T_CLICK) / 0.3; r = int(6 + 36 * _e_out(u)); rd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(rd).ellipse([tl[0] - r, tl[1] - r, tl[0] + r, tl[1] + r], outline=(*BLUE, int(230 * (1 - u))), width=3); L.alpha_composite(rd)
        k = 1 + 0.02 * _cl(t / T_WHOOSH)
        if k > 1.0005: L = L.transform((W, H), Image.AFFINE, (1 / k, 0, W / 2 - W / 2 / k, 0, 1 / k, H / 2 - H / 2 / k), Image.BILINEAR)
        if t >= T_WHOOSH:
            u = _e_io((t - T_WHOOSH) / (INTRO - T_WHOOSH)); out = (Image.fromarray(under).convert("RGBA") if under is not None else Image.new("RGBA", (W, H), (13, 20, 48, 255)))
            _comp(out, _fade(L, 1 - u), 0, -int(420 * u)); return out.convert("RGB")
        return L.convert("RGB")
