#!/usr/bin/env python3
"""fyp - thumbnail cover Reels 9x16 (1080x1920), aman dari crop kisi Instagram.

Pemakaian:
  python3 make_thumbnail.py --lines "Internet itu|ternyata lewat|dasar laut!" --kw "dasar laut!" \
      --chip-label "Cara kerja internet" --chip-value "simpel!" \
      --stamp1 "95% data" --stamp2 "lewat kabel laut" --scene sea --out thumbnail_reels_9x16.png

--lines  : 2-3 baris judul dipisah '|' (maks ±14 huruf per baris, Poppins Bold 104)
--kw     : kata kunci yang diberi kotak kuning (harus utuh berada dalam SATU baris; sertakan tanda baca)
--scene  : sea | globe | xray | motor | ebike | promo | laser | none  (preset ilustrasi). Untuk topik lain, tambah fungsi scene_xxx(im, rng) yang
           menggambar adegan utama video di area y 960-1500 lalu daftarkan di SCENES.
--preview: simpan pratinjau dengan bingkai crop (merah 3:4 profil, hijau 4:5, biru 1:1)
Ketergantungan: Pillow, numpy. Font: Poppins (Bold/Medium/Italic).
"""
import argparse, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221)
DEEP = (13, 20, 48); NAVY2 = (57, 68, 110); CYAN = (110, 200, 255); MOON = (247, 215, 167)
import os as _os
_A = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "assets")
FD = _os.path.join(_A, "Poppins-") if _os.path.exists(_os.path.join(_A, "Poppins-Medium.ttf")) else "/usr/share/fonts/truetype/google-fonts/Poppins-"
def F(s, k="Bold"): return ImageFont.truetype(f"{FD}{k}.ttf", s)

def glow(layer, radius, strength, tint=None):
    g = layer.filter(ImageFilter.GaussianBlur(radius))
    if tint:
        a = g.getchannel("A"); g = Image.new("RGBA", g.size, (*tint, 0)); g.putalpha(a)
    g.putalpha(g.getchannel("A").point(lambda v: min(255, int(v * strength))))
    o = Image.new("RGBA", layer.size, (0, 0, 0, 0)); o.alpha_composite(g); o.alpha_composite(layer); return o

def background(rng, tema="studio"):
    t = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    if tema == "siang":
        top = np.array((31, 92, 168), np.float32); bot = np.array((142, 198, 240), np.float32)
        arr = np.zeros((H, W, 3), np.float32)
        for c in range(3): arr[:, :, c] = top[c] * (1 - t) + bot[c] * t
        im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
        # matahari cerah
        sun = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sun)
        sd.ellipse((920 - 58, 330 - 58, 920 + 58, 330 + 58), fill=(255, 232, 152, 255))
        im.alpha_composite(glow(sun, 42, 0.9, (255, 236, 170)))
        # awan lembut di thumbnail
        cd = ImageDraw.Draw(im)
        for cx, cy, sk in ((180, 250, 1.0), (800, 820, 1.15), (210, 940, 0.9)):
            for dx, dy, rx, ry in ((-38, 10, 42, 26), (0, -8, 56, 36), (44, 12, 38, 24)):
                x0, y0 = int(cx + (dx - rx) * sk), int(cy + (dy - ry) * sk)
                x1, y1 = int(cx + (dx + rx) * sk), int(cy + (dy + ry) * sk)
                cd.ellipse((x0, y0, x1, y1), fill=(248, 251, 255, 225))
        return im
    top = np.array((10, 16, 42), np.float32); bot = np.array((60, 72, 118), np.float32)
    arr = np.zeros((H, W, 3), np.float32)
    for c in range(3): arr[:, :, c] = top[c] * (1 - t) + bot[c] * t
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    for _ in range(170):
        x = int(rng.integers(0, W)); y = int(rng.integers(0, 1100)); r = int(rng.integers(1, 4)); a = int(rng.integers(90, 230))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(*CREAM, a))
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
    md.ellipse((930 - 52, 345 - 52, 930 + 52, 345 + 52), fill=(*MOON, 255))
    md.ellipse((912 - 11, 330 - 11, 912 + 11, 330 + 11), fill=(228, 196, 150, 255)); md.ellipse((945 - 7, 365 - 7, 945 + 7, 365 + 7), fill=(228, 196, 150, 255))
    im.alpha_composite(glow(m, 30, 0.8, MOON)); return im

