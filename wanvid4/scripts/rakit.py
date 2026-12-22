"""
rakit.py — mesin video fyp5: ALUR skill build ("Kamu baru saja membuat ...!") dengan DESAIN fyp4.
Gaya: objek 3D kartun halus (bayangan pita bersih, kontur navy, kilap), latar malam navy berbintang + grain kertas,
caption kiri-atas Poppins dengan kotak kuning kata kunci + efek ketik, label chip krem, glow kuning,
intro thumbnail 2,65 dtk, outro follow, backsound 28%, SFX fyp4 30%, ketikan 0,30.
Dipakai oleh file adegan (lihat contoh_senter.py). Butuh: gcc, ffmpeg, numpy, opencv, Pillow.
"""
import os, sys, math, re, struct, subprocess, json, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
ASSET = os.path.join(SKILL, "assets")
W, H, FPS = 720, 1280, 30
OUTRO_DUR = 3.4             # outro follow singkat fyp4
GESER_Y = 0.10              # geser NDC: objek ±64 px lebih ke bawah dari tengah (atas untuk caption)
LW, LH = 720, 1280          # fyp5: render 3D langsung di resolusi penuh (tanpa piksel 2x2)
SC = LW / 360               # pengali ukuran piksel efek (mesin asal dirancang di 360 px)

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

PAL = {  # warna dasar bahan (sRGB 0..255)
    "tembaga": hexc("e8932c"), "emas": hexc("e8b43a"), "kuningan": hexc("d9b24a"),
    "baja": hexc("9fadbf"), "besi": hexc("6f7c8e"), "biru_mesin": hexc("3f87ab"),
    "biru": hexc("3a6fd8"), "merah": hexc("d8453f"), "hijau": hexc("2f9370"),
    "hijau_tua": hexc("1f6b55"), "krem": hexc("efe5cc"), "hitam": hexc("2b303c"),
    "putih": hexc("e9eef3"), "air": hexc("4fd3cf"), "kayu": hexc("c88b4f"),
    "oranye": hexc("f07c2a"), "kaca": hexc("bfe6f0"), "ungu": hexc("8a6ad8"),
}
GARIS = (13, 20, 48)           # kontur navy fyp4 #0D1430
EMAS = (252, 213, 99)          # kuning highlight fyp4 #FCD563 (sorot / busur / bar label)
# palet fyp4
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221)
DEEP = (13, 20, 48); NAVY2 = (57, 68, 110); NAVY_BTN = (27, 36, 80)

# ---------------------------------------------------------------- matematika
def rot_m(rx=0, ry=0, rz=0):
    a, b, c = map(math.radians, (rx, ry, rz))
    X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Y @ X @ Z

