"""gaya_fyp4.py — lapisan desain fyp4 untuk mesin fyp5:
intro thumbnail 2,65 dtk, outro follow (profil, kursor klik Follow -> Following, "WanDrone Palembang!"),
dan audio fyp4 (backsound 28%, SFX 30%, ketikan terpisah puncak 0,30, riser pembuka).
Dipanggil otomatis oleh rakit.render(); tidak perlu diimpor di file adegan.
"""
import os, math, json, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
try:
    from scipy.ndimage import gaussian_filter1d
except ImportError:
    def gaussian_filter1d(x, sigma):
        arr = np.asarray(x, dtype=np.float32)[None, :]
        return cv2.GaussianBlur(arr, (0, 0), float(sigma), sigmaY=0)[0]

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(os.path.dirname(HERE), "assets")
import sys; sys.path.insert(0, HERE)
from intro_thumbnail import Intro, INTRO, T_CLICK, T_DRAG_END, T_WHOOSH

W, H = 720, 1280
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221); DEEP = (13, 20, 48)
NAVY_BTN = (27, 36, 80)
SR = 44100
VOL_SFX = 0.30          # semua SFX 30% (aturan pengguna fyp4/fyp5)
VOL_KETIK = 0.30        # jalur ketikan terpisah, puncak 0,30
VOL_MUSIK = 0.28        # backsound_edukasi.mp3 28%, fade out 3 dtk

_fc = {}
def F(nama, s):
    k = (nama, s)
    if k not in _fc:
        p = os.path.join(ASSET, nama)
        if not os.path.exists(p): p = "/usr/share/fonts/truetype/google-fonts/" + nama
        _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def e_out(x): x = cl(x); return 1 - (1 - x) ** 3
def e_io(x): x = cl(x); return x * x * (3 - 2 * x)
def e_back(x):
    x = cl(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def comp(dst, src, x, y):
    x = int(x); y = int(y); w, h = src.size
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, dst.size[0]), min(y + h, dst.size[1])
    if x1 <= x0 or y1 <= y0: return
    dst.alpha_composite(src.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
def fade(img, k):
    if k >= 0.999: return img
    out = img.copy(); out.putalpha(out.getchannel("A").point(lambda v: int(v * cl(k)))); return out
def paste_scaled(dst, sp, cx, cy, k, alpha=1.0):
    if k <= 0.02 or alpha <= 0.01: return
    w, h = sp.size; s = sp.resize((max(1, int(w * k)), max(1, int(h * k))), Image.BILINEAR)
    comp(dst, fade(s, alpha), cx - s.size[0] / 2, cy - s.size[1] / 2)

# ============================================================ thumbnail
def buat_thumbnail(frame_rgb, judul, out_png, out_meta, chip_label="", chip_value="simpel!", stamp1="", stamp2="", tema="studio"):
    """Thumbnail intro GAYA fyp4 (sama dengan make_thumbnail.py skill fyp4), 1080x1920:
    langit malam + bulan (atau langit siang + matahari + awan bila tema='siang'), chip krem, judul besar Poppins Bold 104 kiri,
    satu *kata kunci* kotak kuning, benda jadi dari video sebagai ilustrasi, stempel opsional."""
    import thumb_fyp4 as T
    T.buat(frame_rgb, judul, out_png, out_meta, chip_label, chip_value, stamp1, stamp2, tema=tema)
    T.pratinjau(out_png, os.path.splitext(out_png)[0] + "_zona_aman.png")
    return out_png

# ============================================================ outro follow
def _avatar_img(foto):
    p = foto if (foto and os.path.exists(foto)) else os.path.join(ASSET, "avatar.jpg")
    im = Image.open(p).convert("RGB"); w, h = im.size; s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))

