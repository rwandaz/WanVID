"""komponen_halus.py — Pustaka bentuk 3D lengkung halus & easing alami untuk wanvid3.

Tujuan: menghindari bentuk "melulu kotak" dan gerakan linear kaku.
Pemakaian di adegan.py:
    from komponen_halus import (
        ease_halus, ease_out_kubik, ease_back_halus,
        bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
        tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
    )
"""
import math
import numpy as np
from rakit import Mesh, bubut, gabung, kotak_halus, silinder


# ---------------------------------------------------------------- Easing alami
def ease_halus(p: float) -> float:
    """Smoothstep kubik 0..1 (tenang di awal & akhir, tanpa hentakan)."""
    x = max(0.0, min(1.0, float(p)))
    return x * x * (3.0 - 2.0 * x)


def ease_out_kubik(p: float) -> float:
    x = max(0.0, min(1.0, float(p)))
    return 1.0 - (1.0 - x) ** 3


def ease_back_halus(p: float, s: float = 1.25) -> float:
    x = max(0.0, min(1.0, float(p))) - 1.0
    return 1.0 + (s + 1.0) * x ** 3 + s * x ** 2


# ---------------------------------------------------------------- Helper mesh lengkung
def bodi_aerodinamis(sx=0.95, sy=0.38, sz=1.55, seg=28):
    """Badan drone/kendaraan aerodinamis halus (bukan balok) dari profil bubut elipsoidal."""
    prof = []
    for k in range(13):
        u = k / 12.0
        a = (u - 0.5) * math.pi
        r = max(0.02, math.cos(a) ** 0.72)
        y = math.sin(a) * 0.5
        prof.append((r, y))
    m = bubut(prof, seg=seg, halus=True).putar(rx=90).skala(sx * 0.52, sy * 0.52, sz)
    P = m.P.copy()
    P[:, :, 1] = np.where(P[:, :, 1] < 0, P[:, :, 1] * 0.78, P[:, :, 1])
    return Mesh(P, m.N.copy(), m.UV.copy())


def lengan_taper(panjang=1.25, r_pangkal=0.095, r_ujung=0.062, seg=20):
    """Lengan silinder meruncing halus (sepanjang sumbu X)."""
    return bubut([(r_pangkal, -panjang / 2), (r_ujung, panjang / 2)], seg=seg, halus=True).putar(rz=-90).skala(1.0, 0.85, 1.0)


def blower_pir(skala=1.0, seg=28):
    """Bola air blower karet berbentuk pir organik (lebih realistis dari kapsul)."""
    prof = [
        (0.02, -0.32), (0.14, -0.28), (0.23, -0.18),
        (0.25, -0.05), (0.20, 0.08), (0.11, 0.20),
        (0.055, 0.28), (0.045, 0.34),
    ]
    return bubut([(r * skala, y * skala) for r, y in prof], seg=seg, halus=True)


def kain_lembut(sx=0.62, sz=0.50, tinggi_lipat=0.045, nx=14, nz=12):
    """Kain microfiber tipis dengan lipatan gelombang lembut."""
    def _h(x, z):
        return tinggi_lipat * (math.sin(x * 7.5 + z * 3.0) * 0.65 + math.cos(z * 6.0 - x * 2.5) * 0.35)

    def _tri(p0, p1, p2):
        a, b, c = np.array(p0, np.float32), np.array(p1, np.float32), np.array(p2, np.float32)
        n = np.cross(b - a, c - a)
        ln = np.linalg.norm(n) + 1e-9
        return (a, b, c), n / ln

    Ps, Ns = [], []
    thick = 0.022
    for iz in range(nz - 1):
        z0 = (iz / (nz - 1) - 0.5) * sz
        z1 = ((iz + 1) / (nz - 1) - 0.5) * sz
        for ix in range(nx - 1):
            x0 = (ix / (nx - 1) - 0.5) * sx
            x1 = ((ix + 1) / (nx - 1) - 0.5) * sx
            q00, q10 = [x0, _h(x0, z0), z0], [x1, _h(x1, z0), z0]
            q01, q11 = [x0, _h(x0, z1), z1], [x1, _h(x1, z1), z1]
            for p0, p1, p2 in ((q00, q01, q11), (q00, q11, q10)):
                t, n = _tri(p0, p1, p2)
                Ps.append(t); Ns.append([n, n, n])
            b00, b10 = [x0, q00[1] - thick, z0], [x1, q10[1] - thick, z0]
            b01, b11 = [x0, q01[1] - thick, z1], [x1, q11[1] - thick, z1]
            for p0, p1, p2 in ((b00, b11, b01), (b00, b10, b11)):
                t, n = _tri(p0, p1, p2)
                Ps.append(t); Ns.append([n, n, n])
    return Mesh(np.array(Ps, np.float32), np.array(Ns, np.float32))


def tas_empuk(sx=2.3, sy=0.72, sz=1.65):
    """Casing tas drone dengan sudut membulat lembut (bukan balok tajam)."""
    return kotak_halus(sx, sy, sz, r=min(sx, sy, sz) * 0.22)


def bukit_kecil(r=1.8, h=0.55, seg=24):
    """Gundukan tanah/rumput halus untuk adegan outdoor alam."""
    prof = [(max(0.02, r * math.cos(a)), h * math.sin(a)) for a in np.linspace(0.0, math.pi * 0.49, 8)]
    return bubut(prof, seg=seg, halus=True)


def pohon_halus(tinggi=2.2, r_tajuk=0.68, seg=20):
    """Pohon outdoor sederhana (batang silinder + tajuk bertingkat lembut)."""
    batang = silinder(0.11, tinggi * 0.46, seg=12).geser(0, tinggi * 0.23, 0)
    t1 = bubut([(0.02, 0.0), (r_tajuk, 0.05), (r_tajuk * 0.55, tinggi * 0.30), (0.02, tinggi * 0.48)],
               seg=seg, halus=True).geser(0, tinggi * 0.38, 0)
    t2 = bubut([(0.02, 0.0), (r_tajuk * 0.78, 0.04), (r_tajuk * 0.42, tinggi * 0.25), (0.02, tinggi * 0.40)],
               seg=seg, halus=True).geser(0, tinggi * 0.62, 0)
    return gabung(batang, t1, t2)


def gedung_kota(w=1.2, d=1.2, h=3.2):
    """Siluet gedung bertingkat ringan untuk latar kota/pemetaan."""
    bawah = kotak_halus(w, h * 0.78, d, r=min(w, d) * 0.08).geser(0, h * 0.39, 0)
    atas = kotak_halus(w * 0.76, h * 0.22, d * 0.76, r=min(w, d) * 0.07).geser(0, h * 0.89, 0)
    return gabung(bawah, atas)
