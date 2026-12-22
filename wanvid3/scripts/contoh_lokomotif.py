"""fyp5: contoh utama — alur build (rakit dari nol) dengan desain fyp4.
Jalankan dari folder kerja:  python3 <skill>/scripts/contoh_lokomotif.py naskah | waktu | stills | render lokomotif.mp4 [--vo vo.mp3]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rakit import *

v = Video("lokomotif diesel", tema="studio", bahasa="id")
v.judul_thumb = "Rakit *LOKOMOTIF*|dari nol!"   # judul intro thumbnail (| = baris baru, *kata kunci* kuning)
Zx = lambda m: m.putar(rz=90)     # sumbu Y -> sumbu X
Zz = lambda m: m.putar(rx=90)     # sumbu Y -> sumbu Z (gandar)

AXLES = [1.97, 1.55, 1.13, -1.13, -1.55, -1.97]
AY = 0.32           # tinggi pusat gandar

# ---------------- 1 silinder + piston (pembuka)
v.tambah("silinder1", bubut([(0.15, -0.25), (0.15, 0.25)], 32, tutup=False) + cincin(0.19, 0.15, 0.05, 32).geser(0, 0.25, 0)
         + cincin(0.19, 0.15, 0.05, 32).geser(0, -0.25, 0), "baja", pos=(0.1, 1.05, 0), kilap=0.8, bening=0.55)
v.tambah("piston1", gabung(silinder(0.135, 0.14, 28), cincin(0.138, 0.12, 0.015, 28).geser(0, 0.03, 0),
                           cincin(0.138, 0.12, 0.015, 28).geser(0, -0.01, 0),
                           sapuan([(0, -0.05, 0), (0, -0.40, 0)], 0.03, 8)), "besi", pos=(0.1, 1.05, 0), kilap=0.8)

# ---------------- rangka (platform) + mesin diesel V16
rk = kotak(5.0, 0.12, 0.95).geser(0, 0.62, 0)
for sx in (-2.5, 2.5): rk = rk + kotak(0.10, 0.22, 1.0).geser(sx, 0.55, 0) + kotak(0.14, 0.08, 0.14).geser(sx + (0.1 if sx > 0 else -0.1), 0.50, 0)
for x in np.arange(-2.3, 2.31, 0.46): rk = rk + kotak(0.05, 0.08, 0.98).geser(x, 0.54, 0)
v.tambah("rangka", rk, "hitam", kilap=0.3)

eng = kotak(1.75, 0.30, 0.55).geser(0, 0.83, 0)                                 # bak engkol
for i in range(8):
    x = -0.70 + i * 0.20
    for sz, rx in ((0.17, -35), (-0.17, 35)):
        eng = eng + kotak(0.17, 0.20, 0.20).putar(rx=rx).geser(x, 1.06, sz)      # blok silinder
        eng = eng + kotak(0.15, 0.06, 0.16).putar(rx=rx).geser(x, 1.16, sz * 1.35) # tutup katup
        eng = eng + baut(0.022, 0.02).putar(rx=rx).geser(x + 0.05, 1.20, sz * 1.38)
eng = eng + sapuan([(-0.85, 1.28, 0), (0.85, 1.28, 0)], 0.05, 12)               # pipa buang
eng = eng + bola(0.13).geser(0.98, 1.20, 0) + Zx(silinder(0.06, 0.25)).geser(0.98, 1.40, 0).putar() # turbo
eng = eng + Zx(roda_gigi(0.22, 24, 0.08, 0.05)).geser(-0.92, 0.88, 0)            # roda gila
v.tambah("mesin", eng, (120, 132, 148), kilap=0.6)

# ---------------- alternator utama
alt = Zx(silinder(0.30, 0.50, 40)) + Zx(sirip_aksial(0.30, 0.40, n=20, tinggi=0.04, tebal=0.03))
alt = alt + Zx(flens(0.34, 0.08, 0.05, n_baut=8)).geser(-0.26, 0, 0) + Zx(flens(0.34, 0.08, 0.05, n_baut=8)).geser(0.26, 0, 0)
alt = alt + kotak(0.25, 0.10, 0.20).geser(0, 0.34, 0)
v.tambah("alternator", alt, "biru_mesin", pos=(-1.30, 0.98, 0), kilap=0.45)

# ---------------- gandar: 2 roda berflens + poros + roda gigi (berputar di pusatnya)
def gandar():
    roda = bubut([(0.05, -0.05), (0.20, -0.05), (0.20, 0.02), (0.235, 0.03), (0.235, 0.05), (0.06, 0.05)], 36)
    roda = roda + cincin(0.12, 0.05, 0.11, 24)
    for k in range(6): roda = roda + kotak(0.035, 0.008, 0.10).geser(0, 0.052, 0.13).putar(ry=k * 60)
    m = Zz(roda).geser(0, 0, 0.30) + Zz(roda.putar(rx=180)).geser(0, 0, -0.30)
    m = m + Zz(silinder(0.035, 0.72, 16)) + Zz(roda_gigi(0.15, 22, 0.05, 0.03)).geser(0, 0, 0.17)
    return m
G = gandar()
for i, x in enumerate(AXLES): v.tambah(f"gandar{i}", G, "baja", pos=(x, AY, 0), kilap=0.8)

# ---------------- motor traksi (satu per gandar) + kabel
mt = None
for x in AXLES:
    s = 1 if x > 0 else -1
    one = Zz(silinder(0.12, 0.34, 28)) + Zz(sirip_aksial(0.12, 0.26, n=12, tinggi=0.025, tebal=0.02))
    one = one + Zz(flens(0.14, 0.04, 0.03, n_baut=6)).geser(0, 0, 0.17) + Zz(roda_gigi(0.06, 12, 0.05, 0.02)).geser(-0.13, -0.02, 0.17)
    one = one.geser(x - 0.21 * s * (1 if abs(x) != 1.55 else 1), AY + 0.07, -0.02)
    mt = one if mt is None else mt + one
v.tambah("motor_traksi", mt, "biru_mesin", kilap=0.5)
kb = None
for x in AXLES:
    s = 1 if x > 0 else -1
    path = bezier((-1.30, 0.70, 0.20), (-1.30, 0.58, 0.40), (x * 0.6, 0.60, 0.40), (x - 0.21 * s, AY + 0.19, 0.12), 30)
    c_ = sapuan(path, 0.022, 6, rapat=1.0)
    kb = c_ if kb is None else kb + c_
v.tambah("kabel", kb, "oranye", kilap=0.5)

# ---------------- bogie (rangka roda + pegas)
bg = None
for cx in (1.55, -1.55):
    b_ = kotak(1.25, 0.10, 0.06).geser(cx, AY + 0.02, 0.40) + kotak(1.25, 0.10, 0.06).geser(cx, AY + 0.02, -0.40)
    b_ = b_ + kotak(0.10, 0.08, 0.86).geser(cx + 0.21, AY + 0.14, 0) + kotak(0.10, 0.08, 0.86).geser(cx - 0.21, AY + 0.14, 0)
    for dx in (-0.42, 0.0, 0.42):
        for sz in (0.40, -0.40):
            b_ = b_ + sapuan(heliks(0.045, 0.12, 4, 16), 0.012, 5).geser(cx + dx, AY + 0.08, sz)
            b_ = b_ + kotak(0.14, 0.05, 0.10).geser(cx + dx, AY, sz)
    bg = b_ if bg is None else bg + b_
v.tambah("bogie", bg, "hitam", kilap=0.35)

# ---------------- rel + bantalan (bantalan bisa bergeser = kereta melaju)
bant = None
for x in np.arange(-4.2, 4.21, 0.35):
    b_ = kotak(0.16, 0.05, 1.0).geser(x, 0.025, 0)
    bant = b_ if bant is None else bant + b_
v.tambah("bantalan", bant, "kayu", kilap=0.1)
rel = None
for z in (0.30, -0.30):
    r_ = kotak(8.4, 0.03, 0.10).geser(0, 0.065, z) + kotak(8.4, 0.03, 0.035).geser(0, 0.08, z) + kotak(8.4, 0.02, 0.06).geser(0, 0.098, z)
    rel = r_ if rel is None else rel + r_
v.tambah("rel", rel, "baja", kilap=0.9)

# ---------------- radiator + kipas atap
rad = kotak(1.0, 0.16, 0.85).geser(0, 0, 0)
for k in range(14): rad = rad + kotak(0.012, 0.14, 0.80).geser(-0.45 + k * 0.07, 0.01, 0)
v.tambah("radiator", rad, (95, 105, 118), pos=(-1.75, 1.70, 0), kilap=0.6)
def kipas_atap():
    m = cincin(0.27, 0.24, 0.06, 40) + silinder(0.05, 0.05, 16)
    for k in range(5): m = m + kotak(0.20, 0.012, 0.07).putar(rx=20).geser(0.13, 0.0, 0).putar(ry=k * 72)
    return m
v.tambah("kipas1", kipas_atap(), "baja", pos=(-2.0, 1.82, 0), kilap=0.6)
v.tambah("kipas2", kipas_atap(), "baja", pos=(-1.45, 1.82, 0), kilap=0.6)

# ---------------- tangki bahan bakar
tk = kotak(1.6, 0.34, 0.78).geser(0, 0, 0)
for sx in (-0.8, 0.8): tk = tk + Zx(bubut([(0.0, 0), (0.17, 0.0), (0.17, 0.04)], 24)).geser(sx, 0, 0).skala(1, 1, 2.2)
tk = tk + kotak(1.62, 0.03, 0.80).geser(0, 0.10, 0) + kotak(1.62, 0.03, 0.80).geser(0, -0.10, 0)
tk = tk + silinder(0.05, 0.06).putar(rx=90).geser(-0.5, 0.05, 0.42)
v.tambah("tangki", tk, (70, 80, 92), pos=(0, 0.38, 0), kilap=0.4)

# ---------------- badan + kabin
bd = kotak(3.9, 0.92, 0.82).geser(-0.55, 1.15, 0)
for x in np.arange(-2.3, 1.3, 0.55): bd = bd + kotak(0.02, 0.80, 0.84).geser(x, 1.15, 0)          # garis pintu panel
for x in np.arange(-2.2, 1.3, 0.55): bd = bd + kotak(0.30, 0.18, 0.84).geser(x, 1.42, 0)         # kisi panel
bd = bd + sapuan([(-2.45, 0.95, 0.46), (1.35, 0.95, 0.46)], 0.015, 6) + sapuan([(-2.45, 0.95, -0.46), (1.35, 0.95, -0.46)], 0.015, 6)
bd = bd + silinder(0.07, 0.20, 16).geser(0.25, 1.71, 0)                                       # cerobong
kab = kotak(0.95, 1.12, 0.92).geser(1.95, 1.25, 0) + kotak(1.0, 0.06, 0.96).geser(1.95, 1.83, 0)
kab = kab + kotak(0.32, 0.46, 0.82).geser(2.48, 0.98, 0)                                      # hidung depan
for k in range(4): kab = kab + kotak(0.012, 0.40, 0.84).geser(2.40 + k * 0.05, 0.98, 0)
v.tambah("badan", bd, "oranye", kilap=0.35)
v.tambah("kabin", kab, "oranye", kilap=0.35)
jen = kotak(0.02, 0.30, 0.36).geser(2.43, 1.50, 0.22) + kotak(0.02, 0.30, 0.36).geser(2.43, 1.50, -0.22)
jen = jen + kotak(0.50, 0.28, 0.02).geser(1.95, 1.50, 0.465) + kotak(0.50, 0.28, 0.02).geser(1.95, 1.50, -0.465)
v.tambah("jendela", jen, "kaca", kilap=1.0, bening=0.3)
v.tambah("lampu", silinder(0.06, 0.03, 16).putar(rz=90).geser(2.65, 1.08, 0.25) + silinder(0.06, 0.03, 16).putar(rz=90).geser(2.65, 1.08, -0.25),
         (255, 240, 180), kilap=1.0)

# ---------------- poros engkol (terlihat lewat x-ray mesin)
ek = Zx(silinder(0.05, 1.75, 16))
for i in range(8):
    x = -0.70 + i * 0.20; a_ = i * 90
    ek = ek + kotak(0.04, 0.16, 0.10).geser(0, 0.07, 0).putar(rx=a_).geser(x - 0.04, 0, 0) + kotak(0.04, 0.16, 0.10).geser(0, 0.07, 0).putar(rx=a_).geser(x + 0.04, 0, 0)
    ek = ek + Zx(silinder(0.035, 0.10, 12)).geser(0, 0.12, 0).putar(rx=a_).geser(x, 0, 0)
v.tambah("engkol", ek, "baja", pos=(0, 0.83, 0), kilap=0.9)
# ---------------- girboks raksasa (masalah: kalau mesin disambung langsung ke roda)
gb = kotak(1.1, 0.9, 0.7).geser(0, 0, 0)
for k in range(6): gb = gb + baut(0.04, 0.03).putar(rx=90).geser(-0.45 + k * 0.18, 0.40, 0.36)
gb = gb + Zz(roda_gigi(0.38, 30, 0.08, 0.06)).geser(-0.2, 0.05, 0.40) + Zz(roda_gigi(0.22, 18, 0.08, 0.05)).geser(0.33, -0.15, 0.40)
gb = gb + Zz(silinder(0.04, 1.2, 12)).geser(0.33, -0.15, 0)
v.tambah("girboks", gb, (150, 80, 75), pos=(1.0, 0.55, 0), kilap=0.5)
# ---------------- gerbong di belakang ("menarik seluruh kereta")
gr = None
for k in range(2):
    x0 = -5.2 - k * 5.3
    g_ = kotak(5.0, 0.95, 0.9).geser(x0, 1.15, 0) + kotak(5.0, 0.08, 0.95).geser(x0, 0.64, 0)
    for j in range(6): g_ = g_ + kotak(0.45, 0.30, 0.92).geser(x0 - 1.9 + j * 0.76, 1.30, 0)
    for bx in (-1.7, 1.7):
        for ax in (-0.35, 0.35): g_ = g_ + Zz(cincin(0.20, 0.0, 0.06, 20)).geser(x0 + bx + ax, AY, 0.30) + Zz(cincin(0.20, 0.0, 0.06, 20)).geser(x0 + bx + ax, AY, -0.30)
    gr = g_ if gr is None else gr + g_
v.tambah("gerbong", gr, (70, 110, 150), kilap=0.3)
bant2 = None
for x in np.arange(-15.5, -4.2, 0.35):
    b_ = kotak(0.16, 0.05, 1.0).geser(x, 0.025, 0); bant2 = b_ if bant2 is None else bant2 + b_
for z in (0.30, -0.30): bant2 = bant2 + kotak(11.4, 0.06, 0.08).geser(-9.9, 0.075, z)
v.tambah("rel2", bant2, "baja", kilap=0.6)

GANDAR = [f"gandar{i}" for i in range(6)]
BADAN = ("badan", "kabin")

def roda(c, rps=1.0):
    for n in GANDAR: c.pose(n, rot=(0, 0, -360 * rps * c.T))


def piston(c):
    y = 1.05 + 0.10 * math.sin(c.T * 9)
    c.pose("piston1", pos=(0.1, y, 0))
    if math.sin(c.T * 9) > 0.6:
        c.semprot((0.1, 1.26, 0), (0, -0.2, 0), (255, 170, 60), n=40, laju=0.8, sebar=0.35, umur=0.25, ukuran=2, grav=0)

def listrik(c, kuat=1.0):
    for x in AXLES:
        s = 1 if x > 0 else -1
        path = bezier((-1.30, 0.70, 0.20), (-1.30, 0.58, 0.40), (x * 0.6, 0.60, 0.40), (x - 0.21 * s, AY + 0.19, 0.12), 30)
        c.alir(path, (255, 225, 110), n=int(10 * kuat), laju=1.6, ukuran=2, seed=int(abs(x) * 10))
    c.kilau((-1.30, 1.35, 0.2), 5)

def asap(c, n=50):
    c.semprot((0.25, 1.85, 0), (-0.6, 1.0, 0), (175, 182, 195), n=n, laju=0.9, sebar=0.25, umur=1.8, ukuran=5, grav=0.3, seed=21)
    c.semprot((0.25, 1.85, 0), (-0.7, 1.0, 0), (120, 128, 142), n=n, laju=0.8, sebar=0.30, umur=2.0, ukuran=4, grav=0.3, seed=22)
    c.semprot((0.25, 1.85, 0), (-0.5, 1.0, 0), (225, 230, 238), n=n // 2, laju=1.0, sebar=0.20, umur=1.4, ukuran=3, grav=0.3, seed=23)


def engkol_putar(c, rps=1.5):
    c.pose("engkol", rot=(c.T * 360 * rps, 0, 0))

def mesin_hidup(c):
    engkol_putar(c)

def girboks_masalah(c):
    c.warna("girboks", (205, 70, 60))
    if c.p > 0.3: c.label("girboks", "TERLALU BESAR", (216, 69, 63), (0, 0.5, 0))

def melaju(c, kec=2.2):
    roda(c, kec / (2 * math.pi * 0.235))
    c.pose("bantalan", pos=(-((c.T * kec) % 0.35), 0, 0)); c.pose("rel2", pos=(-((c.T * kec) % 0.35), 0, 0))
    for n in ("kipas1", "kipas2"): c.pose(n, rot=(0, c.T * 720, 0))
    engkol_putar(c, 3)
    asap(c)

MOTOR1 = ("titik", (1.40, AY + 0.07, 0), 0.75)
GIGI1 = ("titik", (1.55, AY, 0.17), 0.45)
FLENS = ("titik", (1.97, 0.12, 0.33), 0.40)
LOKO = ["badan", "kabin", "rangka", "bogie"]

v.cerita(
    Langkah("Kalau kamu bakar *solar* | di dalam silinder baja, | ledakannya | mendorong piston ke bawah.",
            Kam((0.1, 1.05, 0), (20, 40), 12, 4.2), baru=["silinder1", "piston1"], tampil=["silinder1", "piston1"],
            fokus=["silinder1", "silinder1", ("titik", (0.1, 1.22, 0), 0.35), "piston1"],
            label={"silinder1": ("SILINDER", EMAS, (0.15, 0.20, 0)), "piston1": ("PISTON", EMAS, (0.14, -0.05, 0))},
            gerak=piston),
    Langkah("Jejerkan enam belas | silinder itu | pada satu poros engkol, | dan jadilah | *mesin diesel*.",
            Kam((0.1, 0.95, 0), (35, 55), 22, 9.0), baru=["engkol", "mesin", "rangka"], muncul={"rangka": 3},
            bangun={"engkol": "susun", "mesin": "susun", "rangka": "sapu"}, lama_bangun=1.8,
            sembunyi=["silinder1", "piston1"], fokus=["mesin", "mesin", "engkol", ["mesin", "rangka"], "mesin"],
            label={"engkol": ("POROS ENGKOL", EMAS, (0.6, 0, 0)), "mesin": ("MESIN V16", EMAS, (0.3, 0.45, 0.2))},
            gerak=lambda c: (engkol_putar(c), c.tembus("mesin", kadar=0.8) if c.v.frasa and 2 <= _fi(c) <= 2 else None),
            dengung=True),
    Langkah("Tapi kalau langsung | disambung ke roda, | butuh *girboks* | raksasa.",
            Kam((0.5, 0.8, 0), (55, 70), 14, 9.0), baru=["girboks"], muncul={"girboks": 1}, bangun="sapu",
            fokus=["mesin", "girboks", "girboks", ["mesin", "girboks"]], zoom=1.1,
            gerak=lambda c: (engkol_putar(c), girboks_masalah(c)), dengung=True),
    Langkah("Jadi biarkan mesin | memutar generator. | Itulah | *alternator* utama.",
            Kam((-0.7, 1.0, 0), (60, 40), 18, 7.5), baru=["alternator"], muncul={"alternator": 1}, bangun="susun",
            sembunyi=["girboks"], fokus=["mesin", "alternator", "alternator", "alternator"],
            label={"alternator": ("ALTERNATOR", EMAS, (0, 0.35, 0.1))},
            gerak=lambda c: (engkol_putar(c), c.tanda_putar((-1.30, 0.98, 0), 0.45, (1, 0, 0), 1.2), c.kilau((-1.30, 1.35, 0.2), 5)), dengung=True),
    Langkah("Listriknya mengalir | lewat *kabel* tebal | ke motor | di setiap gandar.",
            Kam((0, 0.7, 0), (30, 15), 24, 18.0), baru=["kabel", "motor_traksi"] + GANDAR, muncul={"motor_traksi": 2, **{g: 3 for g in GANDAR}},
            bangun={"kabel": "tumbuh", "motor_traksi": "susun", **{g: "sapu" for g in GANDAR}}, lama_bangun=1.2,
            fokus=["alternator", "kabel", "motor_traksi", GANDAR],
            label={"kabel": ("KABEL DAYA", EMAS, (0.2, 0.6, 0.4)), "motor_traksi": ("MOTOR TRAKSI", EMAS, (1.34, AY + 0.20, 0))},
            gerak=lambda c: (engkol_putar(c), listrik(c)), dengung=True),
    Langkah("Tiap *motor traksi* | memutar rodanya | lewat roda gigi kecil.",
            Kam((1.55, 0.45, 0.2), (40, 60), 14, 6.0), baru=["bogie"], muncul={"bogie": 1}, bangun="sapu",
            fokus=[MOTOR1, "gandar1", GIGI1], label={"bogie": ("BOGIE", EMAS, (1.55, AY + 0.1, 0.40))},
            gerak=lambda c: (roda(c, 0.6), listrik(c, 0.6), c.sorot("gandar1"),
                             c.tembus("gandar0", "gandar1", "gandar2", "bogie", kadar=0.75) if _fi(c) == 0 else None,
                             c.tanda_putar((1.55, AY, 0.32), 0.32, (0, 0, 1), 1.0), c.label("gandar1", "RODA GIGI", EMAS, (0, 0.05, 0.17))), dengung=True),
    Langkah("Roda baja | berpinggiran *flens* | tetap terkunci | di atas rel.",
            Kam((1.4, 0.35, 0.3), (60, 80), 10, 6.8), baru=["bantalan", "rel"], muncul={"bantalan": 2, "rel": 2}, bangun="susun", lama_bangun=1.0,
            fokus=["gandar0", FLENS, ["gandar0", "gandar1", "gandar2"], ("titik", (1.5, 0.08, 0.3), 1.0)],
            label={"rel": ("REL", EMAS, (1.0, 0.10, 0.30))}, zoom=1.0,
            gerak=lambda c: (roda(c, 0.4), c.label("gandar0", "FLENS", EMAS, (0, -0.18, 0.33)))),
    Langkah("Mesinnya panas, | jadi pasang *radiator* | dan kipas besar | di atap.",
            Kam((-1.6, 1.4, 0), (-35, -15), 30, 8.2), baru=["radiator", "kipas1", "kipas2"], muncul={"radiator": 1, "kipas1": 2, "kipas2": 2},
            bangun="susun", fokus=["mesin", "radiator", ["kipas1", "kipas2"], ["radiator", "mesin"]],
            label={"radiator": ("RADIATOR", EMAS, (0, 0.1, 0.4)), "kipas1": ("KIPAS", EMAS, (0, 0.05, 0))},
            gerak=lambda c: (engkol_putar(c), [c.pose(n, rot=(0, c.T * 720, 0)) for n in ("kipas1", "kipas2")],
                             c.warna("mesin", (215, 105, 70)), [c.gelombang_panas((x, 1.42, 0)) for x in (-0.4, 0.1, 0.6)],
                             c.angin((-2.0, 1.86, 0), (0, 1, 0), n=20, laju=1.6, sebar=0.2), c.angin((-1.45, 1.86, 0), (0, 1, 0), n=20, laju=1.6, sebar=0.2, seed=7)),
            dengung=True),
    Langkah("Gantung *tangki solar* | di bawahnya,", Kam((0, 0.6, 0), (20, 5), 10, 9.6), baru=["tangki"], bangun="sapu",
            fokus=["tangki", ["tangki", "rangka"]], label={"tangki": ("TANGKI SOLAR", EMAS, (0.3, 0.15, 0.4))}),
    Langkah("bungkus semuanya | dengan *badan baja*, | lalu pasang kabin | di depan.",
            Kam((0.1, 0.95, 0), (55, 35), 16, 19.0), baru=["badan", "kabin", "jendela", "lampu"], muncul={"kabin": 2, "jendela": 2, "lampu": 3},
            bangun={"badan": "sapu", "kabin": "sapu", "jendela": "susun", "lampu": "susun"}, lama_bangun=1.4,
            fokus=[["rangka", "mesin"], "badan", "kabin", ["kabin", "lampu"]], label={"badan": ("BADAN BAJA", EMAS, (-0.5, 0.95, 0.42)), "kabin": ("KABIN", EMAS, (1.95, 1.85, 0))}),
    Langkah("Buka gasnya, | dan ribuan | *tenaga kuda* | menarik seluruh kereta.",
            Kam((0.2, 0.9, 0), (25, 10), 12, 17.5), baru=["gerbong", "rel2"], muncul={"gerbong": 3, "rel2": 3}, bangun="sapu", lama_bangun=0.9,
            fokus=[("titik", (2.0, 1.3, 0), 1.6), "mesin", ["gandar0", "gandar1", "gandar2"], None], dengung=True,
            gerak=lambda c: (melaju(c), c.tembus("badan", "kabin", "tangki", kadar=0.8) if _fi(c) in (1, 2) else None,
                             listrik(c), c.warna("lampu", (255, 255, 220)),
                             c.label("mesin", "3.000+ HP", (216, 69, 63), (0.3, 0.5, 0)) if _fi(c) >= 1 else None)),
    Langkah("Selamat! | Kamu baru saja membuat | *lokomotif diesel-elektrik*!",
            Kam((-2.0, 0.9, 0), (40, 25), (14, 18), 24.0), selamat=True, dengung=True,
            gerak=lambda c: (melaju(c), c.kilau((2.66, 1.08, 0.25), 7), c.kilau((-0.8, 1.9, 0.3), 5, 2.0), c.kilau((1.2, 1.7, -0.3), 5, 4.0))),
)

def _fi(c):
    """indeks frasa yang sedang diucapkan di langkah ini"""
    fs = [m for m, l, _ in c.v.frasa if l == c.li]
    return max([0] + [k for k, m in enumerate(fs) if m <= c.T + 1e-6])

if __name__ == "__main__":
    utama(v)