def scene_sea(im, rng, stamp):
    d = ImageDraw.Draw(im); S = 1100
    d.rectangle((0, S, W, H), fill=(20, 52, 108, 255)); d.rectangle((0, S, W, S + 34), fill=(36, 88, 160, 255))
    d.polygon([(0, S), (230, S), (430, 1410), (650, 1410), (850, S), (W, S), (W, H), (0, H)], fill=(52, 48, 84, 255))
    for _ in range(120):
        x = int(rng.integers(0, W)); y = int(rng.integers(1120, 1900))
        if (x < 230 + (y - S) * 0.6 or x > 850 - (y - S) * 0.6) or y > 1410: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(66, 60, 98, 255))
    d.polygon([(0, S + 2), (0, 990), (80, 960), (170, 975), (232, S + 2)], fill=(40, 78, 86, 255))
    d.line([(110, 925), (110, 972)], fill=(*CREAM, 255), width=6); d.ellipse((101, 914, 119, 932), fill=(*RED, 255))
    d.polygon([(848, S + 2), (910, 990), (980, 955), (W, 975), (W, S + 2)], fill=(40, 78, 86, 255))
    for x, h in ((900, 70), (950, 110), (1000, 80)):
        d.rectangle((x, 1040 - h, x + 40, 1056), fill=(*NAVY2, 255))
        for k in range(3): d.rectangle((x + 10, 1040 - h + 14 + k * 26, x + 22, 1040 - h + 28 + k * 26), fill=(*YEL, 255))
    d.line([(x, S + 4 + 4 * math.sin(x * 0.03)) for x in range(0, W + 10, 10)], fill=(*CREAM, 190), width=4)
    d.polygon([(480, 1062), (600, 1062), (576, 1098), (504, 1098)], fill=(206, 198, 182, 255)); d.rectangle((520, 1018, 560, 1062), fill=(*CREAM, 255)); d.rectangle((536, 992, 544, 1018), fill=(*RED, 255))
    cab = [(234, 1104), (430, 1398), (650, 1398), (846, 1104)]
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl); g.line(cab, fill=(*CYAN, 255), width=12, joint="curve")
    for (px, py) in [(300, 1203), (430, 1398), (540, 1398), (650, 1398), (760, 1236)]: g.ellipse((px - 14, py - 14, px + 14, py + 14), fill=(255, 255, 255, 255))
    im.alpha_composite(glow(gl, 26, 1.1, CYAN))
    d = ImageDraw.Draw(im); d.text((110, 1330), "kabel fiber", font=F(44, "Italic"), fill=(*MINT, 255))
    d.line([(180, 1390), (250, 1425), (380, 1405)], fill=(*MINT, 255), width=5, joint="curve"); d.polygon([(380, 1405), (352, 1388), (356, 1422)], fill=(*MINT, 255))
    return (540, 1285, 0.78)   # pusat stempel + skala

def scene_globe(im, rng, stamp):
    cx, cy, r = 540, 1230, 250
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(base)
    bd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(18, 40, 86, 255))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    g.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*MINT, 255), width=8)
    for k in range(4):
        w = abs(math.cos(0.5 + k * math.pi / 4)) * r
        if w > 4: g.ellipse((cx - w, cy - r, cx + w, cy + r), outline=(*MINT, 255), width=5)
    for lat in (-0.9, -0.45, 0, 0.45, 0.9):
        yv = cy + r * math.sin(lat); hl = r * math.cos(lat); g.line([(cx - hl, yv), (cx + hl, yv)], fill=(*MINT, 255), width=5)
    for (px, py) in [(cx - 330, cy + 120), (cx + 330, cy - 40), (cx + 250, cy + 260), (cx - 260, cy - 200)]:
        g.line([(cx, cy), (px, py)], fill=(*CYAN, 200), width=4); g.ellipse((px - 16, py - 16, px + 16, py + 16), fill=(255, 255, 255, 255))
    im.alpha_composite(base); im.alpha_composite(glow(gl, 24, 1.0, MINT))
    return (800, 1430, 0.7)

