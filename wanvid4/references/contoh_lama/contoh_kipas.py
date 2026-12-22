"""build: "Congratulations! You've just built an electric fan!" """
import sys, math
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from rakit import *

v = Video("electric fan", tema="grid", bahasa="en")
HY = 1.9            # tinggi pusat kepala kipas
Z = lambda m: m.putar(rx=90)   # sumbu Y mesh -> sumbu Z (menghadap depan)

# --- elektromagnet: inti besi bergigi + 4 kumparan tembaga
inti = Z(cincin(0.45, 0.31, 0.30, seg=72))
kump = None
for a in (0, 90, 180, 270):
    gigi = kotak(0.07, 0.12, 0.22).geser(0, 0.26, 0).putar(rz=a)
    lil = sapuan(heliks(0.055, 0.10, 6, 20), 0.016, 6).geser(0, 0.205, 0).putar(rz=a)
    inti = inti + gigi
    kump = lil if kump is None else kump + lil
v.tambah("inti", inti, "besi", pos=(0, HY, 0), kilap=0.5)
v.tambah("kumparan", kump, "tembaga", pos=(0, HY, 0), kilap=0.8)
# --- rotor magnet (dua kutub) + poros
v.tambah("magnet_n", kotak(0.26, 0.13, 0.26).geser(0, 0.065, 0), "merah", pos=(0, HY, 0), kilap=0.3)
v.tambah("magnet_s", kotak(0.26, 0.13, 0.26).geser(0, -0.065, 0), "biru", pos=(0, HY, 0), kilap=0.3)
v.tambah("poros", Z(silinder(0.035, 1.25, 16)).geser(0, 0, 0.25), "baja", pos=(0, HY, 0), kilap=1.0)
# --- rumah motor (tertutup di belakang)
v.tambah("rumah", Z(bubut([(0.0, -0.42), (0.40, -0.40), (0.50, -0.25), (0.52, 0.12), (0.47, 0.20), (0.12, 0.22)], 48)),
         "biru_mesin", pos=(0, HY, 0), kilap=0.4)
# --- baling-baling: hub + 3 bilah miring
bil = None
for a in (0, 120, 240):
    b = kotak(0.30, 0.62, 0.025).putar(ry=28).geser(0, 0.42, 0).putar(rz=a)
    bil = b if bil is None else bil + b
v.tambah("hub", Z(silinder(0.13, 0.12, 32)), "putih", pos=(0, HY, 0.62), kilap=0.5)
v.tambah("bilah", bil, "air", pos=(0, HY, 0.62), kilap=0.6)
# --- pelindung kawat: cincin depan/belakang + jari-jari
kaw = Z(torus(0.92, 0.018)).geser(0, 0, 0.62) + Z(torus(0.92, 0.018)).geser(0, 0, 0.30)
for r in (0.35, 0.65): kaw = kaw + Z(torus(r, 0.012, 40)).geser(0, 0, 0.80)
for a in range(0, 360, 30):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    kaw = kaw + sapuan(bezier((0.12 * ca, 0.12 * sa, 0.82), (0.6 * ca, 0.6 * sa, 0.84), (0.92 * ca, 0.92 * sa, 0.75), (0.92 * ca, 0.92 * sa, 0.62)), 0.010, 5)
    kaw = kaw + sapuan([(0.92 * ca, 0.92 * sa, 0.62), (0.92 * ca, 0.92 * sa, 0.30)], 0.010, 5)
v.tambah("pelindung", kaw, "baja", pos=(0, HY, 0), kilap=0.9)
# --- tiang + alas + kenop
v.tambah("tiang", gabung(silinder(0.055, 1.45, 20).geser(0, 0.78, 0), kotak(0.16, 0.30, 0.22).geser(0, 1.52, -0.05)),
         "hitam", pos=(0, 0, -0.05), kilap=0.4)
v.tambah("alas", bubut([(0.62, 0.0), (0.60, 0.08), (0.45, 0.14), (0.10, 0.16)], 48), "hitam", pos=(0, 0, -0.05), kilap=0.4)
v.tambah("kenop", gabung(silinder(0.09, 0.08, 24), kotak(0.03, 0.06, 0.12).geser(0, 0.05, 0.03)), "putih", pos=(0, 0.18, 0.32), kilap=0.4)

PUTAR = ["magnet_n", "magnet_s", "poros", "hub", "bilah"]

def putar(c, rps=1.5, mulai=0.0):
    ang = 360 * rps * max(0.0, c.T - mulai)
    for n in PUTAR: c.pose(n, rot=(0, 0, ang))

def arus(c):
    c.warna("kumparan", (255, 170, 70))
    for a in (45, 135, 225, 315):
        r = 0.38; c.kilau((r * math.cos(math.radians(a)), HY + r * math.sin(math.radians(a)), 0.2), 5, a)