def _make_avatar(AV, rot):
    S = 4; D = 88; im = Image.new("RGBA", (D * S, D * S), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:D * S, 0:D * S].astype(np.float32)
    a = math.radians(rot); u = ((xx - D * S / 2) * math.cos(a) + (yy - D * S / 2) * math.sin(a)) / (D * S) + 0.5; u = np.clip(u, 0, 1)[..., None]
    c0, c1, c2 = np.array([245, 133, 41.]), np.array([221, 42, 123.]), np.array([129, 52, 175.])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    ring = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D * S, D * S), 0); ImageDraw.Draw(m).ellipse([0, 0, D * S - 1, D * S - 1], fill=255)
    ImageDraw.Draw(m).ellipse([3 * S, 3 * S, D * S - 3 * S - 1, D * S - 3 * S - 1], fill=0)
    ring.putalpha(m); im.alpha_composite(ring)
    pd = D - 12; ph = AV.resize((pd * S, pd * S), Image.LANCZOS).convert("RGBA")
    pm = Image.new("L", (pd * S, pd * S), 0); ImageDraw.Draw(pm).ellipse([0, 0, pd * S - 1, pd * S - 1], fill=255); ph.putalpha(pm)
    im.alpha_composite(ph, (6 * S, 6 * S)); return im.resize((D, D), Image.LANCZOS)

def _btn(following):
    w, h = 170, 54; S = 3; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=16 * S, fill=((*CREAM, 41) if following else (*MINT, 255)))
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    if following:
        f = F("Poppins-Bold.ttf", 22); tw = f.getlength("Following"); x = (w - (tw + 34)) / 2
        d.line([(x, h / 2), (x + 8, h / 2 + 8), (x + 22, h / 2 - 8)], fill=(*MINT, 255), width=3, joint="curve")
        d.text((x + 34, h / 2), "Following", font=f, fill=(*CREAM, 255), anchor="lm")
    else: d.text((w / 2, h / 2), "Follow", font=F("Poppins-Bold.ttf", 24), fill=(*NAVY_BTN, 255), anchor="mm")
    return im

def _cursor():
    S = 4; im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0)); pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S)); im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255), outline=(*DEEP, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)