def mat4(pos=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    M = np.eye(4); s = np.array(scale if np.ndim(scale) else (scale,) * 3, float)
    M[:3, :3] = rot_m(*rot) * s[None, :]; M[:3, 3] = pos; return M

def ease(p):  return p * p * (3 - 2 * p)
def ease_out(p): return 1 - (1 - p) ** 3
def ease_back(p, s=1.7): p -= 1; return p * p * ((s + 1) * p + s) + 1
def lerp(a, b, p): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * p
def clamp01(x): return max(0.0, min(1.0, x))

# ---------------------------------------------------------------- mesh
class Mesh:
    """Segitiga terpisah: P (m,3,3) posisi, N (m,3,3) normal, UV (m,3,2) koordinat tekstur (dipakai shader air)."""
    def __init__(self, P, N, UV=None):
        self.P = np.asarray(P, np.float32).reshape(-1, 3, 3)
        self.N = np.asarray(N, np.float32).reshape(-1, 3, 3)
        self.UV = np.zeros((len(self.P), 3, 2), np.float32) if UV is None else np.asarray(UV, np.float32).reshape(-1, 3, 2)
    def tf(self, M):
        M = np.asarray(M, float); R = M[:3, :3]; Ni = np.linalg.inv(R).T
        P = self.P.reshape(-1, 3) @ R.T + M[:3, 3]
        N = self.N.reshape(-1, 3) @ Ni.T
        N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
        return Mesh(P, N, self.UV)
    def geser(self, x=0, y=0, z=0): return self.tf(mat4((x, y, z)))
    def putar(self, rx=0, ry=0, rz=0): return self.tf(mat4(rot=(rx, ry, rz)))
    def skala(self, sx, sy=None, sz=None):
        return self.tf(mat4(scale=(sx, sx if sy is None else sy, sx if sz is None else sz)))
    def __add__(self, o): return Mesh(np.concatenate([self.P, o.P]), np.concatenate([self.N, o.N]), np.concatenate([self.UV, o.UV]))

def gabung(*ms):
    out = ms[0]
    for m in ms[1:]: out = out + m
    return out

def _quad(P, N, a, b, c, d, na, nb, nc, nd):
    P += [(a, b, c), (a, c, d)]; N += [(na, nb, nc), (na, nc, nd)]

def kotak(sx, sy, sz):
    """Balok berpusat di titik asal."""
    x, y, z = sx / 2, sy / 2, sz / 2; P, N = [], []
    faces = [((1, 0, 0), [(x, -y, -z), (x, y, -z), (x, y, z), (x, -y, z)]),
             ((-1, 0, 0), [(-x, -y, z), (-x, y, z), (-x, y, -z), (-x, -y, -z)]),
             ((0, 1, 0), [(-x, y, -z), (-x, y, z), (x, y, z), (x, y, -z)]),
             ((0, -1, 0), [(-x, -y, z), (-x, -y, -z), (x, -y, -z), (x, -y, z)]),
             ((0, 0, 1), [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]),
             ((0, 0, -1), [(x, -y, -z), (-x, -y, -z), (-x, y, -z), (x, y, -z)])]
    for n, q in faces: _quad(P, N, *q, n, n, n, n)
    return Mesh(P, N)

def kotak_halus(sx, sy, sz, r=None):
    """Balok bersudut bevel halus (mengurangi kesan mengotak & menangkap kilap tepi)."""
    r = min(sx, sy, sz) * 0.14 if r is None else min(float(r), min(sx, sy, sz) * 0.45)
    if r <= 1e-4:
        return kotak(sx, sy, sz)
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    ix, iy, iz = hx - r, hy - r, hz - r
    P, N = [], []
    def add_tri(a, b, c, n):
        a, b, c, n = map(lambda v: np.asarray(v, float), (a, b, c, n))
        nl = np.linalg.norm(n); n = n / (nl if nl > 1e-9 else 1.0)
        if np.dot(np.cross(b - a, c - a), n) < 0:
            b, c = c, b
        P.append((tuple(a), tuple(b), tuple(c))); N.append((tuple(n),) * 3)
    def add_q(a, b, c, d, n):
        add_tri(a, b, c, n); add_tri(a, c, d, n)
    # 6 sisi utama
    for s in (-1, 1):
        add_q((s*hx, -iy, -iz), (s*hx, iy, -iz), (s*hx, iy, iz), (s*hx, -iy, iz), (s, 0, 0))
        add_q((-ix, s*hy, -iz), (-ix, s*hy, iz), (ix, s*hy, iz), (ix, s*hy, -iz), (0, s, 0))
        add_q((-ix, -iy, s*hz), (ix, -iy, s*hz), (ix, iy, s*hz), (-ix, iy, s*hz), (0, 0, s))
    # 12 tepi bevel + 8 sudut
    for sy_ in (-1, 1):
        for sz_ in (-1, 1):
            add_q((-ix, sy_*hy, sz_*iz), (ix, sy_*hy, sz_*iz), (ix, sy_*iy, sz_*hz), (-ix, sy_*iy, sz_*hz), (0, sy_, sz_))
    for sx_ in (-1, 1):
        for sz_ in (-1, 1):
            add_q((sx_*hx, -iy, sz_*iz), (sx_*hx, iy, sz_*iz), (sx_*ix, iy, sz_*hz), (sx_*ix, -iy, sz_*hz), (sx_, 0, sz_))
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            add_q((sx_*hx, sy_*iy, -iz), (sx_*hx, sy_*iy, iz), (sx_*ix, sy_*hy, iz), (sx_*ix, sy_*hy, -iz), (sx_, sy_, 0))
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            for sz_ in (-1, 1):
                add_tri((sx_*hx, sy_*iy, sz_*iz), (sx_*ix, sy_*hy, sz_*iz), (sx_*ix, sy_*iy, sz_*hz), (sx_, sy_, sz_))
    return Mesh(P, N)

def kapsul(r, h, seg=24):
    """Silinder berujung membulat (kapsul) sepanjang sumbu Y."""
    r = float(r); body = max(0.0, float(h) - 2 * r)
    prof = [(r * math.sin(a), -body / 2 - r * math.cos(a)) for a in np.linspace(1e-3, math.pi / 2, 6)]
    prof += [(r * math.sin(a), body / 2 - r * math.cos(a)) for a in np.linspace(math.pi / 2, math.pi - 1e-3, 6)]
    return bubut(prof, seg, halus=True)

def bubut(profil, seg=32, halus=False, tutup=True):
    """Benda putar (lathe) mengelilingi sumbu Y. profil = [(r, y), ...] dari bawah ke atas.
    halus=True untuk bola/kubah (normal profil dirata-rata). tutup=False untuk mangkuk/corong terbuka."""
    pr = np.array(profil, float); P, N = [], []
    th = np.linspace(0, 2 * np.pi, seg + 1)
    segn = []
    for i in range(len(pr) - 1):
        dr, dy = pr[i + 1] - pr[i]; l = math.hypot(dr, dy) + 1e-9; segn.append((dy / l, -dr / l))
    def pn(i, j):  # normal 2D (nr, ny) untuk titik i pada segmen j
        if not halus: return segn[j]
        a = segn[max(0, i - 1)] if i > 0 else segn[0]; b = segn[min(i, len(segn) - 1)]
        v = np.array(a) + np.array(b); return v / (np.linalg.norm(v) + 1e-9)
    for j in range(len(pr) - 1):
        r0, y0 = pr[j]; r1, y1 = pr[j + 1]; n0 = pn(j, j); n1 = pn(j + 1, j)
        for k in range(seg):
            c0, s0, c1, s1 = math.cos(th[k]), math.sin(th[k]), math.cos(th[k + 1]), math.sin(th[k + 1])
            a = (r0 * c0, y0, r0 * s0); b = (r0 * c1, y0, r0 * s1); c = (r1 * c1, y1, r1 * s1); d = (r1 * c0, y1, r1 * s0)
            na = (n0[0] * c0, n0[1], n0[0] * s0); nb = (n0[0] * c1, n0[1], n0[0] * s1)
            nc = (n1[0] * c1, n1[1], n1[0] * s1); nd = (n1[0] * c0, n1[1], n1[0] * s0)
            _quad(P, N, a, d, c, b, na, nd, nc, nb)
    for (r, y), ny in ((pr[0], -1), (pr[-1], 1)):
        if r > 1e-6 and tutup:
            for k in range(seg):
                a = (0, y, 0); b = (r * math.cos(th[k]), y, r * math.sin(th[k])); c = (r * math.cos(th[k + 1]), y, r * math.sin(th[k + 1]))
                P.append((a, b, c) if ny < 0 else (a, c, b)); N.append(((0, ny, 0),) * 3)
    return Mesh(P, N)

def silinder(r, h, seg=32): return bubut([(r, -h / 2), (r, h / 2)], seg)
def kerucut(r, h, seg=32): return bubut([(r, 0), (1e-4, h)], seg)
def bola(r, seg=28):
    prof = [(r * math.sin(a), -r * math.cos(a)) for a in np.linspace(1e-3, math.pi - 1e-3, seg // 2 + 1)]
    return bubut(prof, seg, halus=True)

def cincin(r_luar_fn, r_dalam, h, seg=96):
    """Pelat/ring diekstrusi sepanjang Y (berpusat). r_luar_fn: angka atau fungsi(theta)->r. Untuk roda gigi, ring, cakram."""
    f = r_luar_fn if callable(r_luar_fn) else (lambda t, R=r_luar_fn: R)
    th = np.linspace(0, 2 * np.pi, seg + 1); P, N, UV = [], [], []
    ro = np.array([f(t) for t in th]); y0, y1 = -h / 2, h / 2
    for k in range(seg):
        c0, s0, c1, s1 = math.cos(th[k]), math.sin(th[k]), math.cos(th[k + 1]), math.sin(th[k + 1])
        o0 = (ro[k] * c0, ro[k] * s0); o1 = (ro[k + 1] * c1, ro[k + 1] * s1)
        i0 = (r_dalam * c0, r_dalam * s0); i1 = (r_dalam * c1, r_dalam * s1)
        for y, n in ((y1, (0, 1, 0)), (y0, (0, -1, 0))):
            q = [(i0[0], y, i0[1]), (i1[0], y, i1[1]), (o1[0], y, o1[1]), (o0[0], y, o0[1])]
            uq = [(r_dalam, k / seg), (r_dalam, (k + 1) / seg), (ro[k + 1], (k + 1) / seg), (ro[k], k / seg)]
            if n[1] < 0: q = q[::-1]; uq = uq[::-1]
            _quad(P, N, *q, n, n, n, n); UV += [(uq[0], uq[1], uq[2]), (uq[0], uq[2], uq[3])]
        ex, ez = o1[0] - o0[0], o1[1] - o0[1]; l = math.hypot(ex, ez) + 1e-9; n = (ez / l, 0, -ex / l)
        if n[0] * (o0[0] + o1[0]) + n[2] * (o0[1] + o1[1]) < 0: n = (-n[0], 0, -n[2])
        _quad(P, N, (o0[0], y0, o0[1]), (o0[0], y1, o0[1]), (o1[0], y1, o1[1]), (o1[0], y0, o1[1]), n, n, n, n)
        UV += [((ro[k], 0),) * 3, ((ro[k], 0),) * 3]
        if r_dalam > 1e-6:
            ni0 = (-c0, 0, -s0); ni1 = (-c1, 0, -s1)
            _quad(P, N, (i1[0], y0, i1[1]), (i1[0], y1, i1[1]), (i0[0], y1, i0[1]), (i0[0], y0, i0[1]), ni1, ni1, ni0, ni0)
            UV += [((r_dalam, 0),) * 3, ((r_dalam, 0),) * 3]
    return Mesh(P, N, UV)

def roda_gigi(r, gigi=16, h=0.15, lubang=0.1, tinggi=None):
    t_h = tinggi if tinggi else r * 0.14
    def f(t):
        u = (t * gigi / (2 * math.pi)) % 1.0
        k = 1.0 if 0.15 < u < 0.45 else (u / 0.15 if u <= 0.15 else (max(0, (0.6 - u) / 0.15) if u < 0.6 else 0))
        return r - t_h / 2 + t_h * min(1, k)
    return cincin(f, lubang, h, seg=gigi * 12)

def sapuan(jalur, r=0.05, seg=14, tutup=True, rapat=1.0):
    """Tabung mengikuti jalur 3D (kabel, pipa bengkok, benang, kawat, aliran air).
    r boleh angka, larik per titik, atau fungsi(s 0..1)->r.  UV: u = panjang jalur x rapat (untuk garis alir air),
    v = keliling 0..1."""
    pts = np.asarray(jalur, float); P, N, UV = [], [], []
    n = len(pts); sfrac = np.linspace(0, 1, n)
    rr = np.array([r(x) for x in sfrac]) if callable(r) else (np.full(n, r) if np.ndim(r) == 0 else np.asarray(r, float))
    seglen = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; uu = seglen * rapat
    tang = np.gradient(pts, axis=0); tang /= np.linalg.norm(tang, axis=1, keepdims=True) + 1e-9
    up = np.array([0, 1, 0]) if abs(tang[0][1]) < 0.9 else np.array([1, 0, 0])
    nrm = np.cross(tang[0], up); nrm /= np.linalg.norm(nrm); rings = []
    for i in range(n):
        if i > 0:
            nrm = nrm - tang[i] * np.dot(nrm, tang[i]); nrm /= np.linalg.norm(nrm) + 1e-9
        bn = np.cross(tang[i], nrm)
        rings.append([(math.cos(a_) * nrm + math.sin(a_) * bn) for a_ in np.linspace(0, 2 * np.pi, seg + 1)])
    vv = np.linspace(0, 1, seg + 1)
    for i in range(n - 1):
        for k in range(seg):
            a_, b_ = rings[i][k], rings[i][k + 1]; c_, d_ = rings[i + 1][k + 1], rings[i + 1][k]
            pa, pb = pts[i] + rr[i] * a_, pts[i] + rr[i] * b_; pc, pd = pts[i + 1] + rr[i + 1] * c_, pts[i + 1] + rr[i + 1] * d_
            P += [(pa, pb, pc), (pa, pc, pd)]; N += [(a_, b_, c_), (a_, c_, d_)]
            ua, ub, uc, ud = (uu[i], vv[k]), (uu[i], vv[k + 1]), (uu[i + 1], vv[k + 1]), (uu[i + 1], vv[k])
            UV += [(ua, ub, uc), (ua, uc, ud)]
    if tutup:
        for i, sg in ((0, -1), (n - 1, 1)):
            for k in range(seg):
                tri = (pts[i], pts[i] + rr[i] * rings[i][k], pts[i] + rr[i] * rings[i][k + 1])
                P.append(tri if sg > 0 else tri[::-1]); N.append((tang[i] * sg,) * 3); UV.append(((uu[i], 0),) * 3)
    return Mesh(P, N, UV)

def heliks(r, tinggi, putaran, n_per=24):
    t = np.linspace(0, 2 * np.pi * putaran, int(putaran * n_per) + 2)
    return np.stack([r * np.cos(t), np.linspace(0, tinggi, len(t)), r * np.sin(t)], 1)

def busur_jalur(r, a0, a1, n=40, y=0):
    t = np.radians(np.linspace(a0, a1, n)); return np.stack([r * np.cos(t), np.full(n, y), r * np.sin(t)], 1)

def torus(R, r, seg=48, seg2=12):
    return sapuan(busur_jalur(R, 0, 360, seg + 1), r, seg2, tutup=False)

def bezier(p0, p1, p2, p3, n=30):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = map(np.asarray, (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3

# ---------------------------------------------------------------- detail mekanis (pakai banyak supaya benda tidak polos)
def baut(r=0.045, h=0.04):
    """Kepala baut segi enam + ring, menghadap +Y."""
    return cincin(r, 0.0, h, seg=6).geser(0, h / 2, 0) + cincin(r * 1.35, 0.0, h * 0.35, seg=24)

def lingkar_baut(R, n, r=0.045, h=0.04, sudut0=0):
    """n baut melingkar berjari-jari R di bidang XZ, menghadap +Y (putar mesh sesuai bidang tujuan)."""
    m = None
    for k in range(n):
        a = math.radians(sudut0 + k * 360 / n)
        b = baut(r, h).geser(R * math.cos(a), 0, R * math.sin(a)); m = b if m is None else m + b
    return m

def flens(r_luar, r_dalam, tebal, n_baut=6, r_baut=None):
    """Flens (piringan sambungan) sumbu Y dengan baut di permukaan atas."""
    rb = r_baut if r_baut else (r_luar + r_dalam) / 2
    return cincin(r_luar, r_dalam, tebal, seg=48) + lingkar_baut(rb, n_baut, r=(r_luar - r_dalam) * 0.18, h=tebal * 0.6).geser(0, tebal / 2, 0)

def sirip_aksial(R, panjang, n=24, tinggi=0.06, tebal=0.035, lewati=()):
    """Sirip pendingin memanjang di sekeliling silinder bersumbu Y."""
    m = None
    for k in range(n):
        if k in lewati: continue
        f = kotak(tebal, panjang, tinggi).geser(0, 0, R + tinggi / 2 - 0.01).putar(ry=k * 360 / n)
        m = f if m is None else m + f
    return m

def pelat_nama(w, h, baris=3):
    """Pelat nama logam tipis dengan garis-garis 'tulisan' timbul (menghadap +Z)."""
    m = kotak(w, h, 0.02)
    for i in range(baris):
        y = h * 0.3 - i * h * 0.3
        m = m + kotak(w * (0.75 - 0.15 * (i % 2)), h * 0.08, 0.03).geser(0, y, 0.01)
    return m

def rumah_silinder(r, h, flens_a=True, flens_b=True, sirip=8, baut=6):
    """Rumah silinder detail siap pakai (flens, baut, & sirip pendingin) dalam 1 panggilan."""
    m = silinder(r, h)
    if sirip > 0:
        m = m + sirip_aksial(r, h * 0.72, n=sirip, tinggi=r * 0.14, tebal=max(0.02, r * 0.08))
    if flens_a:
        m = m + flens(r * 1.24, r * 0.88, max(0.04, h * 0.08), n_baut=baut).geser(0, h / 2, 0)
    if flens_b:
        m = m + flens(r * 1.24, r * 0.88, max(0.04, h * 0.08), n_baut=baut).putar(rx=180).geser(0, -h / 2, 0)
    return m

def sudu_lembar(r0, r1, lengkung, tinggi, n=14, tebal=0.02):
    """Satu sudu melengkung berupa lembaran (bukan pipa), sumbu putar Y."""
    P, N = [], []
    t = np.linspace(0, 1, n); ang = lengkung * t; rr = r0 + (r1 - r0) * t
    pts = np.stack([rr * np.cos(ang), np.zeros(n), rr * np.sin(ang)], 1)
    m = None
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]; d = b - a; L = np.linalg.norm(d)
        seg = kotak(L * 1.05, tinggi, tebal).putar(ry=-math.degrees(math.atan2(d[2], d[0]))).geser(*((a + b) / 2))
        m = seg if m is None else m + seg
    return m

def saring_bangun(m0, m, cara, q):
    """Ambil sebagian segitiga sesuai progres pembentukan q (0..1). m0 = mesh lokal (untuk urutan), m = mesh dunia.
    Mengembalikan (mesh terpotong, penanda segitiga tepi pembentukan)."""
    ntri = len(m0.P)
    if ntri == 0: return m, None
    u = m0.UV[:, :, 0].mean(1)
    if cara == "auto": cara = "tumbuh" if (np.abs(u) > 1e-6).mean() > 0.6 else "sapu"
    if cara == "tumbuh" and (np.abs(u) > 1e-6).mean() > 0.3:
        key = u
    elif cara == "susun":
        key = np.arange(ntri, dtype=np.float32)
    else:   # sapu: bawah -> atas pada sumbu Y lokal
        key = m0.P[:, :, 1].mean(1)
    lo, hi = float(key.min()), float(key.max()); rng = max(hi - lo, 1e-6)
    thr = lo + rng * (ease_out(q) * 1.02)
    keep = key <= thr
    tepi = (thr - key[keep]) < rng * (0.06 if cara != "susun" else 0.04)
    return Mesh(m.P[keep], m.N[keep], m.UV[keep]), tepi

# ---------------------------------------------------------------- bagian & langkah
class Bagian:
    def __init__(self, nama, mesh, warna, pos=(0, 0, 0), rot=(0, 0, 0), skala=1.0, induk=None, kilap=0.0, bening=0.0, air=None):
        self.nama, self.mesh, self.induk, self.kilap = nama, mesh, induk, kilap
        # air: None = benda biasa; dict(jenis="alir"|"kolam"|"radial", laju=putaran pola/dtk, pekat=0..1)
        # mesh boleh fungsi(T)->Mesh untuk bentuk yang berubah tiap frame (pancuran, gelombang)
        self.air = air
        self.bening = bening      # 0 = padat; 0.3–0.6 = tembus pandang (air, kaca)
        self.warna = np.array(PAL.get(warna, warna) if isinstance(warna, str) else warna, float) / 255
        self.pos0, self.rot0, self.skala0 = tuple(pos), tuple(rot), skala
        self.id = 0

class Kam:
    """Kamera orbit. Tiap nilai boleh tuple (awal, akhir) untuk gerak dalam satu langkah."""
    def __init__(self, target=(0, 0.6, 0), yaw=-30, pitch=18, jarak=6.0, fov=30):
        self.target, self.yaw, self.pitch, self.jarak, self.fov = target, yaw, pitch, jarak, fov
    def at(self, p):
        def v(x):
            if isinstance(x, tuple) and len(x) == 2 and np.ndim(x[0]) == np.ndim(x[1]) and (np.ndim(x[0]) or isinstance(x[0], (int, float))):
                if np.ndim(x[0]) == 0: return x[0] + (x[1] - x[0]) * ease(p)
            return x
        tg = self.target
        if isinstance(tg, tuple) and len(tg) == 2 and np.ndim(tg[0]) == 1: tg = lerp(tg[0], tg[1], ease(p))
        return np.array(tg, float), v(self.yaw), v(self.pitch), v(self.jarak), self.fov

class Langkah:
    """Satu langkah cerita. teks: frasa dipisah '|'  (tiap frasa = satu caption).
    baru: bagian yang masuk di langkah ini (animasi masuk + sorot emas + pop).
    label: {nama_bagian: 'TEKS'} atau {nama: ('TEKS', warna_bar, (dx,dy,dz))}.
    sorot: bagian yang diberi garis emas sepanjang langkah.  tampil: hanya bagian ini yang terlihat.
    sembunyi: bagian yang disembunyikan mulai langkah ini.  gerak: fungsi(c) untuk animasi khusus.
    masuk: arah datang bagian baru ('atas','kiri','kanan','depan','skala').  selamat=True untuk penutup."""
    def __init__(self, teks, kam=None, baru=(), label=None, sorot=(), tampil=None, sembunyi=(),
                 gerak=None, masuk="atas", selamat=False, lantai_emas=False, sfx=None, dengung=False,
                 bangun="auto", lama_bangun=1.4, fokus=None, zoom=1.0, sendiri=0, muncul=None, outro=False,
                 tema=None):
        # fyp5: tandai SATU kata kunci per kalimat dengan *bintang* -> kotak kuning di caption
        self.teks = teks; self.frasa_asli = [f.strip() for f in teks.split("|") if f.strip()]
        self.frasa = [f.replace("*", "") for f in self.frasa_asli]
        self.outro = outro       # langkah penutup otomatis "Follow WanDrone Palembang!" (dibuat mesin)
        self.tema = tema         # opsional: ganti latar interaktif per langkah (multi-lokasi)
        self.kam = kam; self.baru = list(baru); self.label = label or {}; self.sorot = list(sorot)
        self.tampil = tampil; self.sembunyi = list(sembunyi); self.gerak = gerak; self.masuk = masuk
        self.selamat = selamat; self.lantai_emas = lantai_emas; self.sfx = sfx or []
        self.dengung = dengung   # True: dengung mesin halus sepanjang langkah (benda berputar/menyala)
        # bangun: cara komponen baru dibentuk (jangan muncul tiba-tiba). Teks atau dict {nama: cara}.
        #   "tumbuh" = terbentuk mengikuti jalurnya (kawat, kumparan, pegas, pipa, air)
        #   "susun"  = potongan muncul satu per satu sesuai urutan dibuat (sirip, baut, sudu, kumparan per gigi)
        #   "sapu"   = terbentuk lapis demi lapis dari bawah ke atas dengan garis emas di tepi pembentukan
        #   "auto"   = tumbuh bila bagian dibuat dari sapuan, selain itu sapu;  "masuk" = cara lama (datang dari arah `masuk`)
        self.bangun = bangun; self.lama_bangun = lama_bangun
        # fokus: daftar sepanjang jumlah frasa. Tiap isi = nama bagian / daftar nama / ("titik", (x,y,z), ukuran) / None.
        #        Kamera meluncur & zoom ke benda yang SEDANG DISEBUT di frasa itu (seperti referensi).
        # zoom: pengali jarak saat fokus (<1 lebih dekat).  sendiri: n frasa pertama hanya bagian baru yang tampil
        # (komponen dikenalkan sendirian dulu, lalu rakitan muncul).  muncul: {nama: indeks_frasa} bagian baru baru
        # muncul & dibentuk saat frasa itu diucapkan (label ikut muncul saat itu).
        self.fokus = fokus; self.zoom = zoom; self.sendiri = sendiri; self.muncul = muncul or {}

# ---------------------------------------------------------------- konteks animasi
class Ctx:
    def __init__(self, vid, li, p, t, T, dur):
        self.v, self.li, self.p, self.t, self.T, self.dur = vid, li, p, t, T, dur
        self.over = {}; self.tetap = {}; self.efek = []; self.sorot_ekstra = set(); self.label_ekstra = {}; self.warna_ekstra = {}; self.tembus_ekstra = {}
    def pose(self, nama, pos=None, rot=None, skala=None, tetap=False):
        """Ubah pose bagian di frame ini. tetap=True: pose akhir langkah dibawa ke langkah berikutnya."""
        d = self.over.setdefault(nama, {})
        if pos is not None: d["pos"] = tuple(pos)
        if rot is not None: d["rot"] = tuple(rot)
        if skala is not None: d["skala"] = skala
        if tetap: self.tetap.setdefault(nama, {}).update(d)
    def antar(self, a, b, p0=0.0, p1=1.0, fn=ease):
        """Nilai a->b antara progres p0..p1 langkah ini."""
        q = clamp01((self.p - p0) / max(1e-6, p1 - p0)); return lerp(a, b, fn(q))
    def sorot(self, *nama): self.sorot_ekstra.update(nama)
    def warna(self, nama, warna):
        """Ganti warna bagian di frame ini (mis. bohlam menyala, kumparan panas)."""
        self.warna_ekstra[nama] = np.array(PAL.get(warna, warna) if isinstance(warna, str) else warna, float) / 255
    def label(self, nama, teks, bar=EMAS, off=(0, 0, 0)): self.label_ekstra[nama] = (teks, bar, off)
    def tembus(self, *nama, kadar=0.8):
        """Mode x-ray: bagian jadi tembus pandang (kaca/hantu) dengan garis tepi terang, isinya terlihat."""
        for n in nama: self.tembus_ekstra[n] = kadar
    def alir(self, jalur, warna="air", n=40, laju=0.55, ukuran=3, seed=2):
        """Partikel yang mengalir di sepanjang jalur 3D (air di dalam pipa/casing, arus listrik di kabel)."""
        self.efek.append(("alir", np.asarray(jalur, float), warna, n, laju, ukuran, seed))
    def angin(self, asal, arah, n=30, laju=1.3, sebar=0.25, umur=0.9, panjang=0.18, warna=(200, 235, 250), seed=5):
        """Garis-garis angin/aliran udara yang melesat (seperti udara keluar dari kipas di referensi)."""
        self.efek.append(("angin", asal, arah, n, laju, sebar, umur, panjang, warna, seed))
    def tanda_putar(self, pusat, r, sumbu=(0, 1, 0), cepat=1.0):
        """Dua busur emas putus-putus mengitari benda yang berputar (penanda gerak seperti di referensi)."""
        self.busur(pusat, r, sumbu, 0, 140, putar=self.T * 110 * cepat, putus=False, tebal=2)
        self.busur(pusat, r * 1.12, sumbu, 0, 100, putar=self.T * 110 * cepat + 180, putus=True, tebal=2)
    def semprot(self, asal, arah, warna="air", n=40, laju=1.3, sebar=0.3, umur=1.2, ukuran=2, grav=-3.0, seed=1):
        self.efek.append(("semprot", asal, arah, warna, n, laju, sebar, umur, ukuran, grav, seed))
    def busur(self, pusat, r, sumbu=(0, 1, 0), a0=0, a1=360, warna=EMAS, putus=True, tebal=2, putar=0.0):
        self.efek.append(("busur", pusat, r, sumbu, a0, a1, warna, putus, tebal, putar))
    def kilau(self, pos, ukuran=7, fase=0.0):
        self.efek.append(("kilau", pos, ukuran, fase))
    def garis(self, p0, p1, warna=(255, 255, 255), tebal=1):
        self.efek.append(("garis", p0, p1, warna, tebal))
    def gelombang_panas(self, pos, n=3, lebar=0.5):
        self.efek.append(("panas", pos, n, lebar))

# ---------------------------------------------------------------- video
class Video:
    def __init__(self, judul, tema="studio", bahasa="id", warna_latar=None):
        self.judul, self.tema, self.bahasa = judul, tema, bahasa
        self.bagian = {}; self.langkah = []; self._id = 1; self.warna_latar = warna_latar
        self._bg_cache = None; self._proc = None
        self.potong = False     # nonaktifkan zigzag sudut antar-frasa agar kamera tidak lompat kanan-kiri
        self.waktu_manual = None   # (daftar mulai frasa, total dtk) untuk meniru waktu video lain
        self.kepala = 0.0          # dtk awal yang menampilkan benda jadi (loop seperti referensi)
        self.ekor_dtk = 0.7
        self.konfeti = False       # penutup tanpa konfeti & lingkaran emas (pilihan pengguna)
        self.transisi = 0.85       # jendela perataan kamera kontinu (dtk, mulus & responsif ala wanvid1)
        # ---- fyp5 (desain fyp4)
        self.ekor_dtk = 0.0        # tanpa ekor loop: video ditutup outro follow
        self.intro = True          # intro thumbnail 2,65 dtk
        self.outro = True          # outro follow (profil, kursor klik Follow, "WanDrone Palembang!")
        self.chip_thumb = None     # chip krem thumbnail: (label, nilai), bawaan ("Cara kerja <judul>", "simpel!")
        self.stempel_thumb = None  # stempel thumbnail opsional: ("95%", "fakta singkat") — angka harus ada di video
        self.judul_thumb = None    # teks judul thumbnail, mis. "Rakit *POMPA AIR*|dari nol!" (| = ganti baris)
        self.profil = dict(username="wan.drone.plg", nama="WanDrone Palembang", platform="Instagram", foto=None)
        self.t_outro = None

    def tambah(self, nama, mesh, warna, **kw):
        b = Bagian(nama, mesh, warna, **kw); b.id = self._id; self._id += 1; self.bagian[nama] = b; return b

    def cerita(self, *langkah):
        self.langkah = list(langkah)
        # wanvid1: kalimat VO terakhir selalu "Follow WanDrone Palembang!" (langkah outro otomatis,
        # benda jadi tetap bekerja seperti langkah penutup, tanpa caption — teks outro yang tampil)
        if self.outro and not (self.langkah and self.langkah[-1].outro):
            last = self.langkah[-1]
            self.langkah.append(Langkah("Follow WanDrone Palembang!" if self.bahasa != "en" else "Follow WanDrone Palembang!",
                                        gerak=last.gerak, dengung=last.dengung, outro=True))

    def cps_frasa(self, li, fi):
        """Kecepatan ketik caption frasa ini: selesai diketik dalam ±60% waktu frasa (min 24 huruf/dtk)."""
        fs = [m for m, l, _ in self.frasa if l == li]; L = self.langkah[li]
        e = fs[fi + 1] if fi + 1 < len(fs) else (self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi)
        n = len(L.frasa[fi]); return max(24.0, n / max(0.25, (e - fs[fi]) * 0.6))

    # ---------- waktu
    @staticmethod
    def suku_kata(s):
        s = s.lower(); s = re.sub(r"[^a-z]", " ", s)
        n = 0
        for w in s.split():
            n += max(1, len(re.findall(r"(ai|au|oi|ei|[aiueoy])", w)))
        return n

    def susun_waktu(self, vo=None, laju=None):
        """Hitung waktu mulai tiap frasa. Dengan VO: diselaraskan ke jeda suara; tanpa VO: dari jumlah suku kata."""
        fr = [(li, f) for li, L in enumerate(self.langkah) for f in L.frasa]
        if self.waktu_manual:
            mulai, total = self.waktu_manual
            assert len(mulai) == len(fr), f"waktu_manual butuh {len(fr)} angka"
            self.frasa = [(mulai[i], fr[i][0], fr[i][1]) for i in range(len(fr))]
            self.l_mulai = [min(m for m, l, _ in self.frasa if l == li) for li in range(len(self.langkah))]
            self.kepala = max(self.kepala, self.l_mulai[0]); self.l_mulai[0] = 0.0
            self.durasi_isi = total; self.ekor = 0.0; self.total = total; self.vo = vo
            return self
        bobot = []
        for li, f in fr:
            # tempo referensi: ±2,7 kata/dtk (Inggris), caption 0,8–1,4 dtk, jeda ±0,45 dtk sesudah kalimat
            if self.bahasa == "en": b = len(f.split()) / (laju or 3.7)
            else: b = self.suku_kata(f) / (laju or 5.5)
            if re.search(r"[.!?]$", f): b += 0.22
            elif f.endswith(","): b += 0.10
            bobot.append(max(0.6, b))
        if vo:
            seg = deteksi_ucapan(vo); dur_vo = durasi(vo)
            tot_bicara = sum(e - s for s, e in seg); cum = np.cumsum([0] + bobot) / sum(bobot)
            def t_dari(fr_):
                need = fr_ * tot_bicara; acc = 0
                for s, e in seg:
                    if acc + (e - s) >= need - 1e-6: return s + (need - acc)
                    acc += e - s
                return seg[-1][1]
            mulai = [t_dari(c) for c in cum[:-1]]
            # 1) awal tiap KALIMAT (diakhiri . ! ?) ditempel ke awal potongan ucapan bila cocok, atau boleh di tengah
            #    potongan (kalimat dibaca tanpa jeda). Perkiraan awal = proporsi suku kata/kata murni di waktu bicara.
            starts = [a_ for a_, b_ in seg]; gaps = [starts[0]] + [starts[i] - seg[i - 1][1] for i in range(1, len(seg))]
            k_idx = [0] + [i + 1 for i in range(len(fr) - 1) if re.search(r"[.!?]$", fr[i][1])]
            murni = [(len(f.split()) if self.bahasa == "en" else self.suku_kata(f)) for _, f in fr]
            cm = np.cumsum([0] + murni) / sum(murni)
            est = [t_dari(cm[i]) for i in k_idx]; n = len(est)
            cands = []
            for k in range(n):
                cs = [(st_, abs(est[k] - st_) - 1.2 * min(g_, 0.8)) for st_, g_ in zip(starts, gaps) if abs(est[k] - st_) < 3.0]
                cs.append((est[k], 1.8))                      # di tengah potongan (tanpa jeda), dihindari bila ada jeda dekat
                if k == 0: cs = [(0.0, 0.0)]
                cands.append(cs)
            INF = 1e9; C = [[INF] * len(cands[k]) for k in range(n)]; P = [[-1] * len(cands[k]) for k in range(n)]
            C[0][0] = 0
            for k in range(1, n):
                for j, (tj, cj) in enumerate(cands[k]):
                    for i, (ti, _) in enumerate(cands[k - 1]):
                        if C[k - 1][i] < INF and tj > ti + 0.35 and C[k - 1][i] + cj < C[k][j]:
                            C[k][j] = C[k - 1][i] + cj; P[k][j] = i
            pilih_t = None
            if min(C[n - 1]) < INF / 2:
                j = min(range(len(cands[n - 1])), key=lambda j: C[n - 1][j]); pilih_t = [0.0] * n
                for k in range(n - 1, -1, -1): pilih_t[k] = cands[k][j][0]; j = P[k][j]
            if pilih_t:
                lt = list(pilih_t) + [seg[-1][1]]
                for k in range(n):        # 2) frasa di dalam kalimat: proporsional bobot di rentang ucapan kalimat itu
                    i0 = k_idx[k]; i1 = k_idx[k + 1] if k + 1 < n else len(fr)
                    a_, b_ = lt[k], lt[k + 1]
                    sub = [(max(x, a_), min(y, b_)) for x, y in seg if y > a_ and x < b_]
                    tot = sum(y - x for x, y in sub) or (b_ - a_); w = np.cumsum([0] + bobot[i0:i1]) / sum(bobot[i0:i1])
                    for q, i in enumerate(range(i0, i1)):
                        need = w[q] * tot; acc = 0; tt = a_
                        for x, y in sub:
                            if acc + (y - x) >= need - 1e-6: tt = x + (need - acc); break
                            acc += y - x
                        pv = fr[i - 1][1] if i > 0 else ""
                        win = 0.6 if pv.endswith(",") else 0.35
                        near = [x for x, y in sub if abs(x - tt) < win]
                        mulai[i] = min(near, key=lambda x: abs(x - tt)) if (near and q > 0) else (a_ if q == 0 else tt)
            else:
                for i in range(1, len(mulai)):
                    near = min(starts, key=lambda s_: abs(s_ - mulai[i]))
                    if abs(near - mulai[i]) < 0.35: mulai[i] = near
            mulai[0] = 0.0; akhir_bicara = seg[-1][1]; total = max(dur_vo, akhir_bicara) + 0.3
        else:
            mulai = list(np.cumsum([0] + bobot[:-1])); total = mulai[-1] + bobot[-1] + 0.4
        self.frasa = [(mulai[i], fr[i][0], fr[i][1]) for i in range(len(fr))]
        self.l_mulai = []
        for li in range(len(self.langkah)):
            self.l_mulai.append(min(m for m, l, _ in self.frasa if l == li))
        self.l_mulai[0] = 0.0
        self.durasi_isi = total; self.ekor = self.ekor_dtk
        self.total = total + self.ekor
        self.vo = vo
        # fyp5: outro mulai sehingga klik Follow (T_OUT+1,70) jatuh tepat di kata "Follow"
        if self.outro and self.langkah[-1].outro:
            s_out = self.l_mulai[-1]; s_sel = self.l_mulai[-2] if len(self.l_mulai) > 1 else 0
            self.t_outro = max(s_sel + 0.6, s_out - 1.70)
            akhir = self.t_outro + OUTRO_DUR
            if vo: akhir = max(akhir, max(e for _, e in deteksi_ucapan(vo)) + 0.25)
            self.durasi_isi = self.total = max(akhir, self.l_mulai[-1] + 0.5)
        return self

    def _langkah_di(self, t):
        if t < self.kepala: return len(self.langkah) - 1, 0.97, False
        if t >= self.durasi_isi: return 0, 0.04 * (t - self.durasi_isi) / self.ekor, True
        li = max(i for i, s in enumerate(self.l_mulai) if s <= t + 1e-6)
        s = self.l_mulai[li]; e = self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi
        return li, (t - s) / max(1e-6, e - s), False

    def _caption_di(self, t):   # (mesin asal; fyp5 memakai Perender._caption)
        if t >= self.durasi_isi or t < self.kepala: return None
        cur = None
        for m, l, f in self.frasa:
            if m <= t + 1e-6: cur = (m, f)
        return cur

    # ---------- keadaan per frame
    def keadaan(self, t):
        li, p, ekor = self._langkah_di(t)
        L = self.langkah[li]
        s = self.l_mulai[li]; e = self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi
        dur = e - s; tl = p * dur
        fs = [m for m, l, _ in self.frasa if l == li] or [s]
        fi = max([0] + [k for k, m in enumerate(fs) if m <= t + 1e-6])
        if ekor or t < self.kepala: fi = 0
        # pose bawaan + pose tetap dari langkah sebelumnya + bagian yang sudah masuk
        pose = {n: {"pos": b.pos0, "rot": b.rot0, "skala": b.skala0} for n, b in self.bagian.items()}
        masuk = set(); sembunyi = set()
        for j in range(li):
            Lj = self.langkah[j]; masuk.update(Lj.baru); sembunyi.update(Lj.sembunyi)
            sembunyi.difference_update(Lj.baru)
            if Lj.gerak:
                sj = self.l_mulai[j]; ej = self.l_mulai[j + 1]
                cj = Ctx(self, j, 1.0, ej - sj, ej, ej - sj); Lj.gerak(cj)
                for n, d in cj.tetap.items(): pose[n].update(d)
        masuk.update(L.baru); sembunyi.update(L.sembunyi); sembunyi.difference_update(L.baru)
        c = Ctx(self, li, p, tl, t, dur)
        if L.gerak: L.gerak(c)
        for n, d in c.over.items(): pose[n].update(d)
        # animasi masuk bagian baru
        anim_baru = {}; bangun = {}
        for n in (L.baru if (li > 0 or self.kepala > 0) else []):   # langkah pertama tanpa kepala: langsung tampil
            cara = L.bangun.get(n, "auto") if isinstance(L.bangun, dict) else L.bangun
            t0n = (fs[L.muncul[n]] - s) if (n in L.muncul and L.muncul[n] < len(fs)) else 0.0
            if cara and cara != "masuk":
                lama = min(L.lama_bangun, max(0.3, (dur - t0n) * 0.8))
                q = clamp01((tl - t0n) / lama)
                if q < 1: bangun[n] = (cara, q)
                continue
            q = clamp01(tl / 0.85)
            if q < 1:
                off = {"atas": (0, 1.6, 0), "kiri": (-2.2, 0, 0), "kanan": (2.2, 0, 0), "depan": (0, 0, 2.0), "skala": (0, 0, 0)}[L.masuk]
                anim_baru[n] = (1 - ease(q), off, 0.78 + 0.22 * ease(q))
        vis = [n for n in self.bagian if n in masuk and n not in sembunyi]
        if L.tampil is not None: vis = [n for n in L.tampil]
        if t >= self.kepala and not ekor:
            vis = [n for n in vis if not (n in L.muncul and L.muncul[n] < len(fs) and fi < L.muncul[n])]
            if fi < L.sendiri: vis = [n for n in vis if n in L.baru or (L.tampil and n in L.tampil)]
        sorot = set(L.sorot) | c.sorot_ekstra
        if tl < 0.9: sorot |= set(L.baru)
        labels = dict(L.label); labels.update(c.label_ekstra)
        label_mulai = {}
        for nm in labels:          # label muncul saat namanya disebut (frasa fokus / muncul), bukan di awal langkah
            k = L.muncul.get(nm)
            if k is None and L.fokus:
                for i, f in enumerate(L.fokus):
                    if f == nm or (isinstance(f, (list, tuple)) and nm in f and f[0] != "titik"): k = i; break
            label_mulai[nm] = fs[k] if (k is not None and k < len(fs)) else s
        labels = {nm: v_ for nm, v_ in labels.items() if t >= label_mulai[nm] - 1e-6}
        f_s = fs[fi] if fs else s; f_e = fs[fi + 1] if fi + 1 < len(fs) else e
        fp = clamp01((t - f_s) / max(1e-6, f_e - f_s))
        if ekor: fi, fp = 0, 0.0
        if t < self.kepala: c.efek = []; labels = {}; anim_baru = {}; sorot = set(); bangun = {}; label_mulai = {}
        return dict(label_mulai=label_mulai, bangun=bangun, kepala=t < self.kepala, fi=fi, fp=fp, T=t, li=li, p=p, tl=tl, ekor=ekor, L=L, ctx=c, pose=pose, vis=vis, anim_baru=anim_baru,
                    sorot=sorot, labels=labels if not ekor else {}, dur=dur)

    def dunia(self, nama, pose, anim_baru, _memo=None):
        _memo = {} if _memo is None else _memo
        if nama in _memo: return _memo[nama]
        b = self.bagian[nama]; d = pose[nama]
        sk = d["skala"]; pos = np.array(d["pos"], float)
        if nama in anim_baru:
            k, off, s = anim_baru[nama]; pos = pos + np.array(off) * k
            sk = (np.array(sk if np.ndim(sk) else (sk,) * 3) * s)
        M = mat4(pos, d["rot"], sk)
        if b.induk: M = self.dunia(b.induk, pose, anim_baru, _memo) @ M
        _memo[nama] = M; return M

# ---------------------------------------------------------------- audio util
def durasi(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

def deteksi_ucapan(f, db=-35, jeda=0.22):
    out = subprocess.run(["ffmpeg", "-i", f, "-af", f"silencedetect=n={db}dB:d={jeda}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    D = durasi(f); seg = []; cur = 0.0
    for i, s in enumerate(ss):
        if s > cur + 0.05: seg.append((cur, s))
        cur = se[i] if i < len(se) else D
    if cur < D - 0.05: seg.append((cur, D))
    return seg or [(0, D)]

# ---------------------------------------------------------------- render
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16
BAYER_L = np.tile(BAYER, (LH // 4, LW // 4))

def _font(nama, size):
    for p in (os.path.join(ASSET, nama), f"/usr/share/fonts/truetype/dejavu/{nama}"):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

class Perender:
    def __init__(self, vid):
        self.v = vid
        exe = os.path.join(os.getcwd(), "raster_bin.exe" if os.name == "nt" else "raster_bin")
        src = os.path.join(HERE, "raster.c")
        if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
            subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-o", exe, src, "-lm"])
        self.proc = subprocess.Popen([exe, str(LW), str(LH), "4", "0"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.f_tag = _font("Poppins-Bold.ttf", 22)
        self._tema_cache = {}
        self.bg = self._ambil_tema(vid.tema)["bg"]
        self.bintang = buat_bintang()
        self.awan = buat_awan()
        self._prop_latar = buat_prop_latar(vid.tema)
        self._cahaya_px = buat_cahaya_parallax(vid.tema)
        self.grain, self.vig = tekstur_kertas()
        self._chip = {}
        self.cache = {n: None for n in vid.bagian}

    def _ambil_tema(self, nama):
        """Cache latar statis, properti & cahaya parallax untuk tiap tema (hemat CPU)."""
        if nama not in self._tema_cache:
            self._tema_cache[nama] = {
                "bg": latar(nama, self.v.warna_latar if nama == self.v.tema else None),
                "prop": buat_prop_latar(nama),
                "cahaya": buat_cahaya_parallax(nama),
            }
        return self._tema_cache[nama]

    def _tema_aktif(self, li):
        """Cari tema aktif di langkah `li` (mewarisi tema langkah sebelumnya bila None)."""
        for j in range(li, -1, -1):
            tm = self.v.langkah[j].tema
            if tm:
                return tm
        return self.v.tema

    def _kam_param(self, t):
        """Parameter kamera mentah (target, yaw, pitch, jarak, fov) pada waktu t, tanpa transisi."""
        st = self.v.keadaan(t); li = st["li"]; kam = None
        for j in range(li, -1, -1):
            if self.v.langkah[j].kam is not None: kam = self.v.langkah[j].kam; break
        kam = kam or Kam()
        tg, yaw, pitch, dist, fov = kam.at(st["p"] if self.v.langkah[li].kam is not None else 1.0)
        L = self.v.langkah[li]; fk = None
        if L.fokus and not st["kepala"] and st["fi"] < len(L.fokus): fk = L.fokus[st["fi"]]
        if fk is not None:
            kot = self._kotak_fokus(fk, st)
            if kot is not None:
                c_, ukr = kot
                tg = c_; dist = max(1.8, ukr * 5.8 * L.zoom)
                # Hapus lompatan zigzag kanan-kiri antar frasa; cukup dorong halus
                dist *= 1 - 0.03 * ease(st["fp"])
                yaw += 1.2 * math.sin(t * 0.42)
                return np.array(tg, float), float(yaw), float(pitch), float(dist), float(fov)
        if self.v.potong and not st["kepala"]:
            k = st["fi"] % 3
            yaw += (0, 3, -3)[k]; pitch += (0, 1, -1)[k]; dist *= (1.0, 0.97, 1.02)[k]
            dist *= 1 - 0.02 * ease(st["fp"])
        yaw += 1.2 * math.sin(t * 0.42)
        return np.array(tg, float), float(yaw), float(pitch), float(dist), float(fov)

    def _kotak_fokus(self, fk, st):
        """Pusat & ukuran benda yang difokus (gabungan kotak batas di dunia)."""
        if isinstance(fk, tuple) and len(fk) == 3 and fk[0] == "titik":
            return np.array(fk[1], float), float(fk[2])
        names = [fk] if isinstance(fk, str) else list(fk)
        lo = np.full(3, 1e9); hi = np.full(3, -1e9); memo = {}; ada = False
        for n in names:
            if n not in self.v.bagian: continue
            b = self.v.bagian[n]
            if getattr(b, "_bb", None) is None:
                m0 = b.mesh(0.0) if callable(b.mesh) else b.mesh
                P = m0.P.reshape(-1, 3); b._bb = (P.min(0), P.max(0))
            a_, z_ = b._bb
            cor = np.array([[x, y, z] for x in (a_[0], z_[0]) for y in (a_[1], z_[1]) for z in (a_[2], z_[2])])
            M = self.v.dunia(n, st["pose"], {}, memo)
            W_ = cor @ M[:3, :3].T + M[:3, 3]; lo = np.minimum(lo, W_.min(0)); hi = np.maximum(hi, W_.max(0)); ada = True
        if not ada: return None
        ext = hi - lo
        return (lo + hi) / 2, float(max(ext[0], ext[1] * 1.6, ext[2]) * 0.90 + 0.15)

    def _titik_ganti(self, t):
        """Waktu ganti frasa/langkah terakhir sebelum t (awal transisi)."""
        cand = [m for m, _, _ in self.v.frasa if m <= t + 1e-6 and m > 1e-6] + [s_ for s_ in self.v.l_mulai if 1e-6 < s_ <= t + 1e-6]
        if self.v.kepala > 0 and t >= self.v.kepala: cand.append(self.v.kepala)
        if t >= self.v.durasi_isi: cand.append(self.v.durasi_isi)
        return max(cand) if cand else None

    def kamera(self, st):
        """Kamera kontinu & bebas lompat (pure-function smoothing window + shortest-arc yaw)."""
        t = st["T"]
        win = max(0.35, min(1.8, float(self.v.transisi)))
        t_cur = min(t, max(0.0, self.v.durasi_isi - 1e-3)) if self.v.durasi_isi > 0 else t
        N = 13
        _, yaw_ref, _, _, _ = self._kam_param(t_cur)
        tg_acc = np.zeros(3, float); yaw_acc = 0.0; pitch_acc = 0.0; ldist_acc = 0.0; fov_acc = 0.0; w_tot = 0.0
        for i in range(1, N):
            u = i / N                            # 0 < u < 1 -> bobot melandai di kedua ujung (C1 silky smooth!)
            ts = max(0.0, t_cur - win * (1.0 - u))
            w = math.sin(math.pi * u) ** 2
            tg_i, yaw_i, pitch_i, dist_i, fov_i = self._kam_param(ts)
            # Shortest-arc angle unwrapping agar tidak pernah mutar balik / lompat kanan-kiri
            dyaw = ((yaw_i - yaw_ref + 180.0) % 360.0) - 180.0
            tg_acc += tg_i * w
            yaw_acc += (yaw_ref + dyaw) * w
            pitch_acc += pitch_i * w
            ldist_acc += math.log(max(0.2, dist_i)) * w
            fov_acc += fov_i * w
            w_tot += w
        tg = tg_acc / w_tot
        yaw = yaw_acc / w_tot
        pitch = pitch_acc / w_tot
        dist = math.exp(ldist_acc / w_tot)
        fov = fov_acc / w_tot
        y, pr = math.radians(yaw), math.radians(pitch)
        eye = tg + dist * np.array([math.sin(y) * math.cos(pr), math.sin(pr), math.cos(y) * math.cos(pr)])
        f = tg - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
        V = np.eye(4); V[0, :3], V[1, :3], V[2, :3] = r, u, -f; V[:3, 3] = -V[:3, :3] @ eye
        a = LW / LH; tt = math.tan(math.radians(fov) / 2); n, fa = 0.1, 100
        Pm = np.array([[1 / (a * tt), 0, 0, 0], [0, 1 / tt, 0, 0], [0, 0, -(fa + n) / (fa - n), -2 * fa * n / (fa - n)], [0, 0, -1, 0]])
        Tn = np.eye(4); Tn[1, 3] = -GESER_Y          # fyp5: objek turun sedikit, atas untuk caption
        self._cam_pose = (float(yaw), float(pitch), float(tg[0]), float(tg[1]), float(tg[2]))
        return Tn @ Pm @ V, eye

    def proyeksi(self, VP, pts):
        pts = np.atleast_2d(np.asarray(pts, float)); h = np.c_[pts, np.ones(len(pts))] @ VP.T
        w = h[:, 3:4]; ok = w[:, 0] > 0.05; w = np.where(w > 0.05, w, 0.05)
        sx = (h[:, 0:1] / w * 0.5 + 0.5) * LW; sy = (0.5 - h[:, 1:2] / w * 0.5) * LH
        return np.c_[sx, sy], w[:, 0], ok

    def frame(self, t):
        v = self.v; st = v.keadaan(t); VP, eye = self.kamera(st)
        memo = {}; tris = []; tris_b = []; tris_a = []; ids_sorot = set(); pusat = []; self._drawn_names = []; bening = {}; hantu = set(); airp = {}
        for n in st["vis"]:
            b = v.bagian[n]; M = v.dunia(n, st["pose"], st["anim_baru"], memo)
            m = (b.mesh(t) if callable(b.mesh) else b.mesh).tf(M)
            tepi = None
            if n in st["bangun"]:
                m0 = b.mesh(t) if callable(b.mesh) else b.mesh
                m, tepi = saring_bangun(m0, m, *st["bangun"][n])
                if len(m.P) == 0: continue
            k = len(m.P); arr = np.empty((k, 29), np.float32); arr[:, 23:29] = m.UV.reshape(k, 6)
            arr[:, 0:18] = np.concatenate([m.P, m.N], axis=2).reshape(k, 18)
            tb = st['ctx'].tembus_ekstra.get(n, 0.0)
            col = st['ctx'].warna_ekstra.get(n, b.warna)
            if tb > 0: col = np.asarray(col) * 0.35 + np.array([0.62, 0.80, 0.92]) * 0.65   # warna hantu kebiruan
            arr[:, 18:21] = col; arr[:, 21] = b.id; arr[:, 22] = b.kilap
            if tepi is not None and tepi.any():          # tepi yang sedang dibentuk menyala emas
                arr[tepi, 18:21] = (1.0, 0.86, 0.42); arr[tepi, 22] = 0.9
            kb = max(b.bening, tb)
            if b.air is not None:
                arr[:, 22] = -1.0; tris_a.append(arr); airp[b.id] = b.air
                if n in st["sorot"]: ids_sorot.add(b.id)
                continue
            if kb > 0: tris_b.append(arr); bening[b.id] = kb; hantu = hantu | ({b.id} if tb > 0 else set())
            else: tris.append(arr)
            pusat.append(m.P.reshape(-1, 3)); self._drawn_names.append(n)
            if n in st["sorot"]: ids_sorot.add(b.id)
        L = np.array([-0.5, 0.9, 0.6], np.float32)
        def ras(lst):
            T = np.concatenate(lst) if lst else np.zeros((0, 29), np.float32)
            self.proc.stdin.write(struct.pack("i", len(T)) + VP.astype(np.float32).tobytes() + L.tobytes() + eye.astype(np.float32).tobytes() + T.tobytes())
            self.proc.stdin.flush()
            rgb = np.frombuffer(self.proc.stdout.read(LW * LH * 3), np.uint8).reshape(LH, LW, 3)
            ids = np.frombuffer(self.proc.stdout.read(LW * LH * 2), np.uint16).reshape(LH, LW)
            zb = np.frombuffer(self.proc.stdout.read(LW * LH * 4), np.float32).reshape(LH, LW)
            nb = np.frombuffer(self.proc.stdout.read(LW * LH * 3), np.int8).reshape(LH, LW, 3).astype(np.float32) / 127
            return rgb, ids, zb, nb
        rgb, ids, zb, nb = ras(tris); zb_padat = zb
        bn = ras(tris_b) if tris_b else None
        an = ras(tris_a) if tris_a else None
        lay = np.zeros((LH, LW, 4), np.uint8)
        # lantai ruang: panggung orbit modern (default studio) atau grid halus
        tm_cur = self._tema_aktif(st["li"])
        if tm_cur == "grid": self._grid(lay, VP, st)
        elif tm_cur in ("studio", "orbit", "siang", "alam", "bengkel", "kota", "teknologi", "sungai"): self._panggung_orbit(lay, VP, st, tema=tm_cur)
        # Bayangan proyeksi siluet objek asli di ATAS permukaan meja/tanah (searah cahaya kanan-atas-depan: L = (0.55, 1.0, 0.42))
        # TIDAK ada bayangan sama sekali di atas sungai/laut terbuka, ruang teknologi, atau saat objek terbang tinggi!
        floor_names = {"alas_meja", "mat_kerja", "tanah_rata", "landing_pad", "ring_pad", "h_pad_l", "h_pad_r", "h_pad_c"}
        floor_ids = {self.v.bagian[n].id for n in floor_names if n in self.v.bagian}
        shadow_pts = []
        y_utama = None
        for idx_p, (nm, P_obj) in enumerate(zip(self._drawn_names, pusat)):
            if nm in floor_names:
                continue
            shadow_pts.append(P_obj)
        if pusat:
            Pa = np.concatenate(pusat); lo, hi = Pa.min(0), Pa.max(0)
            self._pusat_obj = (lo + hi) / 2; self._ukuran_obj = float(np.linalg.norm(hi - lo))
            for cand in ("drone", "badan", "modul"):
                if cand in self.v.bagian:
                    ov_p = st.get("ctx").over.get(cand, {}).get("pos") if st.get("ctx") is not None else None
                    bp = ov_p if ov_p is not None else self.v.bagian[cand].pos0
                    y_utama = float(bp[1])
                    break
            if y_utama is None:
                y_utama = float(lo[1])
        shadow_mask = None
        shadow_alpha = 0.0
        if shadow_pts and tm_cur not in ("sungai", "teknologi") and y_utama < 1.15:
            Ps = np.concatenate(shadow_pts)
            s_lo, s_hi = Ps.min(0), Ps.max(0)
            fy = 0.045 if any(n in self._drawn_names for n in ("mat_kerja", "tanah_rata", "landing_pad")) else 0.004
            scx, scy, scz = (s_lo + s_hi) / 2.0
            dy_c = max(0.0, float(scy) - fy)
            # Bayangan tunggal halus, utuh & cepat dirender (tidak putus-putus)
            sx = float(scx) - dy_c * 0.36
            sz = float(scz) - dy_c * 0.28
            k_h = max(0.0, min(1.0, (y_utama - 0.68) / 0.47))
            # Semakin dekat lantai: lebih tajam (blur kecil), rapat & pekat; semakin tinggi: makin kabur, lebar & pudar!
            srx = max(0.42, float(s_hi[0] - s_lo[0]) * (0.44 + 0.14 * k_h))
            srz = max(0.42, float(s_hi[2] - s_lo[2]) * (0.44 + 0.14 * k_h))
            th = np.linspace(0, 2 * np.pi, 40)
            ring = np.c_[sx + srx * np.cos(th), np.full(40, fy), sz + srz * np.sin(th)]
            sp, _, ok = self.proyeksi(VP, ring)
            if ok.all():
                m = np.zeros((LH, LW), np.uint8)
                cv2.fillPoly(m, [sp.astype(np.int32)], 255)
                blur_sig = 4.0 + 14.0 * k_h
                shadow_mask = cv2.GaussianBlur(m, (0, 0), blur_sig).astype(np.float32) / 255.0
                shadow_alpha = 0.52 * (1.0 - k_h)
        obj = ids > 0
        rgbf = rgb.astype(np.float32)
        if shadow_mask is not None and shadow_alpha > 0.01:
            is_floor = np.isin(ids, list(floor_ids)) if floor_ids else np.zeros_like(obj)
            # Pada meja/tanah: gelapkan warna permukaan langsung; pada latar kosong: tambah alpha bayangan
            on_fl = is_floor & (shadow_mask > 0.02)
            if on_fl.any():
                k_sh = (shadow_mask[on_fl] * shadow_alpha)[:, None]
                rgbf[on_fl] = rgbf[on_fl] * (1.0 - k_sh) + np.array(DEEP, np.float32) * k_sh
            on_bg = (~obj) & (shadow_mask > 0.02)
            if on_bg.any():
                lay[on_bg, :3] = DEEP
                lay[on_bg, 3] = np.maximum(lay[on_bg, 3], (shadow_mask[on_bg] * shadow_alpha * 255.0).astype(np.uint8))
        # oklusi ambien layar (sela & sudut lebih gelap -> bentuk lebih berisi)
        zf = np.where(obj, zb, 0).astype(np.float32); zb_b = cv2.GaussianBlur(zf, (0, 0), 3 * SC)
        wgt = cv2.GaussianBlur(obj.astype(np.float32), (0, 0), 3 * SC) + 1e-6
        ao = np.clip((zb - zb_b / wgt) * 1.6, 0, 0.45)
        rgbf[obj] *= (1 - 0.6 * ao[obj])[:, None]                           # oklusi ambien halus
        # garis lipatan: normal berubah tajam di dalam satu bagian -> garis tipis gelap senada
        npd = np.pad(nb, ((0, 1), (0, 1), (0, 0)), mode="edge")
        dx = (npd[:-1, 1:] * nb).sum(2); dy = (npd[1:, :-1] * nb).sum(2)
        idr = np.pad(ids, ((0, 1), (0, 1)), mode="edge")
        crease = obj & (((dx < 0.80) & (idr[:-1, 1:] == ids)) | ((dy < 0.80) & (idr[1:, :-1] == ids)))
        rgbf[crease] = rgbf[crease] * 0.38 + np.array(GARIS, np.float32) * 0.35
        rgb = np.clip(rgbf, 0, 255).astype(np.uint8)
        lay[obj, :3] = rgb[obj]; lay[obj, 3] = 255
        # garis tepi: batas objek & batas antar bagian
        idp = np.pad(ids, 1, mode="edge"); e = np.zeros_like(obj)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nb = idp[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            zbp = np.pad(zb, 1, mode="edge")[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            e |= obj & ((nb == 0) | ((nb != ids) & (zbp >= zb)))
        e_core = e
        e_soft = cv2.GaussianBlur(cv2.dilate(e.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), 0.65)
        ea = np.where(e_core, 1.0, np.clip(e_soft * 1.15, 0.0, 1.0))
        em = ea > 0.04
        e = ea > 0.35                                                          # kontur navy ±2 px halus (AA)
        lay[em, :3] = (lay[em, :3].astype(np.float32) * (1 - ea[em, None]) + np.array(GARIS, np.float32) * ea[em, None]).astype(np.uint8)
        lay[em, 3] = np.maximum(lay[em, 3], (ea[em] * 255).astype(np.uint8))
        # air sungguhan: badan bening + garis alir bergerak + tepi terang (lihat _air)
        if an is not None: self._air(lay, an, zb, airp, t)
        # bagian bening (air/kaca): ditumpuk tembus pandang di atas yang ada di belakangnya
        if bn is not None:
            rgb2, ids2, zb2, nb2 = bn; m2 = (ids2 > 0) & (zb2 < zb)
            if m2.any():
                al = np.zeros((LH, LW), np.float32)
                for bid, kb in bening.items(): al[ids2 == bid] = 1 - kb
                al = al[..., None]
                base = lay[:, :, :3].astype(np.float32); hi = rgb2.astype(np.float32) * 1.12 + 40
                mix = base * (1 - al) + hi * al
                lay[m2, :3] = np.clip(mix[m2], 0, 255).astype(np.uint8); lay[m2, 3] = np.maximum(lay[m2, 3], 200)
                ip = np.pad(ids2, 1, mode="edge"); e2 = np.zeros_like(m2)
                for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): e2 |= m2 & (ip[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW] != ids2)
                lay[e2, :3] = (210, 245, 250)
                if hantu:   # garis lipatan bagian x-ray digambar terang (seperti gambar teknik)
                    hm = m2 & np.isin(ids2, list(hantu))
                    npd = np.pad(nb2, ((0, 1), (0, 1), (0, 0)), mode="edge")
                    dx = (npd[:-1, 1:] * nb2).sum(2); dy = (npd[1:, :-1] * nb2).sum(2)
                    cr = hm & ((dx < 0.75) | (dy < 0.75))
                    lay[cr, :3] = (185, 225, 240); lay[hm & e2, :3] = (235, 250, 255)
                ids = np.where(m2 & ~np.isin(ids2, list(hantu)), ids2, ids); zb = np.where(m2 & ~np.isin(ids2, list(hantu)), zb2, zb)
        # sorot emas
        if ids_sorot:
            sm = np.isin(ids, list(ids_sorot)).astype(np.uint8)
            if sm.any():
                dil = cv2.dilate(sm, np.ones((5, 5), np.uint8)); ring_ = (dil > 0) & ~(sm > 0)
                ring_ |= (sm > 0) & e
                lay[ring_] = (*EMAS, 255)
                self._glow_sorot = ring_
        # efek
        fx = np.zeros((LH, LW, 4), np.uint8)
        for ef in st["ctx"].efek: self._efek(fx, ef, VP, zb_padat if hantu else zb, st)
        if st["L"].selamat and not st["kepala"] and self.v.konfeti: self._konfeti(fx, st["tl"], VP, st)
        fa = fx[:, :, 3:4].astype(np.float32) / 255
        if fa.any() and not getattr(v, "tanpa_caption", False):
            fa = fa * RAMP_CAP                                            # efek redup di area caption (tetap terbaca)
        if fa.any():
            lay[:, :, :3] = (lay[:, :, :3] * (1 - fa) + fx[:, :, :3] * fa).astype(np.uint8)
            lay[:, :, 3] = np.maximum(lay[:, :, 3], fx[:, :, 3])
        # tumpuk ke latar malam dengan parallax 2D multi-lapis mengikuti gerak kamera
        yaw, pitch, tgx, tgy, tgz = getattr(self, "_cam_pose", (0.0, 0.0, 0.0, 0.0, 0.0))
        px = -yaw * 0.65 - (tgx + tgz) * 14.0
        py = pitch * 0.45 + tgy * 10.0
        M_bg = np.float32([[1, 0, px * 0.25], [0, 1, py * 0.25]])
        tm_cur = self._tema_aktif(st["li"])
        tm_prev = self._tema_aktif(st["li"] - 1) if st["li"] > 0 else tm_cur
        bg = self._render_bg_tema(tm_cur, M_bg, t, px, py, st)
        if tm_prev != tm_cur and st["tl"] < 0.75:
            k_fade = ease(clamp01(st["tl"] / 0.75))
            bg_p = self._render_bg_tema(tm_prev, M_bg, t, px, py, None)
            bg = cv2.addWeighted(bg_p, 1.0 - k_fade, bg, k_fade, 0)
        a = lay[:, :, 3:4].astype(np.float32) / 255
        img = (bg.astype(np.float32) * (1 - a) + lay[:, :, :3].astype(np.float32) * a)
        # glow (efek cahaya fyp4): efek & sorot berpendar, dihitung di 1/4 ukuran
        gl = np.zeros((LH, LW, 3), np.float32)
        if fa.any(): gl += fx[:, :, :3].astype(np.float32) * fa
        rs = getattr(self, "_glow_sorot", None)
        if rs is not None: gl[rs] += np.array(EMAS, np.float32)
        self._glow_sorot = None
        if gl.any():
            sm_ = cv2.resize(gl, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            sm_ = cv2.GaussianBlur(sm_, (0, 0), 3.5)
            img += cv2.resize(sm_, (W, H), interpolation=cv2.INTER_LINEAR) * 0.65
        img = np.clip(img, 0, 255).astype(np.uint8)
        # Temporal motion blur OFF secara default agar outline setajam & semulus wanvid1 (opsional via v.motion_blur > 0)
        mblur = float(getattr(v, "motion_blur", 0.0))
        if mblur > 0.01 and not getattr(v, "tanpa_caption", False):
            prev_s = getattr(self, "_prev_scene", None)
            prev_t = getattr(self, "_prev_scene_t", -99.0)
            if prev_s is not None and 0.0 < (t - prev_t) < 0.08:
                img = cv2.addWeighted(img, 1.0 - mblur, prev_s, mblur, 0)
            self._prev_scene = img.copy()
            self._prev_scene_t = t
        im = Image.fromarray(img); d = ImageDraw.Draw(im)
        # label
        for nama, val in st["labels"].items():
            if nama not in v.bagian or nama not in memo: continue
            teks, bar, off = (val, EMAS, (0, 0, 0)) if isinstance(val, str) else (tuple(val) + ((0, 0, 0),))[:3]
            M = memo[nama]; anc = M[:3, 3] + np.array(off)
            sp, _, ok = self.proyeksi(VP, anc)
            if ok[0]: self._label(im, sp[0], teks, bar, t - st["label_mulai"].get(nama, t - st["tl"]), key=nama)
        if not getattr(v, "tanpa_caption", False): self._caption(im, st, t)
        out = np.asarray(im)
        out = cv2.subtract(cv2.add(out, self.grain[0]), self.grain[1])          # grain kertas halus
        return cv2.multiply(out, self.vig, scale=1 / 255)                      # vignette ringan

    # ---------- shader air
    def _air(self, lay, an, zb, airp, t):
        """Air bergaya pixel-art seperti referensi: tubuh biru bening (tengah lebih tembus, tepi lebih terang),
        garis-garis kilau putih dan garis gelap tipis yang mengalir searah arus, tepi putih, kilat acak."""
        rgb_a, ids_a, zb_a, nb_a = an
        m = (ids_a > 0) & (zb_a < zb + 1e-4)
        if not m.any(): return
        U = rgb_a[:, :, 0].astype(np.float32) / 255; V = rgb_a[:, :, 1].astype(np.float32) / 255
        F = rgb_a[:, :, 2].astype(np.float32) / 255                     # 1 = menghadap kamera, 0 = tepi
        rim = (1 - F) ** 1.6
        deep = np.array([46, 138, 182], np.float32); mid = np.array([96, 196, 226], np.float32)
        lite = np.array([175, 236, 250], np.float32); white = np.array([236, 252, 255], np.float32)
        out = lay[:, :, :3].astype(np.float32)
        col = np.zeros((LH, LW, 3), np.float32); al = np.zeros((LH, LW), np.float32)
        dith = BAYER_L
        for bid, prm in airp.items():
            mm = m & (ids_a == bid)
            if not mm.any(): continue
            jenis = prm.get("jenis", "alir"); laju = prm.get("laju", 1.5); pekat = prm.get("pekat", 0.6)
            u, vv, rm = U[mm], V[mm], rim[mm]; dd = dith[mm]
            if jenis == "kolam":      # riak melingkar menjauh dari tengah
                ph = (u * 3 - t * laju * 0.5) % 1.0
                base = deep + (mid - deep) * np.clip(u[:, None] * 0.9, 0, 1)
                c = base.copy(); a = np.full(len(u), 0.55 + 0.25 * pekat)
                ring = np.abs(ph - 0.5) < 0.07; c[ring] = lite; a[ring] = 0.9
                ring2 = np.abs(ph - 0.5) < 0.025; c[ring2] = white
                edge = u > 0.92; c[edge] = lite; a[edge] = 0.95
            else:
                # garis memanjang searah arus yang meliuk + potongan kilau yang bergerak mengikuti arus
                tw = 2 * np.pi
                wob1 = 0.06 * np.sin(tw * (2 * u) - t * laju * 5) + 0.04 * np.sin(tw * (3 * u) + vv * 7)
                Lg = (vv * 6 + wob1) % 1.0
                Lg2 = (vv * 9 - wob1 * 1.5 + 0.3) % 1.0
                D1 = (u - t * laju) % 1.0; D2 = (2 * u - t * laju * 1.3 + 0.37) % 1.0; D3 = (3 * u - t * laju * 1.7 + 0.5 * vv) % 1.0
                base = mid + (deep - mid) * (1 - rm[:, None]) * 0.9
                base = base + (lite - base) * (rm[:, None] ** 1.3) * 0.9
                c = base.copy(); a = 0.55 + 0.35 * pekat + 0.25 * rm
                if jenis == "radial":
                    Lg = (vv * 10 + u * 1.5) % 1.0; D1 = (u * 2 - t * laju) % 1.0
                dark = (np.abs(Lg - 0.5) < 0.035) | ((np.abs(Lg2 - 0.5) < 0.025) & (D2 < 0.6))
                streak = ((Lg < 0.09) & (D1 < 0.55)) | ((Lg2 < 0.06) & (D2 < 0.35))
                hl = (D3 < 0.06) & (((vv * 7) % 1.0) < 0.45) & (dd < 0.75)
                c[dark] = deep * 0.72; a[dark] = 0.95
                c[streak] = lite; a[streak] = 0.95
                c[hl] = white; a[hl] = 1.0
                edge = rm > 0.62; c[edge] = c[edge] * 0.4 + lite * 0.6; a[edge] = np.maximum(a[edge], 0.9)
            col[mm] = c; al[mm] = np.clip(a, 0, 1)
        # kilat kecil acak berkedip
        rng = np.random.default_rng(int(t * 12))
        spark = m & (rng.random((LH, LW)) < 0.0015); col[spark] = white; al[spark] = 1.0
        # dither alfa agar tetap gaya pixel
        aq = np.where(al + (dith - 0.5) * 0.25 > 0.5, np.maximum(al, 0.55), al * 0.7)
        out[m] = out[m] * (1 - aq[m, None]) + col[m] * aq[m, None]
        lay[m, :3] = np.clip(out[m], 0, 255).astype(np.uint8); lay[m, 3] = np.maximum(lay[m, 3], (aq[m] * 255).astype(np.uint8))
        # garis tepi siluet air: terang di dalam, gelap tipis di luar
        ip = np.pad(ids_a * m, 1, mode="constant"); e = np.zeros_like(m); o = np.zeros_like(m)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nbr = ip[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            e |= m & (nbr == 0); o |= (~m) & (nbr > 0)
        lay[e, :3] = (215, 247, 255)
        o &= lay[:, :, 3] > 0
        lay[o, :3] = (lay[o, :3].astype(np.float32) * 0.55 + np.array([20, 60, 90]) * 0.45).astype(np.uint8)

    # ---------- efek gambar
    def _panggung_orbit(self, lay, VP, st, tema=None):
        """Panggung 3D luas & membumi: cincin konsentris lebar + garis radial tipis sesuai tema."""
        pal_tema = {
            "alam": (152, 214, 168),
            "bengkel": (214, 178, 126),
            "kota": (146, 172, 224),
            "teknologi": (98, 212, 228),
            "sungai": (236, 198, 138),
            "siang": (220, 238, 255),
        }
        col = EMAS if st["L"].lantai_emas else pal_tema.get(tema or self.v.tema, (105, 138, 195))
        tm_eff = tema or self.v.tema
        # Di atas sungai/laut terbuka, jangan gambar cincin lantai agar terasa terbang bebas di langit!
        if tm_eff == "sungai":
            return
        # Cincin konsentris lebar (r sampai 9.5 agar ruang terasa luas)
        for r, al_base, lw in ((1.6, 0.30, 2), (3.0, 0.22, 2), (4.8, 0.16, 2), (7.0, 0.11, 1), (9.5, 0.07, 1)):
            pts = np.array([[r * math.cos(a), 0.0, r * math.sin(a)] for a in np.linspace(0, 2 * np.pi, 73)])
            sp, _, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if not (ok[k] and ok[k + 1]): continue
                p0 = tuple(sp[k].astype(int)); p1 = tuple(sp[k + 1].astype(int))
                cv2.line(lay, p0, p1, (*col, int(255 * al_base)), lw, cv2.LINE_AA)
        # 8 garis radial tipis memanjang agar perspektif ruang luas terbaca jelas
        for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
            pts = np.array([[r * math.cos(a), 0.0, r * math.sin(a)] for r in np.linspace(1.6, 9.5, 16)])
            sp, _, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if not (ok[k] and ok[k + 1]): continue
                al = 0.11 * (1.0 - k / len(pts))
                cv2.line(lay, tuple(sp[k].astype(int)), tuple(sp[k + 1].astype(int)), (*col, int(255 * al)), 1, cv2.LINE_AA)

    def _grid(self, lay, VP, st):
        col = EMAS if st["L"].lantai_emas else (90, 120, 170)
        R = 10
        for i in range(-R, R + 1):
            for a, b in (((i, 0, -R), (i, 0, R)), ((-R, 0, i), (R, 0, i))):
                pts = np.array([lerp(a, b, s) for s in np.linspace(0, 1, 24)])
                sp, w, ok = self.proyeksi(VP, pts)
                for k in range(len(pts) - 1):
                    if not (ok[k] and ok[k + 1]): continue
                    dist = np.linalg.norm(pts[k][[0, 2]]); al = max(0, 1 - dist / R) * (0.85 if st["L"].lantai_emas else 0.55)
                    if al <= 0.02: continue
                    p0 = tuple(sp[k].astype(int)); p1 = tuple(sp[k + 1].astype(int))
                    cv2.line(lay, p0, p1, (*col, int(255 * al)), 2, cv2.LINE_AA)

    def _efek(self, lay, ef, VP, zb, st):
        kind = ef[0]
        if kind == "semprot":
            _, asal, arah, warna, n, laju, sebar, umur, uk, grav, seed = ef
            col = PAL.get(warna, warna) if isinstance(warna, str) else warna
            T = st["tl"]; rng = np.random.default_rng(seed); dirs = rng.normal(size=(n, 3)) * sebar + np.array(arah)
            sp_ = rng.uniform(0.6, 1.2, n); ph = rng.uniform(0, umur, n); pts = []; age_ = []
            for i in range(n):
                age = (T + ph[i]) % umur
                if T + ph[i] < umur and T < ph[i] * 0: continue
                p = np.array(asal) + dirs[i] * laju * sp_[i] * age + np.array([0, 0.5 * grav * age * age, 0])
                pts.append(p); age_.append(age / umur)
            if not pts: return
            sp, w, ok = self.proyeksi(VP, np.array(pts))
            for i, (x, y) in enumerate(sp):
                if not ok[i]: continue
                xi, yi = int(x), int(y)
                if not (0 <= xi < LW and 0 <= yi < LH): continue
                if zb[yi, xi] < w[i] - 0.05: continue
                s = max(1.2, uk * SC * 0.42 * (1.2 - 0.5 * age_[i]))
                vr = 0.75 + 0.5 * ((i * 37) % 11) / 10          # variasi terang tiap titik
                c = tuple(min(255, int((cc * (1 - 0.25 * age_[i]) + 255 * 0.25 * (1 - age_[i])) * vr)) for cc in col)
                cv2.circle(lay, (int(x * 4), int(y * 4)), int(s * 4), (*c, 255), -1, cv2.LINE_AA, 2)
        elif kind == "angin":
            _, asal, arah, n, laju, sebar, umur, pj, warna, seed = ef
            rng = np.random.default_rng(seed); dirs = np.array(arah, float) + rng.normal(size=(n, 3)) * sebar
            dirs /= np.linalg.norm(dirs, axis=1, keepdims=True) + 1e-9; ph = rng.uniform(0, umur, n); off = rng.normal(size=(n, 3)) * 0.05
            T = st["T"]; p0 = []; p1 = []
            for i in range(n):
                age = (T + ph[i]) % umur; d_ = laju * age
                p0.append(np.array(asal) + off[i] + dirs[i] * d_); p1.append(np.array(asal) + off[i] + dirs[i] * max(0, d_ - pj))
            s0, w0, o0 = self.proyeksi(VP, np.array(p0)); s1, _, o1 = self.proyeksi(VP, np.array(p1))
            for i in range(n):
                if not (o0[i] and o1[i]): continue
                cv2.line(lay, tuple((s1[i] * 4).astype(int)), tuple((s0[i] * 4).astype(int)), (*warna, 255), 2, cv2.LINE_AA, 2)
        elif kind == "alir":
            _, jalur, warna, n, laju, uk, seed = ef
            col = PAL.get(warna, warna) if isinstance(warna, str) else warna
            seg = np.linalg.norm(np.diff(jalur, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]; Ltot = cum[-1]
            rng = np.random.default_rng(seed); ph = rng.uniform(0, 1, n); jit = rng.normal(size=(n, 3)) * 0.035
            u = (ph + st["T"] * laju / max(Ltot, 1e-6)) % 1.0
            d = u * Ltot; idx = np.clip(np.searchsorted(cum, d) - 1, 0, len(seg) - 1)
            f = ((d - cum[idx]) / np.maximum(seg[idx], 1e-9))[:, None]
            pts = jalur[idx] + (jalur[idx + 1] - jalur[idx]) * f + jit
            sp, w, ok = self.proyeksi(VP, pts)
            for i, (x, y) in enumerate(sp):
                xi, yi = int(x), int(y)
                if not ok[i] or not (0 <= xi < LW and 0 <= yi < LH) or zb[yi, xi] < w[i] - 0.05: continue
                c2 = tuple(min(255, int(cc + 60 * (i % 3 == 0))) for cc in col)
                cv2.circle(lay, (int(x * 4), int(y * 4)), int(uk * SC * 0.38 * 4), (*c2, 255), -1, cv2.LINE_AA, 2)
        elif kind == "busur":
            _, pusat, r, sumbu, a0, a1, warna, putus, tebal, putar = ef
            ax = np.array(sumbu, float); ax /= np.linalg.norm(ax)
            u = np.cross(ax, [0, 0, 1] if abs(ax[2]) < 0.9 else [1, 0, 0]); u /= np.linalg.norm(u); wv = np.cross(ax, u)
            ang = np.radians(np.linspace(a0, a1, 96) + putar)
            pts = np.array(pusat) + r * (np.cos(ang)[:, None] * u + np.sin(ang)[:, None] * wv)
            sp, w, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if putus and (k // 4) % 2: continue
                if not (ok[k] and ok[k + 1]): continue
                x, y = int(sp[k][0]), int(sp[k][1])
                if 0 <= x < LW and 0 <= y < LH and zb[y, x] < w[k] - 0.05: continue
                cv2.line(lay, tuple((sp[k] * 4).astype(int)), tuple((sp[k + 1] * 4).astype(int)), (*warna, 255), max(2, int(tebal * 1.5)), cv2.LINE_AA, 2)
        elif kind == "kilau":
            _, pos, uk, fase = ef
            sp, w, ok = self.proyeksi(VP, pos)
            if not ok[0]: return
            k = 0.55 + 0.45 * math.sin(st["tl"] * 5 + fase); s = max(3.0, uk * SC * 1.6 * k); x, y = sp[0]
            pts = []
            for j in range(8):                                   # bintang kilau 4 sudut (star_glare fyp4)
                ang = j * math.pi / 4 + st["tl"] * 0.8; rr = s if j % 2 == 0 else s * 0.22
                pts.append((int((x + rr * math.cos(ang)) * 4), int((y + rr * math.sin(ang)) * 4)))
            cv2.fillPoly(lay, [np.array(pts, np.int32)], (255, 246, 220, 255), cv2.LINE_AA, 2)
            cv2.circle(lay, (int(x * 4), int(y * 4)), int(s * 0.18 * 4), (255, 255, 245, 255), -1, cv2.LINE_AA, 2)
        elif kind == "garis":
            _, p0, p1, warna, tebal = ef
            sp, _, ok = self.proyeksi(VP, np.array([p0, p1]))
            if ok.all(): cv2.line(lay, tuple((sp[0] * 4).astype(int)), tuple((sp[1] * 4).astype(int)), (*warna, 255), max(2, int(tebal * SC)), cv2.LINE_AA, 2)
        elif kind == "panas":
            _, pos, n, lebar = ef
            sp, _, ok = self.proyeksi(VP, pos)
            if not ok[0]: return
            x0, y0 = sp[0]
            for i in range(n):
                xs = x0 + (i - (n - 1) / 2) * 12 * SC; pts = []
                for k in range(14):
                    yy = y0 - k * 2.2 * SC; xx = xs + 3 * SC * math.sin(k * 0.8 + st["tl"] * 8 + i)
                    pts.append((int(xx * 4), int(yy * 4)))
                cv2.polylines(lay, [np.array(pts)], False, (*RED, 255), 4, cv2.LINE_AA, 2)

    def _konfeti(self, lay, tl, VP, st):
        rng = np.random.default_rng(7); n = 70
        cols = [(242, 177, 52), (60, 125, 217), (224, 54, 93), (255, 255, 255), (127, 182, 255)]
        for i in range(n):
            x0 = rng.uniform(0, LW); v_ = rng.uniform(40, 90); ph = rng.uniform(0, 1.2); s = int(rng.integers(2, 6))
            age = tl - ph
            if age < 0: continue
            y = -10 + v_ * age; x = x0 + 8 * math.sin(age * 3 + i)
            if y > LH: continue
            c = cols[i % len(cols)]; cv2.rectangle(lay, (int(x), int(y)), (int(x) + s, int(y) + s), (*c, 255), -1)
        # dua busur emas berputar mengelilingi objek
        tg = getattr(self, "_pusat_obj", np.array([0, 0.6, 0.0])); R = max(1.0, getattr(self, "_ukuran_obj", 3.0) * 0.55)
        for r, sp_ in ((R, 40), (R * 1.2, -30)):
            self._efek(lay, ("busur", tuple(tg), r, (0, 1, 0), 0, 300, EMAS, True, 2, tl * sp_), VP,
                       np.full((LH, LW), 1e9, np.float32), st)

    # ---------- label chip gaya fyp4 (pil krem, teks navy Poppins, titik kuning/merah, garis siku krem)
    def _chip_sprite(self, teks, bar):
        key = (teks, tuple(bar))
        if key in self._chip: return self._chip[key]
        S = 3; f = _font("Poppins-Bold.ttf", 22 * S)
        tw = f.getlength(teks); bw, bh = int(tw + 50 * S), 40 * S
        sp = Image.new("RGBA", (bw + 8 * S, bh + 10 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(sp)
        d.rounded_rectangle([3 * S, 6 * S, bw + 3 * S, bh + 6 * S], radius=14 * S, fill=(0, 0, 0, 90))           # bayangan
        sp = sp.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(3 * S)); d = ImageDraw.Draw(sp)
        d.rounded_rectangle([0, 0, bw, bh], radius=14 * S, fill=(*CREAM, 255), outline=(*DEEP, 255), width=2 * S)
        col = RED if tuple(bar)[:3] != tuple(EMAS) and tuple(bar)[0] > 150 and tuple(bar)[1] < 120 else (tuple(bar) if tuple(bar) != tuple(EMAS) else YEL)
        d.ellipse([12 * S, bh / 2 - 7 * S, 26 * S, bh / 2 + 7 * S], fill=(*col, 255), outline=(*DEEP, 255), width=2 * S)
        d.text((34 * S, bh / 2), teks, font=f, fill=(*NAVY_BTN, 255), anchor="lm")
        out = sp.resize((sp.size[0] // S, sp.size[1] // S), Image.LANCZOS)
        self._chip[key] = (out, bw // S, bh // S); return self._chip[key]

    def _label(self, im, anc, teks, bar, tl, key=None):
        q = clamp01((tl - 0.06) / 0.22)
        if q <= 0: return
        sp, bw, bh = self._chip_sprite(teks, bar)
        ax, ay = float(anc[0]), float(anc[1])
        # Kunci sisi label per-tag + deadzone agar TIDAK melompat kiri-kanan saat kamera berputar
        if not hasattr(self, "_label_side"): self._label_side = {}
        if not hasattr(self, "_label_pos"): self._label_pos = {}
        lk = key or teks
        if tl < 0.09 or lk not in self._label_side:
            self._label_side[lk] = (ax > W * 0.5)
        else:
            prev_kiri = self._label_side[lk]
            if prev_kiri and ax < W * 0.5 - 120:
                self._label_side[lk] = False
            elif (not prev_kiri) and ax > W * 0.5 + 120:
                self._label_side[lk] = True
        kiri = self._label_side[lk]
        tx_t = ax - 150 - bw if kiri else ax + 150
        tx_t = min(max(tx_t, 30), W - 30 - bw)
        ty_t = max(LABEL_Y[0], min(LABEL_Y[1], ay - 90))
        if tl < 0.09 or lk not in self._label_pos:
            tx, ty = tx_t, ty_t
        else:
            px, py = self._label_pos[lk]
            tx = px + (tx_t - px) * 0.22
            ty = py + (ty_t - py) * 0.22
        self._label_pos[lk] = (tx, ty)
        ex = tx + bw if tx + bw < ax else tx; ey = ty + bh / 2
        L1 = abs(ax - ex); L2 = abs(ay - ey); tot = (L1 + L2) * ease_out(q)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        mx = ex + (ax - ex) * min(1, tot / max(1, L1))
        d.line([(ex, ey), (mx, ey)], fill=(*CREAM, 235), width=3)
        if tot > L1:
            my = ey + (ay - ey) * min(1, (tot - L1) / max(1, L2)); d.line([(ax, ey), (ax, my)], fill=(*CREAM, 235), width=3)
        if q >= 0.95: d.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=(*MINT, 255), outline=(*DEEP, 255), width=3)
        k = 0.6 + 0.4 * ease_back(clamp01(tl / 0.30), 2.2)           # pop ease-out-back
        s2 = sp.resize((max(1, int(sp.size[0] * k)), max(1, int(sp.size[1] * k))), Image.BILINEAR)
        lay.alpha_composite(s2, (int(tx + bw / 2 - s2.size[0] / 2 + 3 * k), int(ty + bh / 2 - s2.size[1] / 2 + 3 * k)))
        g = clamp01((tl - 0.15) / 0.7)                                # glare sweep sekali
        if 0 < g < 1:
            gx = tx - 40 + (bw + 80) * g; gl = Image.new("L", im.size, 0)
            ImageDraw.Draw(gl).polygon([(gx, ty), (gx + 26, ty), (gx + 10, ty + bh), (gx - 16, ty + bh)], fill=110)
            m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([tx, ty, tx + bw, ty + bh], radius=14, fill=255)
            from PIL import ImageChops
            gl = ImageChops.multiply(gl, m); wl = Image.new("RGBA", im.size, (255, 255, 255, 0)); wl.putalpha(gl); lay.alpha_composite(wl)
        im.paste(lay, (0, 0), lay)

    # ---------- caption fyp4: kiri-atas, Poppins Bold, satu kata kunci kotak kuning, diketik
    def _tata_caption(self, L):
        if getattr(L, "_tata", None): return L._tata
        polos, ks, ke = teks_kunci(" ".join(L.frasa_asli))
        for size, maks in ((46, 3), (42, 3), (40, 4), (36, 4)):
            f = _font("Poppins-Bold.ttf", size); lines = bungkus(polos, f, 624)
            if len(lines) <= maks: break
        L._tata = (polos, ks, ke, f, lines); return L._tata

    def _caption(self, im, st, t):
        v = self.v
        if st["kepala"] or st["ekor"] or getattr(st["L"], "outro", False): return
        L = st["L"]; li = st["li"]
        if not L.frasa: return
        polos, ks, ke, f, lines = self._tata_caption(L)
        fs = [m for m, l, _ in v.frasa if l == li]
        fi = st["fi"]
        # jumlah huruf tampil: frasa sebelumnya penuh, frasa sekarang diketik
        pj = [len(teks_kunci(x)[0]) for x in L.frasa_asli]
        selesai = sum(pj[:fi]) + fi                       # + spasi antarfrasa
        cps = v.cps_frasa(li, fi)
        n = int(selesai + min(pj[fi], (t - fs[fi]) * cps + 1))
        if v.t_outro is not None and t > v.t_outro: return
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        pitch = line_pitch(f); y = CAP_Y; idx = 0
        # bayangan lembut di belakang teks agar terbaca di atas objek
        for ln in lines:
            m_ = max(0, min(len(ln), n - idx))
            a_, b_ = ks - idx, ke - idx
            if a_ >= len(ln) or b_ <= 0: a_, b_ = -1, -1
            else: a_, b_ = max(0, a_), min(len(ln), b_)
            draw_highlight_line(lay, CAP_X, y, ln, a_, b_, f, n=m_)
            idx += len(ln) + 1; y += pitch
        sh = lay.getchannel("A").filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(6))
        shl = Image.new("RGBA", im.size, (*DEEP, 0)); shl.putalpha(sh.point(lambda q_: int(q_ * 0.55)))
        im.paste(shl, (0, 0), shl); im.paste(lay, (0, 0), lay)

    # ---------- bintang latar (gerak idle + parallax 2D multi-kedalaman)
    def _gambar_cahaya_parallax(self, bg, t, px=0.0, py=0.0):
        """Sinar diagonal halus (pudar ke bawah) + orb bokeh multi-kedalaman mengikuti gerak kamera."""
        cfg = self._cahaya_px
        col_ray = cfg["ray_col"]
        col_orb = cfg["orb_col"]
        ov = np.zeros_like(bg)
        # Berkas sinar cahaya miring yang lebar, lembut & pudar halus ke bawah
        for (x0, w_ray, tilt, depth, ph, alpha) in cfg["rays"]:
            cx = (x0 + px * depth + math.sin(t * 0.22 + ph) * 26) % (W + 380) - 190
            dx_bot = int(tilt)
            pts = np.array([
                [cx - w_ray // 2, -20],
                [cx + w_ray // 2, -20],
                [cx + w_ray // 2 + dx_bot, H + 20],
                [cx - w_ray // 2 + dx_bot, H + 20],
            ], np.int32)
            c = tuple(int(cc * alpha) for cc in col_ray)
            cv2.fillPoly(ov, [pts], c, cv2.LINE_AA)
        # Orb bokeh lembut multi-lapis parallax
        for (x, y, rad, depth, ph, sp, al) in cfg["orbs"]:
            ox = int((x + px * depth + math.sin(t * sp + ph) * 18) % (W + 120) - 60)
            oy = int((y + py * depth * 0.55 + math.cos(t * sp * 0.8 + ph) * 14) % (H + 100) - 50)
            c = tuple(int(cc * al) for cc in col_orb)
            cv2.circle(ov, (ox, oy), int(rad), c, -1, cv2.LINE_AA)
        # Blur lembut di 1/4 resolusi + gradasi pudar dari atas ke bawah
        sm = cv2.resize(ov, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), 9.5)
        glow = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
        fade_y = np.clip(1.0 - (np.arange(H, dtype=np.float32) / H) * 0.78, 0.15, 1.0)[:, None, None]
        bg[:] = np.clip(bg.astype(np.float32) + glow * fade_y * cfg["gain"], 0, 255).astype(np.uint8)

    def _gambar_bintang(self, bg, t, px=0.0, py=0.0):
        for (x, y, r, ph, sp, depth) in self.bintang:
            bx = (x + px * depth) % W
            by = (y + py * depth * 0.7) % (H * 0.78)
            k = 0.45 + 0.55 * math.sin(2 * math.pi * sp * t + ph) ** 2      # < 3 Hz, bukan strobo
            c = tuple(int(cc * k + 40 * (1 - k)) for cc in (247, 236, 210))
            cv2.circle(bg, (int(bx * 4), int(by * 4)), int(r * 4), c, -1, cv2.LINE_AA, 2)

    def _gambar_awan(self, bg, t, px=0.0, py=0.0):
        """Awan siang multi-lapis dengan subpixel AA (shift=4) agar hanyut mulus tanpa ngeframe."""
        SH = 16.0
        for (x, y, sk, drift, depth, lobes) in self.awan:
            cx = (x + drift * t + px * depth) % (W + 240) - 120
            cy = y + py * depth * 0.45
            for (dx, dy, rx, ry) in lobes:
                ox, oy = int(round((cx + dx * sk) * SH)), int(round((cy + dy * sk + max(2, 4 * sk)) * SH))
                arx, ary = max(4 * 16, int(round(rx * sk * SH))), max(3 * 16, int(round(ry * sk * SH)))
                cv2.ellipse(bg, (ox, oy), (arx, ary), 0, 0, 360, (214, 229, 246), -1, cv2.LINE_AA, 4)
            for (dx, dy, rx, ry) in lobes:
                ox, oy = int(round((cx + dx * sk) * SH)), int(round((cy + dy * sk) * SH))
                arx, ary = max(4 * 16, int(round(rx * sk * SH))), max(3 * 16, int(round(ry * sk * SH)))
                cv2.ellipse(bg, (ox, oy), (arx, ary), 0, 0, 360, (248, 251, 255), -1, cv2.LINE_AA, 4)

    def _render_bg_tema(self, tema, M_bg, t, px, py, st=None):
        tc = self._ambil_tema(tema)
        bg = cv2.warpAffine(tc["bg"], M_bg, (W, H), borderMode=cv2.BORDER_REFLECT)
        self._gambar_latar_interaktif(bg, t, px, py, st, tema=tema, prop=tc["prop"], cahaya=tc["cahaya"])
        return bg

    def _gambar_latar_interaktif(self, bg, t, px=0.0, py=0.0, st=None, tema=None, prop=None, cahaya=None):
        """Latar interaktif sesuai tema objek + reaksi halus terhadap tahap cerita (tanpa kedip)."""
        tema = tema or self.v.tema
        prop_lama = self._prop_latar
        cahaya_lama = self._cahaya_px
        if prop is not None: self._prop_latar = prop
        if cahaya is not None: self._cahaya_px = cahaya
        if tema == "siang":
            self._gambar_awan(bg, t, px, py)
        elif tema == "alam":
            self._gambar_awan(bg, t, px, py)
            # bukit hijau berlapis parallax
            for amp, ybase, col, depth, freq in (
                (26, H * 0.72, (74, 118, 92), 0.35, 0.008),
                (34, H * 0.80, (52, 92, 70), 0.60, 0.011),
                (22, H * 0.88, (36, 68, 52), 0.90, 0.014),
            ):
                xs = np.arange(0, W + 24, 24)
                ys = ybase + amp * np.sin((xs - px * depth) * freq + depth * 2.0)
                pts = np.vstack([np.column_stack([xs, ys]), [[W + 24, H], [0, H]]]).astype(np.int32)
                cv2.fillPoly(bg, [pts], col, cv2.LINE_AA)
            # serbuk/daun hangat melayang (subpixel AA shift=4 agar tidak patah) + burung jauh
            for (x, y, r, sp, ph, dpt) in self._prop_latar.get("partikel", []):
                bx = (x + px * dpt + math.sin(t * 0.55 + ph) * 20 + t * sp * 0.6) % W
                by = (y + py * dpt * 0.5 - t * sp * 0.35) % (H * 0.82)
                cv2.circle(bg, (int(round(bx * 16)), int(round(by * 16))), max(16, int(round(r * 16))), (255, 244, 196), -1, cv2.LINE_AA, 4)
            for (x, y, sp, ph) in self._prop_latar.get("burung", []):
                bx = (x + t * sp + px * 0.5) % (W + 80) - 40
                by = y + math.sin(t * 1.4 + ph) * 8 + py * 0.3
                fl = math.sin(t * 4.5 + ph) * 4.5
                pts = np.array([[bx - 10, by - fl], [bx, by], [bx + 10, by - fl]], np.int32)
                cv2.polylines(bg, [pts], False, (245, 248, 240), 2, cv2.LINE_AA)
        elif tema == "bengkel":
            self._gambar_bintang(bg, t, px, py)
            # sorot lampu meja kerja lembut
            ov = bg.copy()
            beam_x = int(W * 0.5 + px * 0.25)
            pts = np.array([[beam_x - 140, 0], [beam_x + 140, 0], [beam_x + 300, H], [beam_x - 300, H]], np.int32)
            cv2.fillPoly(ov, [pts], (92, 80, 62), cv2.LINE_AA)
            cv2.addWeighted(ov, 0.22, bg, 0.78, 0, bg)
            # garis blueprint halus + debu melayang
            off_y = int(py * 0.35) % 80
            for gy in range(off_y, H, 80):
                cv2.line(bg, (0, gy), (W, gy), (62, 68, 86), 1, cv2.LINE_AA)
            for (x, y, r, sp, ph, dpt) in self._prop_latar.get("partikel", []):
                bx = (x + px * dpt + math.sin(t * 0.4 + ph) * 14) % W
                by = (y + py * dpt * 0.4 - t * sp * 0.3) % H
                cv2.circle(bg, (int(bx), int(by)), int(r), (235, 212, 162), -1, cv2.LINE_AA)
        elif tema == "kota":
            self._gambar_bintang(bg, t, px, py)
            self._gambar_awan(bg, t, px, py)
            # siluet gedung kota multi-lapis parallax + jendela hangat
            for layer_i, (col, depth, bldgs) in enumerate(self._prop_latar.get("gedung", [])):
                ox = px * depth
                for (bx, bw, bh, wins) in bldgs:
                    x0 = int((bx + ox) % (W + 180) - 90)
                    y0 = int(H - bh + py * depth * 0.3)
                    cv2.rectangle(bg, (x0, y0), (x0 + bw, H), col, -1)
                    if layer_i == 1:
                        for (wx, wy) in wins:
                            cv2.rectangle(bg, (x0 + wx, y0 + wy), (x0 + wx + 6, y0 + wy + 8), (242, 206, 128), -1)
        elif tema == "teknologi":
            self._gambar_bintang(bg, t, px, py)
            # grid halus + cincin radar berdenyut pelan + node telemetri
            cx, cy = int(W * 0.5 + px * 0.3), int(H * 0.54 + py * 0.3)
            for i in range(4):
                rad = int(((t * 36 + i * 95) % 380) + 40)
                fade = max(0.0, 1.0 - rad / 420.0)
                c = (int(42 + 45 * fade), int(128 + 80 * fade), int(152 + 65 * fade))
                cv2.circle(bg, (cx, cy), rad, c, 2, cv2.LINE_AA)
            nodes = []
            for (x, y, sp, ph, dpt) in self._prop_latar.get("node", []):
                bx = int((x + px * dpt + math.sin(t * sp + ph) * 16) % W)
                by = int((y + py * dpt * 0.6 + math.cos(t * sp * 0.8 + ph) * 12) % H)
                nodes.append((bx, by))
                cv2.circle(bg, (bx, by), 3, (118, 224, 232), -1, cv2.LINE_AA)
            for i in range(len(nodes) - 1):
                if abs(nodes[i][0] - nodes[i + 1][0]) < 190 and abs(nodes[i][1] - nodes[i + 1][1]) < 190:
                    cv2.line(bg, nodes[i], nodes[i + 1], (52, 118, 138), 1, cv2.LINE_AA)
        elif tema == "sungai":
            self._gambar_awan(bg, t, px, py)
            # horizon air + riak berkilau pelan + burung jauh
            hy = int(H * 0.68 + py * 0.25)
            cv2.rectangle(bg, (0, hy), (W, H), (36, 74, 108), -1)
            for i in range(12):
                ry = hy + 18 + i * 28
                rw = int(120 + 60 * math.sin(t * 0.9 + i * 0.8))
                rx = int(W * 0.5 + math.sin(t * 0.6 + i * 1.1) * 40 + px * (0.2 + i * 0.05))
                cv2.line(bg, (rx - rw // 2, ry), (rx + rw // 2, ry), (242, 198, 128), 2, cv2.LINE_AA)
            for (x, y, sp, ph) in self._prop_latar.get("burung", []):
                bx = (x + t * sp + px * 0.5) % (W + 80) - 40
                by = y + math.sin(t * 1.3 + ph) * 7 + py * 0.25
                fl = math.sin(t * 4.2 + ph) * 4.0
                pts = np.array([[bx - 10, by - fl], [bx, by], [bx + 10, by - fl]], np.int32)
                cv2.polylines(bg, [pts], False, (255, 240, 212), 2, cv2.LINE_AA)
        else:
            self._gambar_bintang(bg, t, px, py)

        # efek cahaya parallax lembut multi-lapis (sinar diagonal + bokeh mengikuti gerak kamera)
        self._gambar_cahaya_parallax(bg, t, px, py)

        # reaksi halus berdasarkan tahap cerita ("Tapi" -> hangat, "Selamat!" -> pendar emas)
        if st is not None:
            li = st.get("li", 0)
            L = self.v.langkah[li] if li < len(self.v.langkah) else None
            if L is not None:
                txt = " ".join(L.frasa).lower()
                tint = None
                if L.selamat:
                    tint = (np.array([255, 218, 118], np.float32), 0.14)
                elif re.match(r"^(tapi|but|namun|sayangnya)\b", txt):
                    tint = (np.array([196, 86, 58], np.float32), 0.12)
                if tint is not None:
                    col, w = tint
                    fade_in = min(1.0, max(0.0, st.get("tl", 1.0) / 0.8))
                    bg[:] = np.clip(bg.astype(np.float32) * (1 - w * fade_in) + col * (w * fade_in), 0, 255).astype(np.uint8)
        self._prop_latar = prop_lama
        self._cahaya_px = cahaya_lama

CAP_X, CAP_Y = 48, 150               # caption kiri-atas fyp4
LABEL_Y = (430, 940)
RAMP_CAP = np.clip((np.arange(H, dtype=np.float32) - 330) / 160, 0.25, 1.0)[:, None, None]                 # area label chip (di bawah caption, di atas zona UI)

def teks_kunci(s):
    """'kamu sudah membuat *stator*' -> ('kamu sudah membuat stator', ks, ke) — satu kata kunci kuning."""
    m = re.search(r"\*([^*]+)\*", s)
    if not m: return s.replace("*", ""), -1, -1
    polos = s[:m.start()] + m.group(1) + s[m.end():]
    ks = m.start(); ke = ks + len(m.group(1)); return polos.replace("*", ""), ks, ke

def bungkus(teks, f, maxw=624):
    """Bungkus kata ke beberapa baris (indeks huruf tetap: baris dipisah satu spasi)."""
    lines = []; cur = ""
    for w_ in teks.split(" "):
        c_ = (cur + " " + w_) if cur else w_
        if f.getlength(c_) <= maxw or not cur: cur = c_
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def line_pitch(font, extra=10):
    a, d = font.getmetrics(); return a + d + extra

def draw_highlight_line(L, x, y, line, ks, ke, font, color=CREAM, kcol=DEEP, box=YEL, n=None, padx=7, pady=5):
    """Satu baris caption fyp4: kotak kuning menutup sampai bawah ekor huruf (g y p j q)."""
    d = ImageDraw.Draw(L); n = len(line) if n is None else n
    asc, desc = font.getmetrics()
    cap_top = y + font.getbbox("H", anchor="la")[1]
    top, bot = cap_top - pady - 2, y + asc + desc + pady
    if ks >= 0 and n > ks:
        vis = min(ke, n); xa = x + font.getlength(line[:ks]); xb = x + font.getlength(line[:vis])
        d.rounded_rectangle([xa - padx, top, xb + padx, bot], radius=10, fill=(*box, 255))
    for i in range(min(n, len(line))):
        inkey = ks >= 0 and ks <= i < ke
        d.text((x + font.getlength(line[:i]), y), line[i], font=font, fill=(*(kcol if inkey else color), 255), anchor="la")

def buat_awan(n=8, seed=17):
    rng = np.random.default_rng(seed); out = []
    for i in range(n):
        x = rng.uniform(0, W + 180)
        y = rng.uniform(75, H * 0.56)
        sk = rng.uniform(0.75, 1.35)
        drift = rng.uniform(3.5, 9.0)
        depth = 0.25 + 0.60 * ((sk - 0.75) / 0.60)
        lobes = [
            (-26, 5, 24, 15),
            (0, -4, 32, 20),
            (28, 6, 22, 14),
            (10, 10, 28, 13),
        ]
        out.append((x, y, sk, drift, depth, lobes))
    return out

def buat_prop_latar(tema, seed=23):
    rng = np.random.default_rng(seed)
    out = {}
    if tema in ("alam", "bengkel"):
        out["partikel"] = [
            (rng.uniform(0, W), rng.uniform(40, H * 0.82), rng.uniform(1.8, 3.6), rng.uniform(8, 22),
             rng.uniform(0, 6.28), rng.uniform(0.3, 0.9))
            for _ in range(26)
        ]
    if tema in ("alam", "sungai"):
        out["burung"] = [
            (rng.uniform(0, W), rng.uniform(120, H * 0.45), rng.uniform(18, 34), rng.uniform(0, 6.28))
            for _ in range(6)
        ]
    if tema == "kota":
        layers = []
        for depth, col, n_b, hmin, hmax in (
            (0.28, (34, 44, 72), 9, 220, 420),
            (0.55, (22, 30, 52), 8, 170, 360),
        ):
            bldgs = []
            bx = 0
            for _ in range(n_b):
                bw = int(rng.integers(58, 118))
                bh = int(rng.integers(hmin, hmax))
                wins = [(int(wx), int(wy)) for wx in range(10, bw - 12, 16) for wy in range(18, bh - 24, 24)
                        if rng.random() < 0.35]
                bldgs.append((bx, bw, bh, wins))
                bx += bw + int(rng.integers(6, 26))
            layers.append((col, depth, bldgs))
        out["gedung"] = layers
    if tema == "teknologi":
        out["node"] = [
            (rng.uniform(40, W - 40), rng.uniform(80, H - 80), rng.uniform(0.25, 0.55),
             rng.uniform(0, 6.28), rng.uniform(0.3, 0.8))
            for _ in range(18)
        ]
    return out

def buat_cahaya_parallax(tema, seed=31):
    """Parameter berkas sinar & bokeh parallax sesuai tema objek."""
    rng = np.random.default_rng(seed)
    skema = {
        "siang": ((255, 246, 210), (255, 250, 224), 0.65),
        "alam": ((255, 238, 178), (242, 252, 204), 0.68),
        "bengkel": ((255, 208, 138), (255, 222, 160), 0.72),
        "kota": ((214, 174, 255), (255, 214, 152), 0.62),
        "teknologi": ((86, 228, 248), (120, 242, 255), 0.68),
        "sungai": ((255, 210, 132), (255, 232, 176), 0.70),
        "studio": ((142, 186, 255), (210, 228, 255), 0.58),
        "grid": ((128, 178, 245), (190, 220, 255), 0.55),
    }
    ray_col, orb_col, gain = skema.get(tema, skema["studio"])
    rays = [
        (W * 0.20, 150, 220, 0.35, 0.0, 0.24),
        (W * 0.56, 120, 190, 0.55, 2.1, 0.18),
        (W * 0.84, 160, 240, 0.78, 4.2, 0.16),
    ]
    orbs = [
        (rng.uniform(0, W), rng.uniform(60, H * 0.82), rng.uniform(16, 38),
         rng.uniform(0.4, 1.15), rng.uniform(0, 6.28), rng.uniform(0.18, 0.42), rng.uniform(0.18, 0.38))
        for _ in range(9)
    ]
    return {"ray_col": ray_col, "orb_col": orb_col, "gain": gain, "rays": rays, "orbs": orbs}

def buat_bintang(n=85, seed=11):
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        x = rng.uniform(10, W - 10); y = rng.uniform(20, H * 0.74)
        r = rng.choice([1.1, 1.5, 2.1, 2.7], p=[0.45, 0.3, 0.17, 0.08])
        depth = 0.25 + 0.75 * (r / 2.7)
        out.append((x, y, r, rng.uniform(0, 6.28), rng.uniform(0.15, 0.6), depth))
    return out

def tekstur_kertas(seed=4):
    rng = np.random.default_rng(seed)
    g = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 5.0
    pos = np.clip(g, 0, 255).astype(np.uint8); neg = np.clip(-g, 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    vig = (np.clip(1 - 0.30 * np.clip(r - 0.55, 0, 1) ** 1.4, 0, 1) * 255).astype(np.uint8)
    return (cv2.merge([pos] * 3), cv2.merge([neg] * 3)), cv2.merge([vig] * 3)

def latar(tema, warna=None):
    """Latar malam navy fyp4 atau tema interaktif sesuai objek cerita."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if tema == "siang":
        top = np.array(hexc(warna or "1F5CA8"), np.float32)
        bot = np.array(hexc("8BC3EE"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 0.92
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.84) / (W * 0.36)) ** 2 + ((yy - H * 0.17) / (H * 0.20)) ** 2))[..., None]
        img = img + (np.array([255, 242, 206], np.float32) - img) * 0.32 * sun
        pg = np.exp(-(((xx - W / 2) / (W * 0.45)) ** 2 + ((yy - H * 0.80) / (H * 0.05)) ** 2))[..., None]
        img = img + (np.array(hexc("CBE4F9"), np.float32) - img) * 0.45 * pg
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "alam":
        top = np.array(hexc(warna or "3A6F8E"), np.float32)
        bot = np.array(hexc("CFE4C8"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 0.9
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.78) / (W * 0.38)) ** 2 + ((yy - H * 0.18) / (H * 0.22)) ** 2))[..., None]
        img = img + (np.array([255, 236, 182], np.float32) - img) * 0.42 * sun
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "bengkel":
        top = np.array(hexc(warna or "262A34"), np.float32)
        mid = np.array(hexc("4A4238"), np.float32)
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2 * 1.25)
        k = np.clip(1 - r / 0.9, 0, 1)[..., None] ** 1.2
        img = top + (mid - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "kota":
        top = np.array(hexc(warna or "192447"), np.float32)
        bot = np.array(hexc("6E5872"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 1.1
        img = top + (bot - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "teknologi":
        top = np.array(hexc(warna or "091C2A"), np.float32)
        mid = np.array(hexc("164A5E"), np.float32)
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.54) / H) ** 2 * 1.2)
        k = np.clip(1 - r / 0.85, 0, 1)[..., None] ** 1.35
        img = top + (mid - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "sungai":
        top = np.array(hexc(warna or "2A4770"), np.float32)
        bot = np.array(hexc("E8A878"), np.float32)
        k = np.clip(yy / (H * 0.7), 0, 1)[..., None] ** 1.05
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.5) / (W * 0.34)) ** 2 + ((yy - H * 0.62) / (H * 0.14)) ** 2))[..., None]
        img = img + (np.array([255, 224, 152], np.float32) - img) * 0.50 * sun
        return np.clip(img, 0, 255).astype(np.uint8)
    top = np.array(hexc(warna or "0D1430"), np.float32); mid = np.array(hexc("39446E"), np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.56) / H) ** 2 * 1.3)
    k = np.clip(1 - r / 0.85, 0, 1)[..., None] ** 1.4
    img = top + (mid - top) * k
    # nebula atmosferik lembut agar latar tidak polos
    neb = np.exp(-(((xx - W * 0.72) / (W * 0.45)) ** 2 + ((yy - H * 0.28) / (H * 0.24)) ** 2))[..., None]
    img = img + np.array([26, 44, 92], np.float32) * 0.42 * neb
    # panggung: elips terang samar di bawah benda
    pg = np.exp(-(((xx - W / 2) / (W * 0.45)) ** 2 + ((yy - H * 0.80) / (H * 0.05)) ** 2))[..., None]
    img = img + (np.array(hexc("4A5688"), np.float32) - img) * 0.45 * pg
    return np.clip(img, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- keluaran (desain fyp4)
class Bingkai:
    """Frame waktu FILE: intro thumbnail (0..INTRO) -> isi video -> outro follow di atas frame blur."""
    def __init__(self, vid, kerja=".", buat_thumb=True):
        import gaya_fyp4 as G
        self.G = G; self.v = vid; self.r = Perender(vid)
        self.off = G.INTRO if vid.intro else 0.0
        self.total = self.off + vid.total
        from outro_wandrone import OutroWanDrone
        self.outro = OutroWanDrone(vid.profil, W=W, H=H) if (vid.outro and vid.t_outro is not None) else None
        self.intro = None
        if vid.intro:
            png = os.path.join(kerja, "thumbnail.png"); meta = os.path.join(kerja, "thumb_meta.json")
            judul = vid.judul_thumb or f"Rakit *{vid.judul.upper()}*|dari nol!"
            li = next((i for i, L in enumerate(vid.langkah) if L.selamat), len(vid.langkah) - 1)
            t_s = vid.l_mulai[li] + 0.9
            vid.tanpa_caption = True; fr = self.r.frame(t_s); vid.tanpa_caption = False
            chip = vid.chip_thumb or (f"Cara kerja {vid.judul}", "simpel!")
            stp = vid.stempel_thumb or ("", "")
            if buat_thumb or not os.path.exists(png): G.buat_thumbnail(fr, judul, png, meta, chip[0], chip[1], stp[0], stp[1], tema=vid.tema)
            self.intro = G.Intro(png, meta, W, H); self._f0 = None

    def frame(self, tf):
        v = self.v
        if self.intro is not None and tf < self.off:
            if self._f0 is None: self._f0 = self.r.frame(0.0)
            return np.asarray(self.intro.frame(tf, self._f0).convert("RGB"))
        t = min(tf - self.off, v.total - 1e-3)
        fr = self.r.frame(t)
        if self.outro is not None and t >= v.t_outro:
            fr = self.outro.frame(fr, t - v.t_outro)
        return fr

def kontak(vid, waktu, keluar="sheet.jpg", kolom=4, waktu_file=False):
    """Contact sheet. waktu = detik isi video (tanpa intro) kecuali waktu_file=True."""
    b = Bingkai(vid) if (waktu_file or vid.outro) else None
    fr = []
    for t in waktu:
        img = b.frame(t if waktu_file else t + b.off) if b else Perender(vid).frame(t)
        fr.append(cv2.resize(img, (240, 427)))
    while len(fr) % kolom: fr.append(np.zeros_like(fr[0]))
    rows = [np.hstack(fr[i:i + kolom]) for i in range(0, len(fr), kolom)]
    Image.fromarray(np.vstack(rows)).save(keluar, quality=90); return keluar

def _pilih_encoder_video():
    """Pilih encoder GPU NVIDIA (h264_nvenc) bila berfungsi di ffmpeg; fallback ke libx264."""
    cpu = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-g", str(FPS), "-keyint_min", str(FPS), "-sc_threshold", "0", "-pix_fmt", "yuv420p"]
    if os.environ.get("WANVID_ENCODER", "").lower() == "cpu":
        return cpu
    kandidat = (
        ["-c:v", "h264_nvenc", "-preset", "p4", "-rc", "vbr", "-cq", "19", "-b:v", "0", "-g", str(FPS), "-bf", "0", "-pix_fmt", "yuv420p"],
        ["-c:v", "h264_nvenc", "-preset", "fast", "-cq", "19", "-g", str(FPS), "-bf", "0", "-pix_fmt", "yuv420p"],
    )
    frame_uji = b"\x00" * (256 * 256 * 3)
    for enc in kandidat:
        try:
            r = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "256x256", "-r", "30",
                 "-i", "-", "-frames:v", "1", *enc, "-f", "null", "-"],
                input=frame_uji, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10,
            )
            if r.returncode == 0:
                return enc
        except (OSError, subprocess.TimeoutExpired):
            break
    return cpu

def _render_potong(vid, a, b_, keluar, enc=None):
    b = Bingkai(vid, buat_thumb=False)
    fps = int(getattr(vid, "fps_render", FPS))
    enc = enc or _pilih_encoder_video()
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                           "-i", "-", *enc, keluar], stdin=subprocess.PIPE)
    for i in range(a, b_):
        ff.stdin.write(np.ascontiguousarray(b.frame(i / fps)).tobytes())
        if (i - a) % 150 == 0: print(f"frame {i}/{b_}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError(f"ffmpeg gagal saat encode dengan {enc[1]}")

def render(vid, keluar, backsound=None, proses=None):
    """Render gambar dibagi ke beberapa proses (default = jumlah CPU, maks 4), lalu disambung & diberi audio."""
    fps = int(getattr(vid, "fps_render", FPS))
    b = Bingkai(vid); n = int(round(b.total * fps)); tmp = keluar + ".video.mp4"
    enc = _pilih_encoder_video()
    mode = "DRAFT 15fps" if fps < FPS else f"FINAL {fps}fps"
    print(f"Encoder video: {enc[1]} ({'GPU' if 'nvenc' in enc[1] else 'CPU'}) | Mode: {mode}", flush=True)
    k = proses or max(1, min(4, os.cpu_count() or 1))
    import multiprocessing as mp
    if "fork" not in mp.get_all_start_methods(): k = 1
    batas = [round(n * i / k) for i in range(k + 1)]; bagian = [f"{keluar}.p{i}.mp4" for i in range(k)]
    if k == 1:
        _render_potong(vid, 0, n, tmp, enc)
    else:
        ctx = mp.get_context("fork"); ps = [ctx.Process(target=_render_potong, args=(vid, batas[i], batas[i + 1], bagian[i], enc)) for i in range(k)]
        for p_ in ps: p_.start()
        for p_ in ps: p_.join()
        daftar = keluar + ".list.txt"; open(daftar, "w").write("".join(f"file '{os.path.abspath(x).replace(chr(92), '/')}'\n" for x in bagian))
        subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", daftar, "-c", "copy", tmp])
        for x in bagian + [daftar]: os.remove(x)
    log = campur_audio(vid, b, tmp, keluar, backsound)
    os.remove(tmp)
    print("SFX:", ", ".join(f"{nm}@{t:.2f}" for t, nm in log))
    return keluar

def campur_audio(vid, b, video, keluar, backsound=None):
    """Audio fyp4: bus SFX 30% + ketikan 0,30 + VO (mulai di INTRO) + backsound 28% fade out 3 dtk -> -15 LUFS."""
    G = b.G; D = b.total
    sfx_w, ket_w = keluar + ".sfx.wav", keluar + ".ketik.wav"
    log = G.buat_audio(vid, D, b.off, sfx_w, ket_w)
    bs = backsound or os.path.join(ASSET, "backsound_edukasi.mp3")
    ins = ["-i", video, "-i", sfx_w, "-i", ket_w]; parts = ["[1:a]aresample=48000[s]", "[2:a]aresample=48000[k]"]; lab = ["[s]", "[k]"]; k = 3
    if vid.vo:
        ms = int(b.off * 1000)
        ins += ["-i", vid.vo]; parts.append(f"[{k}:a]aresample=48000,adelay={ms}|{ms},apad=whole_dur={D}[vo]"); lab.append("[vo]"); k += 1
    if bs and os.path.exists(bs) and not getattr(vid, "tanpa_musik", False):
        ins += ["-stream_loop", "-1", "-i", bs]
        parts.append(f"[{k}:a]aresample=48000,atrim=0:{D},asetpts=PTS-STARTPTS,volume={G.VOL_MUSIK},afade=t=out:st={max(0, D - 3)}:d=3[bg]"); lab.append("[bg]"); k += 1
    mix = f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-15:TP=-1.5:LRA=7,alimiter=limit=0.79:level=disabled[a]"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", ";".join(parts + [mix]), "-map", "0:v", "-map", "[a]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-t", f"{D}", keluar])
    for f_ in (sfx_w, ket_w): os.remove(f_)
    return log

def naskah_vo(vid):
    """Naskah untuk ElevenLabs: satu kalimat per baris (frasa digabung, tanda * dibuang).
    Kalimat terakhir otomatis "Follow WanDrone Palembang!"."""
    return "\n".join(" ".join(L.frasa) for L in vid.langkah)

def percepat_vo(vo, tempo, keluar=None):
    """Percepat VO tanpa mengubah nada (atempo). Nama keluaran mengikuti nama VO supaya tidak tertukar."""
    if abs(tempo - 1.0) < 1e-3: return vo
    keluar = keluar or os.path.splitext(os.path.basename(vo))[0] + f"_x{tempo:g}.wav"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", vo, "-af", f"atempo={tempo}", "-ar", "48000", keluar])
    return keluar

def utama(vid, argv=None):
    """CLI: python adegan.py naskah | waktu | stills [t1,t2,..] | render hasil.mp4
       [--vo vo.mp3] [--tempo 1.15] [--musik file] [--judul "Rakit *POMPA AIR*|dari nol!"]
       [--profil foto.jpg] [--username nama_akun] [--nama "Nama"] [--platform Instagram] [--tanpa-intro] [--tanpa-outro]"""
    a = argv or sys.argv[1:]; vo = None; mus = None
    def arg(k):
        return a[a.index(k) + 1] if k in a else None
    vo = arg("--vo"); mus = arg("--musik")
    if arg("--judul"): vid.judul_thumb = arg("--judul")
    for k, kk in (("--profil", "foto"), ("--username", "username"), ("--nama", "nama"), ("--platform", "platform")):
        if arg(k): vid.profil[kk] = arg(k)
    if "--tanpa-intro" in a: vid.intro = False
    if "--tanpa-outro" in a and vid.langkah and vid.langkah[-1].outro: vid.outro = False; vid.langkah.pop()
    tempo = float(arg("--tempo")) if "--tempo" in a else (1.0 if vid.waktu_manual else 1.15)
    if "--tanpa-sfx" in a: vid.tanpa_sfx = True
    if "--no-blur" in a: vid.motion_blur = 0.0
    if "--draft" in a: vid.fps_render = 15
    if vo: vo = percepat_vo(vo, tempo)
    if not a or a[0] == "naskah": print(naskah_vo(vid)); return
    vid.susun_waktu(vo)
    off = 2.65 if vid.intro else 0.0
    if a[0] == "waktu":
        for m, l, f in vid.frasa: print(f"{m + off:6.2f}  L{l:02d}  {f}")
        if vid.t_outro is not None: print(f"{vid.t_outro + off:6.2f}  outro follow")
        print("total", round(vid.total + off, 2), "(termasuk intro thumbnail)" if off else "")
        if vid.total < 40: print("PERINGATAN: isi < 40 dtk — tambah langkah/kalimat")
        return
    if a[0] == "stills":
        ts = [float(x) for x in a[1].split(",")] if len(a) > 1 and not a[1].startswith("--") else \
             [vid.l_mulai[i] + 0.7 for i in range(len(vid.langkah))]
        print(kontak(vid, ts)); return
    if a[0] == "render":
        if vid.total < 40: print(f"PERINGATAN: isi {vid.total:.1f} dtk < 40 dtk")
        print(render(vid, a[1], backsound=mus)); return
