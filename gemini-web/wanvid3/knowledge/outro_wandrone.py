#!/usr/bin/env python3
"""wanvid3 — Outro khas WanDrone Palembang (3,4 dtk) tanpa kotak besar & tanpa teks berulang.

Menyatu langsung ke latar video terakhir yang di-blur & di-dim:
- Logo (assets/avatar.jpg) dengan cincin gradien
- Judul: WanDrone Palembang (tanpa duplikasi kalimat)
- Badge vektor Instagram @wan.drone.plg & TikTok @wan.drone
- Tombol Follow -> Following (animasi kursor klik + riak)
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")
FONT_BOLD = os.path.join(ASSETS, "Poppins-Bold.ttf")
FONT_MED = os.path.join(ASSETS, "Poppins-Medium.ttf")
DEFAULT_AVATAR = os.path.join(ASSETS, "avatar.jpg")

OUTRO = 3.40
T_CLICK = 1.65
T_DONE = 1.78

DEEP = (13, 20, 48)
CREAM = (255, 248, 226)
YEL = (255, 225, 53)
MINT = (82, 242, 198)
NAVY_BTN = (14, 22, 52)
WHITE_SAFE = (255, 255, 255)


def _cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def _e_io(x):
    x = _cl(x)
    return x * x * (3 - 2 * x)


def _e_out(x):
    x = _cl(x)
    return 1 - (1 - x) ** 3


def _e_back(x):
    x = _cl(x)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def _fade(img: Image.Image, k: float) -> Image.Image:
    out = img.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v * _cl(k))))
    return out


def _paste_scaled(dst: Image.Image, src: Image.Image, cx: float, cy: float, sc: float, alpha: float = 1.0):
    if sc <= 0.02 or alpha <= 0.01:
        return
    nw, nh = max(1, int(round(src.width * sc))), max(1, int(round(src.height * sc)))
    im = src.resize((nw, nh), Image.BILINEAR)
    if alpha < 0.99:
        im = _fade(im, alpha)
    dst.alpha_composite(im, (int(round(cx - nw / 2)), int(round(cy - nh / 2))))


def _load_avatar(path: str | None) -> Image.Image:
    p = path if (path and os.path.exists(path)) else DEFAULT_AVATAR
    im = Image.open(p).convert("RGB")
    w, h = im.size
    s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))


def _make_avatar_ring(av: Image.Image, size: int = 172) -> Image.Image:
    S = 3
    D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
    u = np.clip(((xx - D / 2) * 0.7 + (yy - D / 2) * 0.7) / D + 0.5, 0, 1)[..., None]
    c0 = np.array([255, 225, 53.0])
    c1 = np.array([221, 42, 123.0])
    c2 = np.array([37, 244, 238.0])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    ring = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D, D), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([0, 0, D - 1, D - 1], fill=255)
    pad_ring = 9 * S
    md.ellipse([pad_ring, pad_ring, D - pad_ring - 1, D - pad_ring - 1], fill=0)
    ring.putalpha(m)
    im.alpha_composite(ring)

    inner = D - 26 * S
    ph = av.resize((inner, inner), Image.LANCZOS).convert("RGBA")
    pm = Image.new("L", (inner, inner), 0)
    ImageDraw.Draw(pm).ellipse([0, 0, inner - 1, inner - 1], fill=255)
    ph.putalpha(pm)
    im.alpha_composite(ph, (13 * S, 13 * S))
    return im.resize((size, size), Image.LANCZOS)


def _icon_instagram(size: int = 44) -> Image.Image:
    S = 3
    D = size * S
    yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
    u = np.clip((xx + (D - yy)) / (2 * D), 0, 1)[..., None]
    c0 = np.array([253, 189, 53.0])
    c1 = np.array([225, 48, 108.0])
    c2 = np.array([131, 58, 180.0])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    bg = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D, D), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, D - 1, D - 1], radius=int(D * 0.28), fill=255)
    bg.putalpha(m)
    d = ImageDraw.Draw(bg)
    p = int(D * 0.20)
    lw = max(3, int(D * 0.085))
    d.rounded_rectangle([p, p, D - p, D - p], radius=int(D * 0.18), outline=(255, 255, 255, 255), width=lw)
    r = int(D * 0.15)
    d.ellipse([D // 2 - r, D // 2 - r, D // 2 + r, D // 2 + r], outline=(255, 255, 255, 255), width=lw)
    dr = int(D * 0.05)
    dx, dy = int(D * 0.69), int(D * 0.31)
    d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=(255, 255, 255, 255))
    return bg.resize((size, size), Image.LANCZOS)


def _icon_tiktok(size: int = 44) -> Image.Image:
    S = 3
    D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, D - 1, D - 1], radius=int(D * 0.28), fill=(16, 16, 22, 255),
                        outline=(255, 255, 255, 70), width=2 * S)

    def draw_note(ox, oy, col):
        cx = D * 0.50 + ox
        stem_w = max(4, int(D * 0.11))
        d.rectangle([cx, D * 0.22 + oy, cx + stem_w, D * 0.65 + oy], fill=col)
        r = D * 0.14
        d.ellipse([cx - r * 1.45, D * 0.52 + oy, cx + stem_w * 0.85, D * 0.52 + 2 * r + oy], fill=col)
        d.pieslice([cx - stem_w * 0.2, D * 0.10 + oy, cx + D * 0.30, D * 0.44 + oy], start=25, end=145, fill=col)

    off = D * 0.032
    draw_note(-off, -off * 0.6, (37, 244, 238, 255))
    draw_note(off, off * 0.6, (254, 44, 85, 255))
    draw_note(0, 0, (255, 255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)


def _make_pill(icon: Image.Image, label: str, handle: str, width: int = 460, height: int = 76) -> Image.Image:
    S = 2
    im = Image.new("RGBA", (width * S, height * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(
        [0, 0, width * S - 1, height * S - 1],
        radius=38 * S,
        fill=(14, 20, 44, 155),
        outline=(255, 248, 226, 115),
        width=2 * S,
    )
    im = im.resize((width, height), Image.LANCZOS)
    im.alpha_composite(icon, (18, (height - icon.height) // 2))
    d = ImageDraw.Draw(im)
    f_lbl = ImageFont.truetype(FONT_MED, 16)
    f_hnd = ImageFont.truetype(FONT_BOLD, 27)
    tx = 18 + icon.width + 18
    d.text((tx, height // 2 - 14), label, font=f_lbl, fill=(255, 248, 226, 195), anchor="lm")
    d.text((tx, height // 2 + 11), handle, font=f_hnd, fill=(255, 255, 255, 255), anchor="lm")
    return im


def _make_btn(following: bool, w: int = 246, h: int = 66) -> Image.Image:
    S = 3
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fill = (*CREAM, 58) if following else (*YEL, 255)
    outline = (*CREAM, 170) if following else (16, 16, 20, 255)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=33 * S, fill=fill, outline=outline, width=3 * S)
    im = im.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BOLD, 28)
    if following:
        tw = f.getlength("Following")
        x = (w - (tw + 38)) / 2
        d.line([(x, h / 2), (x + 9, h / 2 + 9), (x + 25, h / 2 - 9)], fill=(*MINT, 255), width=4, joint="curve")
        d.text((x + 38, h / 2), "Following", font=f, fill=(*CREAM, 255), anchor="lm")
    else:
        d.text((w / 2, h / 2), "Follow", font=f, fill=(*NAVY_BTN, 255), anchor="mm")
    return im


def _make_cursor() -> Image.Image:
    S = 4
    im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0))
    pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S))
    im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255),
                               outline=(*DEEP, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)


class OutroWanDrone:
    """Outro bersih menyatu ke latar video (tanpa shape kartu besar & tanpa teks duplikat)."""

    def __init__(self, profil=None, W: int = 720, H: int = 1280):
        profil = profil or {}
        self.W, self.H = W, H
        self.sc = W / 720.0
        self.brand = profil.get("nama", "WanDrone Palembang")
        ig = profil.get("instagram", profil.get("username", "wan.drone.plg")).lstrip("@")
        tt = profil.get("tiktok", "wan.drone").lstrip("@")
        logo_path = profil.get("foto") or None

        av = _load_avatar(logo_path)
        self.avatar = _make_avatar_ring(av, int(176 * self.sc))
        pw = int(460 * self.sc)
        ph = int(76 * self.sc)
        ic = int(46 * self.sc)
        self.pill_ig = _make_pill(_icon_instagram(ic), "Instagram", f"@{ig}", pw, ph)
        self.pill_tt = _make_pill(_icon_tiktok(ic), "TikTok", f"@{tt}", pw, ph)
        self.btn_f = _make_btn(False, int(246 * self.sc), int(66 * self.sc))
        self.btn_g = _make_btn(True, int(246 * self.sc), int(66 * self.sc))
        self.cur = _make_cursor()
        self.f_brand = ImageFont.truetype(FONT_BOLD, int(46 * self.sc))

    def _backdrop(self, base: Image.Image, tl: float) -> Image.Image:
        b = _e_io(tl / 0.45)
        img = base.filter(ImageFilter.GaussianBlur(10 * b)) if b > 0.05 else base.copy()
        z = 1.0 + 0.07 * _cl(tl / OUTRO)
        if z > 1.001:
            img = img.transform(
                (self.W, self.H),
                Image.AFFINE,
                (1 / z, 0, self.W / 2 - self.W / 2 / z, 0, 1 / z, self.H / 2 - self.H / 2 / z),
                Image.BILINEAR,
            )
        arr = np.asarray(img, np.float32)
        arr = arr * (1 - 0.56 * b) + np.array(DEEP, np.float32) * (0.56 * b)
        yb = -180 + (self.H + 360) * _cl(tl / OUTRO)
        band = np.exp(-((np.arange(self.H) - yb) / (160.0 * self.sc)) ** 2)[:, None, None]
        arr += band * 20.0
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

    def frame(self, base_rgb, tl: float) -> np.ndarray:
        base = Image.fromarray(base_rgb.astype(np.uint8)).convert("RGB") if isinstance(base_rgb, np.ndarray) else base_rgb.convert("RGB")
        W, H, s = self.W, self.H, self.sc
        im = self._backdrop(base, tl)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)

        cx, cy = W // 2, int(H * 0.48)

        # Logo bundar langsung menyatu di atas latar video (tanpa kotak besar)
        av_sc = _e_back((tl - 0.10) / 0.38)
        if av_sc > 0.02:
            _paste_scaled(L, self.avatar, cx, cy - int(200 * s), av_sc, _cl((tl - 0.10) / 0.2))

        # Satu judul brand saja (tanpa pengulangan kalimat)
        ta = _e_out((tl - 0.28) / 0.28)
        if ta > 0.01:
            d.text((cx, cy - int(76 * s)), self.brand, font=self.f_brand,
                   fill=(*WHITE_SAFE, int(255 * ta)), anchor="mm",
                   stroke_width=max(2, int(4 * s)), stroke_fill=(12, 16, 36, int(235 * ta)))

        # Pill Instagram & TikTok transparan ringan
        ig_a = _e_back((tl - 0.44) / 0.32)
        if ig_a > 0.02:
            _paste_scaled(L, self.pill_ig, cx, cy + int(16 * s), ig_a, _cl((tl - 0.44) / 0.2))

        tt_a = _e_back((tl - 0.58) / 0.32)
        if tt_a > 0.02:
            _paste_scaled(L, self.pill_tt, cx, cy + int(112 * s), tt_a, _cl((tl - 0.58) / 0.2))

        # Tombol Follow -> Following + animasi kursor klik
        by = cy + int(222 * s)
        bk = _e_back((tl - 0.74) / 0.28)
        press = 0.93 if T_CLICK <= tl < T_CLICK + 0.16 else 1.0
        fol = 1.0 - _e_io((tl - T_DONE) / 0.18)
        btn = Image.new("RGBA", self.btn_f.size, (0, 0, 0, 0))
        if fol > 0.01:
            btn.alpha_composite(_fade(self.btn_f, fol))
        if fol < 0.99:
            btn.alpha_composite(_fade(self.btn_g, 1.0 - fol))
        if bk > 0.02:
            _paste_scaled(L, btn, cx, by, bk * press, _cl((tl - 0.74) / 0.18))

        if T_CLICK <= tl < T_CLICK + 0.35:
            u = (tl - T_CLICK) / 0.35
            r = int((14 + 54 * _e_out(u)) * s)
            rd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(rd).ellipse([cx - r, by - r, cx + r, by + r],
                                       outline=(*YEL, int(230 * (1 - u))), width=max(2, int(3 * s)))
            L.alpha_composite(rd)

        if 0.95 <= tl < 2.55:
            tgt = (cx + int(26 * s), by + int(6 * s))
            st = (W * 0.85, H * 0.88)
            if tl < T_CLICK:
                u = _e_io((tl - 0.95) / (T_CLICK - 0.95))
                ctl = (W * 0.72, H * 0.74)
                px = (1 - u) ** 2 * st[0] + 2 * (1 - u) * u * ctl[0] + u * u * tgt[0]
                py = (1 - u) ** 2 * st[1] + 2 * (1 - u) * u * ctl[1] + u * u * tgt[1]
            elif tl < T_DONE:
                px, py = tgt
            else:
                u = _e_io((tl - T_DONE) / 0.75)
                px, py = tgt[0] + 38 * u * s, tgt[1] + 48 * u * s
            ca = _cl((tl - 0.95) / 0.2) * (_cl((2.55 - tl) / 0.45) if tl > T_DONE else 1.0)
            ks = (0.88 if T_CLICK <= tl < T_CLICK + 0.14 else 1.0) * s
            cs = self.cur.resize((max(1, int(50 * ks)), max(1, int(56 * ks))), Image.BILINEAR)
            _paste_scaled(L, cs, px + 18 * ks, py + 22 * ks, 1.0, ca)

        im.alpha_composite(L)
        return np.asarray(im.convert("RGB"), np.uint8)