FING = ((-48, 60), (-16, 20), (16, 45), (46, 90))
def draw_hand_bones(d, cx, y0, sc, flesh=None, bone=(236, 240, 252, 255)):
    P = lambda x, y: (cx + x * sc, y0 + y * sc)
    if flesh:
        for fx, top in FING: d.rounded_rectangle((*P(fx - 15, top), *P(fx + 15, 200)), radius=15 * sc, fill=flesh)
        d.rounded_rectangle((*P(-68, 175), *P(68, 335)), radius=40 * sc, fill=flesh); d.rounded_rectangle((*P(-54, 320), *P(54, 430)), radius=14 * sc, fill=flesh)
        th = [P(-62, 275), P(-106, 222), P(-122, 170)]; d.line(th, fill=flesh, width=int(32 * sc), joint="curve")
        for p in (th[0], th[-1]): d.ellipse((p[0] - 16 * sc, p[1] - 16 * sc, p[0] + 16 * sc, p[1] + 16 * sc), fill=flesh)
        return
    w = max(3, int(10 * sc)); jt = lambda p, r=8: d.ellipse((p[0] - r * sc, p[1] - r * sc, p[0] + r * sc, p[1] + r * sc), fill=bone)
    for fx, top in FING:
        ys = [top + 14, top + 14 + (190 - top - 14) * 0.38, top + 14 + (190 - top - 14) * 0.7, 192]; pts = [P(fx, y) for y in ys]
        for a, b in zip(pts, pts[1:]): d.line([(a[0], a[1] + 7 * sc), (b[0], b[1] - 7 * sc)], fill=bone, width=w)
        for p in pts[:3]: jt(p)
        d.line([P(fx, 202), P(fx * 0.45, 322)], fill=bone, width=w); jt(P(fx, 198), 9)
    tp = [P(-62, 275), P(-100, 227), P(-120, 172)]; d.line([tp[0], tp[1]], fill=bone, width=w); d.line([(tp[1][0], tp[1][1] - 6 * sc), tp[2]], fill=bone, width=w)
    for p in tp: jt(p, 9)
    d.ellipse((*P(-42, 292), *P(42, 336)), fill=bone); d.line([P(-20, 336), P(-20, 430)], fill=bone, width=int(14 * sc)); d.line([P(20, 336), P(20, 430)], fill=bone, width=int(14 * sc))

def scene_xray(im, rng, stamp):
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from xray_skeleton import make_panel, PANELS
    b, o = make_panel(300, 540, 0, 262, 0.98, 6); im.alpha_composite(b, (210, 960)); im.alpha_composite(o, (210, 960))
    for k, n in enumerate(("skull", "chest", "knee")):
        b, o = make_panel(300, 170, *PANELS[n], 5); im.alpha_composite(b, (530, 960 + k * 185)); im.alpha_composite(o, (530, 960 + k * 185))
    return (790, 1450, 0.7)

def scene_motor(im, rng, stamp):
    cx, cy, R = 540, 1230, 240; d = ImageDraw.Draw(im); bb = (cx - R, cy - R, cx + R, cy + R)
    d.ellipse((cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30), fill=(14, 20, 48, 255))
    d.arc(bb, 0, 360, fill=(70, 80, 120, 255), width=56); d.arc(bb, 135, 225, fill=(214, 74, 84, 255), width=56); d.arc(bb, -45, 45, fill=(76, 120, 220, 255), width=56)
    d.text((cx - R + 2, cy), "N", font=F(52), fill=(*CREAM, 255), anchor="mm"); d.text((cx + R - 2, cy), "S", font=F(52), fill=(*CREAM, 255), anchor="mm")
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(30, 42, 88, 255), outline=(*CREAM, 255), width=5)
    a = -0.9; pts = [(-128, -26), (128, -26), (128, 26), (-128, 26)]
    pr = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl); g.polygon(pr, fill=(110, 90, 30, 220)); g.line(pr + [pr[0]], fill=(*YEL, 255), width=10, joint="curve")
    bx, by, bs = 250, 1010, 3.0
    g.polygon([(bx + 6 * bs, by - 30 * bs), (bx - 14 * bs, by + 4 * bs), (bx - 1 * bs, by + 4 * bs), (bx - 7 * bs, by + 30 * bs), (bx + 14 * bs, by - 6 * bs), (bx + 1 * bs, by - 6 * bs)], fill=(*YEL, 255))
    im.alpha_composite(glow(gl, 16, 1.0, YEL)); d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(*CREAM, 255))
    return (800, 1420, 0.7)