def angin(c, kuat=1.0, n=60):
    c.semprot((0, HY, 0.75), (0, 0, 1), (200, 235, 255), n=int(n * kuat), laju=2.2 * kuat, sebar=0.32, umur=1.0, ukuran=2, grav=0)

L = [
    Langkah("If you wrap | copper wire | around an iron core | and pass a current | through it, | you've made | an electromagnet.",
            kam=Kam((0, HY, 0), (20, 32), 14, (6.2, 5.6)), baru=["inti", "kumparan"], label={"kumparan": ("COIL", EMAS, (0.2, 0.25, 0.1))},
            gerak=lambda c: arus(c) if c.p > 0.55 else None),
    Langkah("Put a magnet | on a shaft | inside the ring,", Kam((0, HY, 0), (36, 28), 16, (5.6, 5.2)),
            baru=["magnet_n", "magnet_s", "poros"], masuk="depan", label={"magnet_n": ("MAGNET", EMAS, (0, 0.1, 0.1))}),
    Langkah("and the magnet | starts to spin. | That's your motor.", dengung=True, kam=Kam((0, HY, 0), (28, 40), 18, (5.4, 6.0)),
            gerak=lambda c: (arus(c), putar(c, 1.2 * min(1, c.t / 1.5) + 0.2, 0)), label={"poros": ("SHAFT", EMAS, (0, 0, 0.8))}),
    Langkah("Close it up | in a metal housing.", dengung=True, kam=Kam((0, HY, 0), (-30, -40), 14, (6.0, 5.6)),
            baru=["rumah"], masuk="kiri", label={"rumah": ("HOUSING", EMAS, (-0.3, 0.45, -0.2))}, gerak=putar),
    Langkah("But a bare shaft | barely moves | any air.", dengung=True, kam=Kam((0, HY, 0.4), (30, 20), 20, (4.6, 4.2)),
            gerak=lambda c: (putar(c), c.semprot((0, HY, 0.88), (0, 0, 1), (200, 235, 255), n=8, laju=0.6, sebar=0.4, umur=1.0))),
    Langkah("So attach | three angled blades | to the front.", kam=Kam((0, HY, 0.3), (40, 25), 16, (6.4, 6.0)),
            baru=["hub", "bilah"], masuk="depan", label={"bilah": ("BLADES", EMAS, (0.35, 0.5, 0))}),
    Langkah("As they spin, | each blade | pushes the air | forward.", dengung=True, kam=Kam((0, HY, 0.3), (60, 75), 10, (6.4, 7.2)),
            gerak=lambda c: (putar(c, 2.5), angin(c))),
    Langkah("But those blades | spin so fast | they could hurt | a finger.", dengung=True, kam=Kam((0, HY, 0.3), (10, 0), 8, (5.6, 5.2)),
            gerak=lambda c: (putar(c, 2.5), c.sorot("bilah"), c.label("bilah", "DANGER", (216, 69, 63), (0.35, 0.5, 0)))),
    Langkah("So wrap them | in a wire cage.", dengung=True, kam=Kam((0, HY, 0.3), (30, 38), 14, (6.4, 6.0)),
            baru=["pelindung"], masuk="depan", label={"pelindung": ("GUARD", EMAS, (0.65, 0.65, 0.62))}, gerak=lambda c: putar(c, 2.5)),
    Langkah("A fan works best | at face height, | so mount it | on a tall pole | with a heavy base.", dengung=True,
            kam=Kam((0, 1.1, 0), (35, 25), 14, (10.0, 11.0)), baru=["tiang", "alas"], masuk="atas",
            label={"tiang": ("STAND", EMAS, (0, 0.9, 0))}, gerak=lambda c: putar(c, 2.5)),
    Langkah("Add a dial | with three speeds.", dengung=True, kam=Kam((0, 0.3, 0.2), (20, 30), 30, (3.4, 3.0)),
            baru=["kenop"], masuk="skala", label={"kenop": ("SPEED", (216, 69, 63), (0, 0.04, 0))}, gerak=lambda c: putar(c, 2.5)),
    Langkah("Turn it up, | and a cool breeze | blows across the room.", dengung=True, kam=Kam((0, 1.3, 0), (20, 50), 8, (9.0, 10.0)),
            gerak=lambda c: (c.pose("kenop", rot=(0, -float(c.antar(0, 120, 0, 0.3)), 0)), putar(c, 2.5 + 2 * float(c.antar(0, 1, 0, 0.3))), angin(c, 1.4, 90))),
    Langkah("Congratulations! | You've just built | an electric fan!", dengung=True, kam=Kam((0, 1.2, 0), (-30, 25), (14, 20), (11.0, 10.4)),
            selamat=True, gerak=lambda c: (putar(c, 4), angin(c, 1.3, 80))),
]
# rotor tetap berputar di langkah-langkah yang tidak memanggil putar()
v.cerita(*L)

if __name__ == "__main__":
    utama(v)
