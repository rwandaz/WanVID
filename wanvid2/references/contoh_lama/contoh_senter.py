"""Contoh adegan build: "Congratulations! You've just built a flashlight!"
Jalankan:  python3 contoh_senter.py naskah | waktu | stills | render senter.mp4 [--vo vo.mp3]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rakit import *

v = Video("flashlight", tema="studio", bahasa="en")

# ---- bagian (sumbu senter = sumbu X, berbaring di atas lantai y=0)
sel = gabung(silinder(0.26, 0.74).putar(rz=90), silinder(0.27, 0.08).putar(rz=90).geser(-0.30))
v.tambah("baterai1", sel, "hitam", pos=(-1.05, 0.42, 0), kilap=0.4)
v.tambah("baterai2", sel, "hitam", pos=(-0.30, 0.42, 0), kilap=0.4)
v.tambah("pita", gabung(silinder(0.265, 0.18).putar(rz=90).geser(-0.95), silinder(0.265, 0.18).putar(rz=90).geser(-0.20)),
         "emas", pos=(0, 0.42, 0), kilap=0.6)
v.tambah("kutub", silinder(0.09, 0.07).putar(rz=90), "baja", pos=(0.10, 0.42, 0), kilap=0.8)
kawat = sapuan(bezier((0.12, 0.42, 0.0), (0.3, 0.42, 0.25), (0.45, 0.30, 0.25), (0.55, 0.42, 0.0)), 0.025, 8)
v.tambah("kawat", kawat, "tembaga", kilap=0.7)
v.tambah("bohlam", gabung(bola(0.16).geser(0.78), silinder(0.11, 0.18).putar(rz=90).geser(0.58)), "kaca",
         pos=(0, 0.42, 0), kilap=0.9)
v.tambah("reflektor", bubut([(0.12, 0.0), (0.22, 0.12), (0.36, 0.30), (0.40, 0.36)], 40, tutup=False).putar(rz=-90),
         "baja", pos=(0.62, 0.42, 0), kilap=1.0)
v.tambah("tabung", cincin(0.43, 0.39, 2.25, seg=64).putar(rz=90), "merah", pos=(-0.18, 0.42, 0), kilap=0.3)
v.tambah("lensa", gabung(cincin(0.47, 0.40, 0.12, seg=64), silinder(0.40, 0.03, 40)).putar(rz=90), "kaca",
         pos=(1.00, 0.42, 0), kilap=1.0)
v.tambah("saklar", gabung(kotak(0.34, 0.08, 0.22), kotak(0.14, 0.10, 0.14).geser(0.04, 0.07)), "hitam",
         pos=(-0.55, 0.86, 0), kilap=0.3)

BOHLAM = (0.78, 0.42, 0.0)

def nyala(c, kuat=1.0):
    c.warna("bohlam", (255, 236, 150))
    c.kilau((0.78, 0.68, 0.0), 6); c.kilau((0.98, 0.50, 0.15), 5, 2.0); c.kilau((0.62, 0.66, -0.1), 4, 4.0)

def sebar(c):
    nyala(c)
    c.semprot(BOHLAM, (0, 0, 0), (255, 228, 120), n=60, laju=1.4, sebar=0.9, umur=0.9, ukuran=2, grav=0)

def pantul(c):
    nyala(c)
    c.semprot(BOHLAM, (1.0, 0, 0), (255, 228, 120), n=70, laju=2.6, sebar=0.10, umur=0.8, ukuran=2, grav=0, seed=3)
    c.busur((0.70, 0.42, 0), 0.5, (1, 0, 0), 0, 360, putar=c.T * 60)

def mati(c):
    c.warna("bohlam", PAL["kaca"])

def selalu_nyala(c):
    nyala(c); c.label("bohlam", "ALWAYS ON", (216, 69, 63), (0.78, 0.2, 0))

def saklar(c):
    q = float(c.antar(0, 1, 0.35, 0.6))
    c.pose("saklar", pos=(-0.55 + 0.12 * q, 0.86, 0), tetap=True)
    if q > 0.99: c.semprot((1.02, 0.42, 0), (1.0, 0, 0), (255, 228, 120), n=50, laju=2.2, sebar=0.08, umur=0.8, ukuran=2, grav=0)

def selamat(c):
    nyala(c)
    c.semprot((1.02, 0.42, 0), (1.0, 0, 0), (255, 228, 120), n=60, laju=2.6, sebar=0.08, umur=0.8, ukuran=2, grav=0)

v.cerita(
    Langkah("If you take | two batteries | and stack them | end to end, | you've got | a power source.",
            Kam((-0.7, 0.42, 0), (-40, -28), 22, (8.4, 7.6)),
            baru=["baterai1", "baterai2", "pita", "kutub"], label={"baterai2": "BATTERY"}),
    Langkah("The bump on top | is the positive terminal.", Kam((-0.3, 0.42, 0), (-18, -10), 24, (6.0, 5.6)),
            sorot=["kutub"], gerak=lambda c: (c.kilau((0.14, 0.62, 0), 6), c.label("kutub", "+ TERMINAL"))),
    Langkah("Bend a copper wire | from that terminal | to a tiny bulb,", Kam((0.2, 0.42, 0), (-8, 4), 24, (7.0, 6.4)),
            baru=["kawat", "bohlam"], masuk="kanan", label={"bohlam": ("BULB", EMAS, (0.78, 0.2, 0))}),
    Langkah("and the bulb | lights up!", Kam((0.5, 0.42, 0), (14, 20), 16, (5.0, 4.6)), gerak=nyala, sorot=["kawat"], sfx=[(0.6, "sfx_shimmer.mp3", 0.6)]),
    Langkah("But the light | spreads out | in every direction, | so most of it | is wasted.",
            Kam((0.5, 0.42, 0), (20, 34), 18, (5.0, 6.2)), gerak=sebar),
    Langkah("So put a curved | mirror cup | behind the bulb.", Kam((0.5, 0.42, 0), (50, 40), 20, (5.8, 5.2)),
            baru=["reflektor"], masuk="kanan", label={"reflektor": ("REFLECTOR", EMAS, (0.2, 0.35, 0))}, gerak=nyala),
    Langkah("It bounces the light | forward | into one bright beam.", Kam((0.9, 0.42, 0), (36, 24), 12, (7.0, 7.8)), gerak=pantul),
    Langkah("Now slide everything | inside a tube | to hold it together,", Kam((-0.2, 0.42, 0), (-28, -36), 22, (8.4, 8.0)),
            baru=["tabung"], masuk="kiri", label={"tabung": ("TUBE", EMAS, (-0.6, 0.43, 0))}, gerak=nyala),
    Langkah("and cap the front | with a clear lens.", Kam((0.6, 0.42, 0), (40, 50), 16, (5.6, 5.0)),
            baru=["lensa"], masuk="kanan", label={"lensa": ("LENS", EMAS, (0, 0.45, 0))}, gerak=nyala),
    Langkah("But the bulb | is always on, | draining the batteries.", Kam((0.2, 0.5, 0), (10, -6), 26, (6.8, 7.4)),
            gerak=selalu_nyala, tampil=["baterai1", "baterai2", "pita", "kutub", "kawat", "bohlam", "reflektor"]),
    Langkah("So add a switch | that breaks the circuit.", Kam((-0.4, 0.6, 0), (-20, -10), 34, (7.4, 6.8)),
            baru=["saklar"], label={"saklar": "SWITCH"}, gerak=mati),
    Langkah("Slide it forward, | and the light | comes on.", Kam((0.0, 0.5, 0), (-10, 10), 26, (7.6, 7.2)), gerak=saklar),
    Langkah("Congratulations! | You've just built | a flashlight!", Kam((-0.2, 0.15, 0), (-30, 20), (20, 26), (11.0, 10.4)),
            selamat=True, gerak=selamat),
)

if __name__ == "__main__":
    utama(v)