def scene_ebike(im, rng, stamp):
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ebike
    B = ebike.build(4); w = ebike.crop_world(B, 360, 280, 1.0, 0.5); k = 1.4
    w = w.resize((int(720 * k), int(560 * k)), Image.LANCZOS); im.alpha_composite(w, (36, 820))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bx, by = ebike.PARTS["bolt"]; cx, cy = 36 + bx * k, 820 + by * k
    ImageDraw.Draw(gl).ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(*YEL, 255)); gl = gl.filter(ImageFilter.GaussianBlur(26)); gl.putalpha(gl.getchannel('A').point(lambda v: int(v * 0.35))); im.alpha_composite(gl)
    return (900, 1085, 0.7)

def scene_promo(im, rng, stamp):
    cv = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    for y in range(420): d.line([(0, y), (300, y)], fill=(int(21 - 8 * y / 420), int(86 - 40 * y / 420), int(214 - 70 * y / 420), 255))
    m = Image.new("L", (300, 420), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 299, 419), radius=22, fill=255); cv.putalpha(m); d = ImageDraw.Draw(cv)
    d.rounded_rectangle((24, 28, 190, 60), radius=16, fill=(*YEL, 255)); d.text((107, 44), "EBOOK PANDUAN", font=F(16), fill=(*DEEP, 255), anchor="mm")
    d.text((24, 96), "Bikin Video", font=F(40), fill=(255, 255, 255, 255)); d.text((24, 144), "Explainer 2D", font=F(40), fill=(255, 255, 255, 255)); d.text((24, 196), "Otomatis", font=F(46), fill=(*YEL, 255))
    d.text((24, 262), "Claude  •  ElevenLabs  •  CapCut", font=F(15, "Medium"), fill=(220, 230, 255, 255)); d.text((24, 372), "by @wan.drone.plg", font=F(18, "Medium"), fill=(220, 230, 255, 255))
    cv = cv.rotate(6, expand=True, resample=Image.BICUBIC); sh = Image.new("RGBA", cv.size, (0, 0, 0, 0)); sh.putalpha(cv.getchannel("A").point(lambda v: int(v * 0.35))); sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh, (210, 1030)); im.alpha_composite(cv, (200, 1010))
    ph = Image.new("RGBA", (280, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(ph); d.rounded_rectangle((0, 0, 279, 469), radius=40, fill=(12, 20, 52, 255), outline=(*CREAM, 255), width=6)
    d.text((26, 56), "Kok bisa jadi", font=F(26), fill=(*CREAM, 255)); d.rounded_rectangle((20, 96, 200, 138), radius=10, fill=(*YEL, 255)); d.text((30, 102), "satu prompt?", font=F(26), fill=(*DEEP, 255))
    d.text((26, 160), "otomatis dari Claude", font=F(17, "Medium"), fill=(*MINT, 255)); d.polygon([(112, 240), (112, 330), (180, 285)], fill=(*YEL, 255))
    d.rounded_rectangle((26, 390, 254, 436), radius=14, fill=(*CREAM, 255)); d.text((140, 413), "cara_kerja.mp4", font=F(20), fill=(*DEEP, 255), anchor="mm")
    ph = ph.rotate(-5, expand=True, resample=Image.BICUBIC); im.alpha_composite(ph, (560, 985))
    return (830, 1090, 0.7)

def scene_laser(im, rng, stamp):
    d = ImageDraw.Draw(im); LRc = (255, 84, 74)
    d.rounded_rectangle((120, 1130, 640, 1290), radius=16, fill=(190, 60, 80, 150), outline=(*CREAM, 255), width=6)
    d.rounded_rectangle((90, 1090, 118, 1330), radius=8, fill=(170, 180, 210, 255), outline=(*CREAM, 255), width=5); d.rounded_rectangle((640, 1090, 668, 1330), radius=8, fill=(170, 180, 210, 120), outline=(*CREAM, 255), width=5)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    g.line([(130, 1210), (1020, 1210)], fill=(*LRc, 255), width=14); g.ellipse((990, 1190, 1040, 1230), fill=(255, 220, 210, 255))
    pts = [(x, 1210 + 22 * math.sin(x / 34.0 * 2 * math.pi)) for x in range(150, 620, 4)]; g.line(pts, fill=(255, 235, 230, 255), width=6)
    for yy, sg in ((1105, 1), (1315, -1)):
        g.line([(150 + k * 26, yy + sg * (14 if k % 2 else -6)) for k in range(19)], fill=(*YEL, 255), width=6)
    im.alpha_composite(glow(gl, 18, 1.0, LRc))
    return (790, 1420, 0.7)

def scene_pelangi(im, rng, stamp):
    """Pelangi 7 pita + awan di kaki + glow; area y 960-1500 (tema: pelangi 7 warna, kok kelihatan satu)."""
    cx, cy = 540, 1470
    key = [(235, 70, 70), (245, 140, 60), (252, 213, 99), (110, 210, 140), (80, 170, 230), (80, 90, 200), (150, 90, 210)]
    def spec(t):
        t = min(max(t, 0), 1) * 6; i = min(int(t), 5); f = t - i
        return tuple(int(key[i][c] * (1 - f) + key[i + 1][c] * f) for c in range(3))
    ro, ri, n = 470, 360, 44
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    for k in range(n):
        r = ro - (ro - ri) * k / (n - 1); g.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(*spec(k / (n - 1)), 255), width=int((ro - ri) / n) + 3)
    im.alpha_composite(glow(gl, 22, 0.8))
    cl_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cl_)
    for ccx in (cx - 415, cx + 415):
        for dx, dy, r in ((-60, 10, 44), (-12, -14, 58), (42, 4, 50), (84, 20, 36), (0, 26, 50)):
            d.ellipse((ccx + dx - r, cy + dy - r, ccx + dx + r, cy + dy + r), fill=(198, 204, 236, 255))
    im.alpha_composite(cl_)
    return (800, 1000, 0.7)

