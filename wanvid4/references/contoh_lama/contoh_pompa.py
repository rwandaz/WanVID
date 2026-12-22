"""build: tiruan video referensi pompa air ("Congratulations! You've just created a water pump!").
Waktu frasa = waktu caption video referensi (40,1 dtk), audio = audio referensi.
  python3 contoh_pompa.py render pompa.mp4 --vo audio_referensi.wav --tanpa-sfx
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rakit import *

v = Video("water pump", tema="studio", bahasa="en")
HY = 1.0
Z = lambda m: m.putar(rx=90)      # sumbu Y mesh -> sumbu Z (poros motor)

# ---------- kawat tembaga (tampil sendiri di awal)
v.tambah("kawat", sapuan(bezier((-0.9, -0.5, 0), (-0.3, -0.1, 0), (0.3, 0.3, 0), (0.9, 0.6, 0)), 0.035, 8), "tembaga",
         pos=(0, HY, 0), kilap=0.8)
# ---------- stator: cincin baja bergigi + kumparan
st = Z(cincin(0.62, 0.50, 0.9, seg=96))
kp = None
for k in range(12):
    a = k * 30
    st = st + kotak(0.09, 0.16, 0.9).geser(0, 0.43, 0).putar(rz=a)
    loop = None
    for j, w in enumerate((0.075, 0.10)):
        path = [(-w, 0, -0.47), (w, 0, -0.47), (w, 0, 0.47), (-w, 0, 0.47), (-w, 0, -0.47)]
        pts = np.concatenate([np.linspace(path[i], path[i + 1], 6)[:-1] for i in range(4)] + [np.array([path[0]])])
        l = sapuan(pts, 0.03, 6).geser(0, 0.40 - 0.035 * j, 0).putar(rz=a)
        loop = l if loop is None else loop + l
    kp = loop if kp is None else kp + loop
v.tambah("stator", st, "baja", pos=(0, HY, 0), kilap=0.6)
v.tambah("kumparan", kp, "tembaga", pos=(0, HY, 0), kilap=0.8)
# ---------- rotor sangkar + poros
rot = Z(silinder(0.30, 0.86, 40))
for k in range(14): rot = rot + kotak(0.04, 0.025, 0.90).geser(0, 0.30, 0).putar(rz=k * 360 / 14)
rot = rot + Z(cincin(0.32, 0.12, 0.06, 40)).geser(0, 0, 0.45) + Z(cincin(0.32, 0.12, 0.06, 40)).geser(0, 0, -0.45)
v.tambah("rotor", rot, "besi", pos=(0, HY, 0), kilap=0.7)
v.tambah("poros", Z(silinder(0.06, 2.3, 20)).geser(0, 0, 0.25) + kotak(0.03, 0.03, 0.30).geser(0, 0.06, 1.15), "baja", pos=(0, HY, 0), kilap=1.0)
# ---------- rumah motor detail: badan, sirip, tutup depan berbaut, kotak terminal + pelat nama
R = 0.64
rum = Z(silinder(R, 1.12, 48))
rum = rum + Z(sirip_aksial(R, 1.02, n=26, tinggi=0.07, tebal=0.035, lewati=(12, 13, 14)))
rum = rum + Z(bubut([(R + 0.02, 0.56), (R + 0.02, 0.62), (0.52, 0.70), (0.20, 0.72)], 48))          # tutup depan
rum = rum + Z(lingkar_baut(0.56, 6, r=0.035, h=0.04).geser(0, 0.66, 0))                         # baut tutup depan
rum = rum + Z(bubut([(0.20, -0.72), (0.52, -0.70), (R + 0.02, -0.62), (R + 0.02, -0.56)], 48))
rum = rum + Z(lingkar_baut(0.56, 6, r=0.035, h=0.04).putar(rx=180).geser(0, -0.66, 0))
v.tambah("rumah", rum, "biru_mesin", pos=(0, HY, 0), kilap=0.35)
tb = kotak(0.36, 0.20, 0.46).geser(0, R + 0.12, 0.02) + kotak(0.40, 0.04, 0.50).geser(0, R + 0.23, 0.02)
tb = tb + lingkar_baut(0.0, 1, r=0.03).geser(0.15, R + 0.25, 0.22) + lingkar_baut(0.0, 1, r=0.03).geser(-0.15, R + 0.25, -0.18)
tb = tb + silinder(0.06, 0.10).putar(rz=90).geser(-0.23, R + 0.10, 0.15)
v.tambah("terminal", tb, "biru_mesin", pos=(0, HY, 0), kilap=0.35)
v.tambah("pelat", pelat_nama(0.34, 0.22).putar(ry=90).geser(R + 0.09, 0.05, 0.02), "krem", pos=(0, HY, 0), kilap=0.6)
kaki = kotak(1.30, 0.07, 1.00).geser(0, -0.90, 0)
for sx in (-0.42, 0.42):
    for sz in (-0.33, 0.33):
        kaki = kaki + kotak(0.26, 0.32, 0.20).geser(sx, -0.70, sz) + kotak(0.36, 0.05, 0.28).geser(sx, -0.84, sz)
        kaki = kaki + baut(0.035, 0.04).geser(sx + 0.11, -0.815, sz)
v.tambah("kaki", kaki, "biru_mesin", pos=(0, HY, 0), kilap=0.3)
# ---------- kipas belakang + tutup berkisi
kip = Z(silinder(0.10, 0.12, 20))
for k in range(8): kip = kip + kotak(0.05, 0.42, 0.14).putar(ry=25).geser(0, 0.27, 0).putar(rz=k * 45)
v.tambah("kipas", kip, "putih", pos=(0, HY, -0.86), kilap=0.4)
tut = Z(bubut([(0.66, 0.0), (0.66, -0.25), (0.58, -0.34), (0.0, -0.38)], 40, tutup=False))
for k in range(16): tut = tut + kotak(0.035, 0.40, 0.03).geser(0, 0.25, -0.37).putar(rz=k * 22.5)
tut = tut + Z(torus(0.25, 0.02, 32)).geser(0, 0, -0.38) + Z(torus(0.45, 0.02, 32)).geser(0, 0, -0.355)
v.tambah("tutup_kipas", tut, "biru_mesin", pos=(0, HY, -0.72), kilap=0.3)
# ---------- seal pegas
v.tambah("seal", gabung(sapuan(heliks(0.13, 0.22, 5, 20), 0.022, 6).putar(rx=90).geser(0, 0, 0.82),
                        Z(cincin(0.20, 0.07, 0.05, 40)).geser(0, 0, 1.06), Z(cincin(0.20, 0.07, 0.05, 40)).geser(0, 0, 0.80)),
         "baja", pos=(0, HY, 0), kilap=0.9)
# ---------- impeller emas: piringan + 6 sudu lembaran + mur
imp = Z(cincin(0.52, 0.06, 0.04, 64)).geser(0, 0, -0.07) + Z(silinder(0.12, 0.18, 24))
for k in range(6): imp = imp + Z(sudu_lembar(0.12, 0.50, 1.25, 0.12).putar(ry=k * 60)).geser(0, 0, 0)
imp = imp + Z(cincin(0.08, 0.0, 0.06, 6)).geser(0, 0, 0.12)
v.tambah("impeller", imp, "emas", pos=(0, HY, 1.08), kilap=0.7)
# ---------- rumah spiral detail: badan spiral, tutup depan berbaut, leher pipa masuk & keluar berflens
vol = Z(cincin(lambda th: 0.62 + 0.18 * ((th - math.pi / 2) % (2 * math.pi)) / (2 * math.pi), 0.0, 0.44, 96))
vol = vol + Z(flens(0.60, 0.20, 0.07, n_baut=8, r_baut=0.50)).geser(0, 0, 0.25)                    # tutup depan berbaut
vol = vol + Z(silinder(0.21, 0.40, 32)).geser(0, 0, 0.47) + Z(flens(0.32, 0.18, 0.06, n_baut=6)).geser(0, 0, 0.69)
neck = sapuan(bezier((0.55, 0.45, 0), (0.62, 0.70, 0), (0.62, 0.90, 0), (0.62, 1.10, 0)), 0.18, 20)
vol = vol + neck + flens(0.30, 0.17, 0.07, n_baut=6).geser(0.62, 1.12, 0)
vol = vol + Z(lingkar_baut(0.75, 10, r=0.035, h=0.04).putar(rx=180)).geser(0, 0, -0.23)              # baut belakang volute
vol = vol + kotak(0.22, 0.30, 0.40).geser(-0.40, -0.70, 0) + kotak(0.22, 0.30, 0.40).geser(0.40, -0.70, 0)   # kaki volute
v.tambah("volute", vol, "biru_mesin", pos=(0, HY, 1.08), kilap=0.35)
v.tambah("sumbat", silinder(0.05, 0.08, 6).geser(-0.15, 0.80, 0.0), "kuningan", pos=(0, HY, 1.08), kilap=0.8)
# ---------- AIR (shader air: badan bening + garis alir bergerak + tepi terang)
kol = cincin(0.62, 0.0, 0.02, 64); kol.UV[..., 0] /= 0.62
v.tambah("kolam", kol, "air", pos=(0, 0.02, 2.55), air=dict(jenis="kolam", laju=1.4))
v.tambah("aliran", sapuan(bezier((0, -0.02, 2.55), (0, 0.50, 2.58), (0, HY + 0.02, 2.40), (0, HY, 1.80), 40),
                          lambda q: 0.15 + 0.03 * q, 14, tutup=False, rapat=2.2),
         "air", air=dict(jenis="alir", laju=1.7, pekat=0.5))

def pancuran_mesh(T, x0=0.62, y0=HY + 1.15, z0=1.08):
    """Kolom air pancuran: 4 pita air yang meliuk naik dan berubah tiap frame."""
    m = None
    for k in range(4):
        H = 0.85 + 0.18 * math.sin(T * 3.1 + k * 2.3) + (0.15 if k == 0 else 0)
        sq = np.linspace(0, 1, 16); ph = k * 1.7
        xs = x0 + (0.06 * math.cos(ph) * (1 + sq) + 0.07 * sq * np.sin(sq * 6 + T * 8 + ph))
        zs = z0 + (0.06 * math.sin(ph) * (1 + sq) + 0.07 * sq * np.cos(sq * 5 + T * 7 + ph))
        ys = y0 + sq * H
        rr = (0.13 if k == 0 else 0.095) * (1 - 0.55 * sq) * (1 + 0.18 * np.sin(sq * 11 + T * 13 + ph))
        tb = sapuan(np.stack([xs, ys, zs], 1), rr, 10, rapat=2.6)
        tb.UV[..., 0] += k * 0.37
        m = tb if m is None else m + tb
    return m
v.tambah("pancuran", pancuran_mesh, "air", air=dict(jenis="alir", laju=2.4, pekat=0.45))
v.tambah("pancar_masuk", sapuan([(0, HY, 1.80), (0, HY, 1.50), (0, HY, 1.20)], lambda q: 0.07 - 0.02 * q, 10, rapat=3.0),
         "air", air=dict(jenis="alir", laju=2.2, pekat=0.5))
v.tambah("lembar_air", cincin(0.56, 0.13, 0.012, 72).putar(rx=90), "air", pos=(0, HY, 1.24), air=dict(jenis="radial", laju=1.6, pekat=0.35))

PUTAR = ["rotor", "poros", "kipas", "impeller"]
OUT = (0.62, HY + 1.18, 1.08)          # mulut pipa keluar
IN = (0, HY, 1.75)                      # mulut pipa masuk

def putar(c, rps=1.6):
    for n in PUTAR: c.pose(n, rot=(0, 0, 360 * rps * c.T))

def medan(c):
    putar(c, 0.8); c.warna("kumparan", (255, 190, 90))
    c.busur((0, HY, 0.5), 0.55, (0, 0, 1), 0, 300, putar=c.T * 120)
    c.busur((0, HY, -0.5), 0.55, (0, 0, 1), 0, 300, putar=-c.T * 120, warna=(120, 220, 230))

MOTOR = ("rumah", "terminal", "pelat")

def panas(c):
    putar(c); c.warna("kumparan", (238, 72, 40))
    c.tembus(*MOTOR, kadar=0.82); c.tembus("stator", kadar=0.6)
    for x in (-0.25, 0.0, 0.25): c.gelombang_panas((0, HY + 0.62, x))

def udara(c):
    putar(c); c.semprot((0, HY, -1.15), (0, 0, -1), (200, 230, 245), n=50, laju=1.8, sebar=0.35, umur=0.9, grav=0)

def masuk_air(c):
    putar(c)
    c.semprot(IN, (0, 0, -1), (190, 240, 250), n=25, laju=0.9, sebar=0.10, umur=0.75, grav=0, ukuran=1, seed=11)

def lempar(c):
    putar(c, 2.0); masuk_air(c)
    c.semprot((0, HY, 1.22), (0, 0, 0.45), (185, 240, 250), n=70, laju=1.5, sebar=0.85, umur=0.6, grav=-1.5, ukuran=2, seed=4)

def riak(c):
    for k in range(3):
        r = 0.55 + 0.35 * ((c.T * 0.7 + k / 3) % 1.0)
        c.busur((0, 0.03, 2.55), r, (0, 1, 0), 0, 360, warna=(150, 225, 235), putus=False, tebal=1)

# jalur air di dalam casing: spiral dari tengah impeller keluar ke leher pipa lalu naik
_th = np.linspace(math.radians(39) - 2 * math.pi, math.radians(39), 40)
_r = np.linspace(0.30, 0.70, 40)
SPIRAL = np.stack([_r * np.cos(_th), HY + _r * np.sin(_th), np.full(40, 1.08)], 1)
LEHER = bezier((0.55, HY + 0.45, 1.08), (0.62, HY + 0.70, 1.08), (0.62, HY + 0.95, 1.08), (0.62, HY + 1.45, 1.08), 16)
JALUR_AIR = np.concatenate([[(0, HY, 1.75), (0, HY, 1.15)], SPIRAL, LEHER])

v.tambah("air_dalam", sapuan(JALUR_AIR[1:], 0.075, 10, rapat=3.0), "air", air=dict(jenis="alir", laju=2.0, pekat=0.55))

def pancur(c, n=70):
    riak(c)
    putar(c, 2.0); masuk_air(c)
    top = (OUT[0], OUT[1] + 0.80, OUT[2])
    c.semprot(top, (0, 0.6, 0), (150, 225, 242), n=55, laju=1.4, sebar=0.55, umur=1.1, grav=-2.8, ukuran=3, seed=6)
    c.semprot(top, (0, 0.5, 0), (110, 205, 230), n=40, laju=1.2, sebar=0.45, umur=1.0, grav=-2.8, ukuran=2, seed=9)
    c.semprot(top, (0, 0.8, 0), (225, 250, 255), n=35, laju=1.7, sebar=0.70, umur=1.0, grav=-2.6, ukuran=1, seed=8)

def selesai(c):
    pancur(c, 80)
    for k, p in enumerate([(0.9, HY + 1.5, 1.2), (-0.8, HY + 0.9, 0.6), (0.3, HY + 1.9, 1.0), (-0.5, HY - 0.3, 1.6)]): c.kilau(p, 6, k * 1.7)

SEMUA = ["stator", "kumparan", "rotor", "poros", "kipas"]
v.cerita(
    Langkah("If you wind | copper wire", Kam((0, HY + 0.05, 0), (-50, -40), 12, (5.5, 5.2)),
            baru=["kawat"], tampil=["kawat"], label={"kawat": ("COPPER", EMAS, (-0.4, -0.3, 0))}),
    Langkah("around the teeth | inside this | steel ring, | you've made | a stator.", Kam((0, HY, 0), (-12, 4), 6, (8.1, 6.9)),
            baru=["stator", "kumparan"], bangun={"stator": "sapu", "kumparan": "susun"}, lama_bangun=2.4, label={"stator": ("STATOR", EMAS, (0, 0.62, 0.45))}, sembunyi=["kawat"]),
    Langkah("Slide in a rotor.", Kam((0, HY, 0.3), (-55, -40), 14, (9.3, 8.4)), baru=["rotor", "poros"], masuk="depan", bangun="masuk",
            label={"rotor": ("ROTOR", EMAS, (0, 0.30, 0.3))}),
    Langkah("Power the coils | and their rotating | magnetic field | spins the rotor | and shaft.", Kam((0, HY, 0.2), (-25, -45), 10, (8.4, 9.6)),
            gerak=medan, label={"kumparan": ("COILS", EMAS, (0.40, 0.25, 0.4)), "poros": ("SHAFT", EMAS, (0, 0, 1.2))}, dengung=True),
    Langkah("You've got a motor.", Kam((0, HY - 0.1, 0), (-140, -120), 12, (11.1, 10.2)), baru=["rumah", "kaki", "terminal", "pelat"], bangun={"rumah": "sapu", "kaki": "sapu", "terminal": "susun", "pelat": "susun"}, gerak=putar, dengung=True),
    Langkah("The coils get hot,", Kam((0, HY, 0), (-80, -70), 10, (9.0, 8.4)), gerak=panas, dengung=True,
            label={"kumparan": ("HOT", (216, 69, 63), (0.40, 0.30, 0.3))}),
    Langkah("so put a fan | on one end | of the shaft.", Kam((0, HY, -0.6), (-150, -165), 10, (7.5, 6.9)), baru=["kipas"], bangun="susun",
            label={"kipas": ("FAN", EMAS, (0.25, 0.3, 0))}, gerak=putar, dengung=True),
    Langkah("If that end | can move air,", Kam((0, HY, -0.7), (-200, -215), 12, (8.1, 7.5)), baru=["tutup_kipas"], masuk="skala",
            label={"tutup_kipas": ("GUARD", EMAS, (-0.4, -0.3, -0.3))}, gerak=udara, dengung=True),
    Langkah("can the other | move water?", Kam((0, HY, 0.4), (-60, -20), 8, (8.8, 7.6)), dengung=True,
            gerak=lambda c: (putar(c), c.tembus(*MOTOR, kadar=0.82), c.tembus("tutup_kipas", "stator", kadar=0.6),
                             c.alir([(0, HY + 0.02, -1.0), (0, HY + 0.02, 1.3)], (255, 220, 120), n=14, laju=1.2, ukuran=2))),
    Langkah("Fit a spring-loaded | seal to keep | the motor dry.", Kam((0, HY, 0.85), (35, 50), 12, (5.1, 4.5)), baru=["seal"], bangun="tumbuh", lama_bangun=1.4,
            label={"seal": ("SEAL", EMAS, (0.15, 0.18, 0.8))}, gerak=putar, dengung=True),
    Langkah("Then attach | an impeller.", Kam((0, HY, 0.9), (40, 25), 10, (6.9, 6.3)), baru=["impeller"], bangun="susun", lama_bangun=1.4,
            label={"impeller": ("IMPELLER", EMAS, (0.35, -0.3, 0))}, gerak=putar, dengung=True),
    Langkah("Water enters | through the center.", baru=["pancar_masuk"], masuk="skala", kam=Kam((0, HY, 1.1), (20, 8), 8, (6.9, 6.0)), gerak=masuk_air, dengung=True),
    Langkah("The curved blades | fling it | in all directions.", baru=["lembar_air"], masuk="skala", kam=Kam((0, HY, 1.1), (5, -5), 6, (6.3, 6.9)), gerak=lempar, dengung=True),
    Langkah("So bolt on | a spiral casing.", sembunyi=["lembar_air", "pancar_masuk"], kam=Kam((0, HY + 0.2, 0.9), (30, 15), 10, (8.4, 7.5)), baru=["volute", "sumbat"], bangun={"volute": "sapu", "sumbat": "susun"},
            label={"volute": ("VOLUTE", EMAS, (0.55, 0.45, 0.2))}, gerak=putar, dengung=True),
    Langkah("It collects the water | and sends it | up one pipe.", Kam((0.3, HY + 0.5, 1.2), (25, 45), (8, 14), (10.5, 9.6)),
            gerak=lambda c: (pancur(c), c.tembus("volute", "sumbat", kadar=0.8), c.alir(JALUR_AIR, (225, 250, 255), n=30, laju=1.4, ukuran=1)),
            baru=["kolam", "aliran", "pancuran", "air_dalam"], masuk="skala", label={"volute": ("OUTLET", EMAS, (0.62, 1.25, 0))}, dengung=True),
    Langkah("Congratulations! | You've just created | a water pump!", sembunyi=["air_dalam"], kam=Kam((0, HY + 0.25, 0.55), (98, 80), (12, 15), (16.2, 15.4)),
            selamat=True, gerak=selesai, dengung=True),
)
# waktu caption video referensi (dibaca dari videonya)
v.waktu_manual = ([0.6, 1.2, 2.0, 2.8, 3.4, 4.6, 5.0, 6.2, 7.6, 8.8, 9.6, 10.4, 11.4, 12.4, 13.8, 15.2, 16.2, 16.8, 17.8, 18.6,
                   19.8, 20.4, 21.6, 22.6, 23.4, 24.6, 25.4, 26.6, 27.4, 28.4, 29.4, 30.0, 31.4, 32.2, 34.0, 35.0, 35.6, 36.8,
                   38.2, 39.2], 40.1)

if __name__ == "__main__":
    utama(v)