class Outro:
    """Outro fyp4 ±3,4 dtk. tl = detik sejak T_OUT. frame(base_rgb, tl) -> np.uint8 RGB."""
    def __init__(self, profil, cta="WanDrone Palembang!"):
        self.UN = "@" + profil.get("username", "wan.drone.plg").lstrip("@")
        self.sub = f'{profil.get("platform", "Instagram")}  ·  {profil.get("nama", "WanDrone Palembang")}'
        AV = _avatar_img(profil.get("foto")); self.AVS = {r: _make_avatar(AV, r) for r in range(0, 91, 15)}
        self.BF, self.BG = _btn(False), _btn(True); self.CUR = _cursor(); self.CTA = cta
        self.kunci = cta.split()[-1]

    def latar(self, base, tl):
        """Frame terakhir di-blur (naik 0,45 dtk), zoom pelan 1,00->1,10, dim navy, sapuan cahaya."""
        b = e_io(tl / 0.45); sig = 7.0 * b
        img = cv2.GaussianBlur(base, (0, 0), sig) if sig > 0.3 else base.copy()
        z = 1.0 + 0.10 * cl(tl / 3.4)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        img = img.astype(np.float32); img = img * (1 - 0.45 * b) + np.array(DEEP, np.float32) * 0.45 * b
        yb = -200 + (H + 400) * cl(tl / 3.4); band = np.exp(-((np.arange(H) - yb) / 160.0) ** 2)[:, None, None]
        img += band * 18
        return np.clip(img, 0, 255).astype(np.uint8)

    def frame(self, base, tl):
        im = Image.fromarray(self.latar(base, tl)).convert("RGBA")
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        UN = self.UN; fu = F("Poppins-Bold.ttf", 34); U = fu.getlength(UN); total = 88 + 18 + U + 24 + 170
        x0 = (W - total) / 2; cy = 560
        a_row = cl((tl - 0.05) / 0.15); off = -220 * (1 - e_back((tl - 0.05) / 0.4))
        if a_row > 0:
            ks = e_back((tl - 0.15) / 0.3); rot = int(round(90 * cl((tl - 0.15) / 0.9) / 15)) * 15
            paste_scaled(L, self.AVS[rot], x0 + 44 + off, cy, ks, a_row)
            n = int(cl(int((tl - 0.35) * 22) + 1, 0, len(UN))); ux = x0 + 88 + 18 + off
            for i in range(n):
                d.text((ux + fu.getlength(UN[:i]), cy - 40), UN[i], font=fu, fill=(*(MINT if i == 0 else CREAM), int(255 * a_row)), anchor="la")
            sa = e_out((tl - 0.95) / 0.2)
            if sa > 0: d.text((ux, cy + 8), self.sub, font=F("Poppins-Medium.ttf", 21), fill=(*CREAM, int(153 * sa)), anchor="la")
            bx = x0 + 88 + 18 + U + 24 + 85; kb = e_back((tl - 0.95) / 0.25)
            press = 0.93 if 1.70 <= tl < 1.90 else 1.0; hover = 1.55 <= tl < 1.78
            fol = 1 - e_io((tl - 1.78) / 0.18)
            btn = Image.new("RGBA", (170, 54), (0, 0, 0, 0))
            if fol > 0.01: btn.alpha_composite(fade(self.BF, fol))
            if fol < 0.99: btn.alpha_composite(fade(self.BG, 1 - fol))
            if hover:
                ov = Image.new("RGBA", (170, 54), (255, 255, 255, 0)); ov.putalpha(btn.getchannel("A").point(lambda v: int(v * 0.16))); btn.alpha_composite(ov)
            if kb > 0.02: paste_scaled(L, btn, bx, cy, kb * press)
            if 1.0 <= tl < 2.3:                                       # kursor
                tgt = (bx - 85 + 170 * 0.62, cy - 27 + 54 * 0.62); st = (650, 860)
                if tl < 1.65:
                    u = e_io((tl - 1.0) / 0.65); ctl = (520, 900)
                    px = (1 - u) ** 2 * st[0] + 2 * (1 - u) * u * ctl[0] + u * u * tgt[0]; py = (1 - u) ** 2 * st[1] + 2 * (1 - u) * u * ctl[1] + u * u * tgt[1]
                elif tl < 1.78: px, py = tgt
                else: u = e_io((tl - 1.78) / 0.52); px, py = tgt[0] + 30 * u, tgt[1] + 40 * u
                ca = cl((tl - 1.0) / 0.2) * (cl((2.3 - tl) / 0.5) if tl > 1.78 else 1); k2 = 0.88 if 1.70 <= tl < 1.90 else 1.0
                cs = self.CUR.resize((int(50 * k2), int(56 * k2)), Image.BILINEAR); comp(L, fade(cs, ca), px - 4 * k2, py - 2 * k2)
                if 1.70 <= tl < 2.05:
                    u = (tl - 1.70) / 0.35; r = int(8 + 40 * e_out(u))
                    d.ellipse([tgt[0] - r, tgt[1] - r, tgt[0] + r, tgt[1] + r], outline=(*MINT, int(220 * (1 - u))), width=3)
        if tl >= 1.9:                                                # teks CTA diketik
            f = F("Poppins-Bold.ttf", 36); CTA = self.CTA; n = int(cl(int((tl - 1.9) * 25) + 1, 0, len(CTA)))
            ks = CTA.rfind(self.kunci); cx0 = (W - f.getlength(CTA)) / 2; y = cy + 110
            for i in range(n): d.text((cx0 + f.getlength(CTA[:i]), y), CTA[i], font=f, fill=(*(YEL if i >= ks else CREAM), 255), anchor="la")
            if tl >= 2.7:
                p = e_out((tl - 2.7) / 0.2); xa = cx0 + f.getlength(CTA[:ks]); xb = xa + (f.getlength(CTA) - f.getlength(CTA[:ks])) * p
                pts = [(xa + i * (xb - xa) / 24, y + 52 + 3 * math.sin(i * 1.1)) for i in range(25)]; d.line(pts, fill=(*RED, 255), width=4, joint="curve")
        im.alpha_composite(L); return np.asarray(im.convert("RGB"))

# ============================================================ audio fyp4
def _baca(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).copy(); return x / (np.max(np.abs(x)) + 1e-9)
def _T(d): return np.arange(int(SR * d)) / SR
def klik_mouse(seed=3):
    r = np.random.default_rng(seed)
    def tk(dur, f, decay, amp):
        n = int(SR * dur); t = np.arange(n) / SR; nz = np.diff(r.standard_normal(n), prepend=0)
        return amp * (0.6 * nz / np.max(np.abs(nz)) * np.exp(-t * decay) + 0.5 * np.sin(2 * np.pi * f * t) * np.exp(-t * decay * 0.5))
    down = tk(0.035, 2600, 260, 1.0); up = tk(0.025, 3400, 320, 0.55)
    out = np.zeros(int(SR * 0.12), dtype=np.float32); out[:len(down)] += down; a = int(0.07 * SR); out[a:a + len(up)] += up
    return (out / np.max(np.abs(out))).astype(np.float32)