def scene_none(im, rng, stamp): return (540, 1300, 0.8)
SCENES = dict(sea=scene_sea, globe=scene_globe, xray=scene_xray, motor=scene_motor, ebike=scene_ebike, promo=scene_promo, laser=scene_laser, pelangi=scene_pelangi, none=scene_none)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", required=True); ap.add_argument("--kw", required=True)
    ap.add_argument("--chip-label", default=""); ap.add_argument("--chip-value", default="")
    ap.add_argument("--stamp1", default=""); ap.add_argument("--stamp2", default="")
    ap.add_argument("--scene", default="sea", choices=list(SCENES)); ap.add_argument("--out", default="thumbnail_reels_9x16.png")
    ap.add_argument("--preview", default=""); ap.add_argument("--meta", default="", help="simpan posisi baris judul (json) untuk animasi intro kursor")
    a = ap.parse_args()
    rng = np.random.default_rng(3); im = background(rng)
    sx, sy, ss = SCENES[a.scene](im, rng, bool(a.stamp1))
    d = ImageDraw.Draw(im)
    f = F(104); asc, dsc = f.getmetrics(); pitch = asc + dsc + 14; y0 = 440; boxes = []
    for i, ln in enumerate(a.lines.split("|")):
        y = y0 + i * pitch; x = 90; ks = ln.find(a.kw); ke = ks + len(a.kw) if ks >= 0 else -1
        assert f.getlength(ln) <= W - 180, f"baris terlalu panjang: {ln}"
        boxes.append(dict(x0=x - 10, y0=y + 6, x1=x + f.getlength(ln) + 10, y1=y + asc + dsc + 2))
        if ks >= 0:
            capt = y + f.getbbox("H", anchor="la")[1]
            d.rounded_rectangle([x + f.getlength(ln[:ks]) - 14, capt - 14, x + f.getlength(ln[:ke]) + 14, y + asc + dsc + 8], radius=22, fill=(*YEL, 255))
        for k, ch in enumerate(ln):
            col = DEEP if (ks >= 0 and ks <= k < ke) else CREAM
            d.text((x + f.getlength(ln[:k]), y), ch, font=f, fill=(*col, 255), anchor="la")
    if a.meta:
        import json; json.dump(dict(width=W, height=H, lines=boxes), open(a.meta, "w"))
    if a.chip_label:
        f1 = F(34, "Medium"); f2 = F(36); lab = a.chip_label + "  "; w1 = f1.getlength(lab); w2 = f2.getlength(a.chip_value); cw = int(w1 + w2 + 60)
        d.rounded_rectangle((90, 340, 90 + cw, 410), radius=35, fill=(*CREAM, 255))
        d.text((120, 375), lab, font=f1, fill=(*DEEP, 255), anchor="lm"); d.text((120 + w1, 376), a.chip_value, font=f2, fill=(*RED, 255), anchor="lm")
    if a.stamp1:
        st = Image.new("RGBA", (380, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 372, 192), radius=18, fill=(*CREAM, 255), outline=(*RED, 255), width=8); sd.rounded_rectangle((22, 22, 358, 178), radius=12, outline=(*RED, 255), width=3)
        sd.text((190, 78), a.stamp1, font=F(64), fill=(*RED, 255), anchor="mm"); sd.text((190, 138), a.stamp2, font=F(34, "Medium"), fill=(*DEEP, 255), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * ss), int(st.height * ss)), Image.LANCZOS)
        im.alpha_composite(st, (int(sx - st.width / 2), int(sy - st.height / 2)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.28 * np.clip(((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.6, 0, 1))[:, :, None]
    arr = np.asarray(im.convert("RGB"), np.float32) * vig + rng.standard_normal((H, W, 1)).astype(np.float32) * 2.5
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); out.save(a.out)
    if a.preview:
        pv = out.copy(); p = ImageDraw.Draw(pv)
        for (y1, y2, c) in ((240, 1680, (255, 80, 80)), (285, 1635, (80, 255, 120)), (420, 1500, (80, 160, 255))): p.rectangle((0, y1, W - 1, y2), outline=c, width=5)
        pv.resize((540, 960)).save(a.preview)
    print("ok", a.out)


# ===================================================================== fyp5: thumbnail gaya fyp4 dari frame benda jadi
def _potong_benda(frame_rgb):
    """Cari kotak benda (tepi kuat, abaikan bintang kecil) pada frame 720x1280 tanpa caption."""
    import cv2
    g = cv2.cvtColor(np.ascontiguousarray(frame_rgb), cv2.COLOR_RGB2GRAY)
    e = cv2.Canny(g, 40, 110); e = cv2.dilate(e, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(e)
    keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]
    if not keep: return (60, 300, 660, 1100)
    x0 = min(st[i, 0] for i in keep); y0 = min(st[i, 1] for i in keep)
    x1 = max(st[i, 0] + st[i, 2] for i in keep); y1 = max(st[i, 1] + st[i, 3] for i in keep)
    p = 40; Hh, Ww = g.shape
    return (max(0, x0 - p), max(0, y0 - p), min(Ww, x1 + p), min(Hh, y1 + p))

def _baris_judul(judul, f, maxw):
    """'Rakit *POMPA AIR*|dari nol!' -> baris (<= maxw) + kata kunci; kata kunci tidak dipecah."""
    import re
    m = re.search(r"\*(.+?)\*", judul); kw = m.group(1) if m else ""
    out = []
    for seg in [x.strip() for x in judul.split("|") if x.strip()]:
        toks = []
        for part in re.split(r"(\*.+?\*)", seg):
            if part.startswith("*"): toks.append(part.strip("*"))
            else: toks += part.split()
        cur = ""
        for t in toks:
            c = (cur + " " + t).strip()
            if cur and (f.getlength(c) > maxw or len(c) > 14): out.append(cur); cur = t
            else: cur = c
        if cur: out.append(cur)
    return out, kw

def buat(frame_rgb, judul, out_png, out_meta, chip_label="", chip_value="simpel!", stamp1="", stamp2="", tema="studio"):
    """Thumbnail 1080x1920 persis gaya fyp4 (make_thumbnail.py): langit malam + bulan (atau siang + awan), chip krem,
    judul Poppins Bold 104 di kiri (satu kata kunci kotak kuning), ilustrasi benda di y 900-1560,
    stempel opsional, vignette + grain. Meta baris judul untuk animasi kursor intro."""
    import json
    rng = np.random.default_rng(3); im = background(rng, tema=tema)
    # ---- ilustrasi: benda jadi dari video, dipotong otomatis + tepi lembut
    x0, y0, x1, y1 = _potong_benda(frame_rgb)
    src = Image.fromarray(np.ascontiguousarray(frame_rgb)).crop((x0, y0, x1, y1))
    k = min(1000 / src.width, 720 / src.height); src = src.resize((max(1, int(src.width * k)), max(1, int(src.height * k))), Image.LANCZOS)
    msk = Image.new("L", src.size, 0); inset = int(min(src.size) * 0.10)
    ImageDraw.Draw(msk).rounded_rectangle((inset, inset, src.width - inset, src.height - inset), int(min(src.size) * 0.2), fill=255)
    msk = msk.filter(ImageFilter.GaussianBlur(max(8, inset * 0.8)))
    px = (W - src.width) // 2; py = 1590 - src.height
    im.paste(src.convert("RGBA"), (px, py), msk)
    sx, sy, ss = min(W - 230, px + src.width - 60), max(1000, py + 120), 0.7
    # ---- judul
    d = ImageDraw.Draw(im)
    for size in (104, 96, 88, 80):
        f = F(size); lines, kw = _baris_judul(judul, f, W - 180)
        if len(lines) <= 3 and all(f.getlength(l) <= W - 180 for l in lines): break
    asc, dsc = f.getmetrics(); pitch = asc + dsc + 14; ytop = 440; boxes = []
    for i, ln in enumerate(lines):
        y = ytop + i * pitch; x = 90; ks = ln.find(kw) if kw else -1; ke = ks + len(kw) if ks >= 0 else -1
        boxes.append(dict(x0=x - 10, y0=y + 6, x1=x + f.getlength(ln) + 10, y1=y + asc + dsc + 2))
        if ks >= 0:
            capt = y + f.getbbox("H", anchor="la")[1]
            d.rounded_rectangle([x + f.getlength(ln[:ks]) - 14, capt - 14, x + f.getlength(ln[:ke]) + 14, y + asc + dsc + 8], radius=22, fill=(*YEL, 255))
        for c_, ch in enumerate(ln):
            col = DEEP if (ks >= 0 and ks <= c_ < ke) else CREAM
            d.text((x + f.getlength(ln[:c_]), y), ch, font=f, fill=(*col, 255), anchor="la")
    json.dump(dict(width=W, height=H, lines=boxes), open(out_meta, "w"))
    if chip_label:
        f1 = F(34, "Medium"); f2 = F(36); lab = chip_label + "  "; w1 = f1.getlength(lab); w2 = f2.getlength(chip_value); cw = int(w1 + w2 + 60)
        d.rounded_rectangle((90, 340, 90 + cw, 410), radius=35, fill=(*CREAM, 255))
        d.text((120, 375), lab, font=f1, fill=(*DEEP, 255), anchor="lm"); d.text((120 + w1, 376), chip_value, font=f2, fill=(*RED, 255), anchor="lm")
    if stamp1:
        st = Image.new("RGBA", (380, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 372, 192), radius=18, fill=(*CREAM, 255), outline=(*RED, 255), width=8); sd.rounded_rectangle((22, 22, 358, 178), radius=12, outline=(*RED, 255), width=3)
        sd.text((190, 78), stamp1, font=F(64), fill=(*RED, 255), anchor="mm"); sd.text((190, 138), stamp2, font=F(34, "Medium"), fill=(*DEEP, 255), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * ss), int(st.height * ss)), Image.LANCZOS)
        im.alpha_composite(st, (int(sx - st.width / 2), int(sy - st.height / 2)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.28 * np.clip(((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.6, 0, 1))[:, :, None]
    arr = np.asarray(im.convert("RGB"), np.float32) * vig + rng.standard_normal((H, W, 1)).astype(np.float32) * 2.5
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(out_png)
    return out_png

def pratinjau(png, out):
    """Pratinjau zona aman: merah 3:4 profil, hijau 4:5 feed, biru 1:1."""
    pv = Image.open(png).convert("RGB"); p = ImageDraw.Draw(pv)
    for (y1, y2, c) in ((240, 1680, (255, 80, 80)), (285, 1635, (80, 255, 120)), (420, 1500, (80, 160, 255))): p.rectangle((0, y1, W - 1, y2), outline=c, width=5)
    pv.resize((540, 960)).save(out); return out

if __name__ == "__main__": main()