def whoosh(dur=0.45, seed=1):
    r = np.random.default_rng(seed); n = r.standard_normal(int(SR * dur)); t = np.linspace(0, 1, len(n))
    sig = gaussian_filter1d(n, 14) - gaussian_filter1d(n, 60); env = np.sin(np.pi * t) ** 2
    return (sig / np.max(np.abs(sig)) * env).astype(np.float32)
def riser(dur=0.55):
    r = np.random.default_rng(9); n = int(SR * dur); t = np.linspace(0, 1, n); nz = r.standard_normal(n)
    hp = nz - gaussian_filter1d(nz, 8); f = 300 + 1700 * t ** 2; tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    out = (0.5 * hp / np.max(np.abs(hp)) + 0.5 * tone) * t ** 2; return (out / np.max(np.abs(out))).astype(np.float32)
def potongan_ketik(src, n_huruf, cps, seed=0):
    r = np.random.default_rng(seed); n = int(SR * (n_huruf / cps + 0.06))
    if n <= len(src): a = int(r.uniform(0, len(src) - n)); seg = src[a:a + n].copy()
    else: seg = np.tile(src, n // len(src) + 1)[:n].copy()
    fi, fo = int(SR * 0.006), int(SR * 0.045); seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
    return seg
def _taruh(tr, clip, t):
    a = int(t * SR)
    if a < 0: clip = clip[-a:]; a = 0
    if a >= len(tr): return
    clip = clip[:len(tr) - a]; tr[a:a + len(clip)] += clip

PRIORITAS = {"wow": 5, "salah": 4, "correct": 4, "ding": 3, "slip": 2, "pop": 1}
def jadwal(vid, off, t_outro):
    """Daftar SFX bawaan fyp4 (waktu file). Jarak antar SFX bawaan >= 1,5 dtk (yang prioritas rendah dibuang)."""
    import re
    ev = []      # (t, nama)
    n_salah = n_corr = n_ding = n_slip = 0
    for li, L in enumerate(vid.langkah):
        if L.outro: continue
        s = vid.l_mulai[li]; fs = [m for m, l, _ in vid.frasa if l == li]
        teks = " ".join(L.frasa).lower()
        if L.selamat: ev.append((off + s - 0.25, "wow")); continue
        if re.match(r"^(tapi|but|namun|sayangnya)\b", teks):
            if n_salah < 2: ev.append((off + s, "salah")); n_salah += 1
            elif n_slip < 4: ev.append((off + s, "slip")); n_slip += 1
        for fi, f in enumerate(L.frasa):
            if re.search(r"\b(itulah|jadilah|sudah membuat|sudah punya|that's|you've made|you've got)\b", f.lower()):
                if n_corr < 2: ev.append((off + fs[min(fi, len(fs) - 1)], "correct")); n_corr += 1
                elif n_ding < 2: ev.append((off + fs[min(fi, len(fs) - 1)], "ding")); n_ding += 1
        for n_ in L.baru:
            if li == 0 and vid.kepala <= 0: continue
            k = L.muncul.get(n_); t0 = fs[k] if (k is not None and k < len(fs)) else s
            ev.append((off + t0 + 0.05, "pop"))
    ev.sort(key=lambda e: (-PRIORITAS[e[1]], e[0])); pilih = []
    for t, nm in ev:
        if all(abs(t - u) >= 1.5 for u, _ in pilih): pilih.append((t, nm))
    if t_outro is not None:                       # SFX outro fyp4 (menggantikan yang bertabrakan)
        To = off + t_outro
        pilih = [(t, nm) for t, nm in pilih if t < To - 0.6]
        pilih += [(To + 0.15, "pop"), (To + 1.78, "pop"), (To + 2.70, "ding")]
    return sorted(pilih)

def buat_audio(vid, total_file, off, out_sfx, out_ketik):
    """Tulis dua wav mono: bus SFX (semua 30%) dan jalur ketikan (puncak 0,30)."""
    n = int(SR * total_file) + SR; sfx = np.zeros(n, np.float32); ket = np.zeros(n, np.float32)
    file = {k: os.path.join(ASSET, f"sfx_{k}.mp3") for k in PRIORITAS}
    klip = {k: _baca(p) for k, p in file.items() if os.path.exists(p)}
    if "ding" in klip: klip["ding"] = klip["ding"][:int(1.2 * SR)] * np.r_[np.ones(int(1.1 * SR)), np.linspace(1, 0, int(0.1 * SR))][:int(1.2 * SR)]
    if "wow" in klip:
        w_ = klip["wow"][:int(2.4 * SR)].copy(); w_[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR)); klip["wow"] = w_
    off_klip = {"ding": 0.14}
    log = []
    if off > 0:                                   # intro: riser pembuka, klik, pop, whoosh
        rp = os.path.join(ASSET, "riser_pembuka.mp3")
        if os.path.exists(rp): _taruh(sfx, _baca(rp) * VOL_SFX, 0.0); log.append((0.0, "riser_pembuka"))
        _taruh(sfx, klik_mouse() * VOL_SFX, T_CLICK); _taruh(sfx, klip.get("pop", np.zeros(1)) * VOL_SFX, T_DRAG_END)
        _taruh(sfx, whoosh(0.5, 2) * VOL_SFX, T_WHOOSH - 0.1)
    for t, nm in jadwal(vid, off, vid.t_outro):
        if nm in klip: _taruh(sfx, klip[nm] * VOL_SFX, t - off_klip.get(nm, 0.0)); log.append((round(t, 2), nm))
    for li, L in enumerate(vid.langkah):         # whoosh tipis tiap pindah langkah + riser sebelum "Selamat"
        if li == 0 or L.outro: continue
        s = off + vid.l_mulai[li]
        if L.selamat: _taruh(sfx, riser(0.55) * VOL_SFX * 0.8, s - 0.8)
        elif L.kam is not None or L.fokus: _taruh(sfx, whoosh(0.4, li) * VOL_SFX * 0.55, s - 0.18)
    if vid.t_outro is not None:
        To = off + vid.t_outro
        _taruh(sfx, whoosh(0.45, 7) * VOL_SFX * 0.8, To + 0.05); _taruh(sfx, klik_mouse() * VOL_SFX, To + 1.70)
    # dengung mesin halus saat benda bekerja (opsional, langkah dengung=True)
    hum = os.path.join(ASSET, "sfx_hum.mp3")
    if os.path.exists(hum) and not getattr(vid, "tanpa_sfx", False):
        hm = _baca(hum)
        for li, L in enumerate(vid.langkah):
            if not L.dengung: continue
            a = vid.l_mulai[li]; b = vid.l_mulai[li + 1] if li + 1 < len(vid.l_mulai) else vid.durasi_isi
            m = int((b - a) * SR); seg = np.tile(hm, m // len(hm) + 1)[:m] * VOL_SFX * 0.35
            fd = min(int(0.3 * SR), m // 2); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
            _taruh(sfx, seg, off + a)
    # ketikan: tiap frasa caption + username & CTA outro
    src = _baca(os.path.join(ASSET, "typing-noises.mp3"))
    if not getattr(vid, "tanpa_caption", False):
        for li, L in enumerate(vid.langkah):
            if L.outro: continue
            fs = [m for m, l, _ in vid.frasa if l == li]
            for fi, f in enumerate(L.frasa):
                cps = vid.cps_frasa(li, fi); _taruh(ket, potongan_ketik(src, len(f), cps, li * 10 + fi), off + fs[fi])
    if vid.t_outro is not None:
        To = off + vid.t_outro; un = vid.profil.get("username", "")
        _taruh(ket, potongan_ketik(src, len(un) + 1, 22, 91), To + 0.35); _taruh(ket, potongan_ketik(src, 20, 25, 92), To + 1.9)
    if getattr(vid, "tanpa_sfx", False): sfx[:] = 0
    ket = ket / (np.max(np.abs(ket)) + 1e-9) * VOL_KETIK
    import wave
    for arr, path in ((sfx, out_sfx), (ket, out_ketik)):
        a = np.clip(arr[:int(SR * total_file)], -1, 1); pcm = (a * 32767).astype(np.int16)
        with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return log
