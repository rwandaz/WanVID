"""Template ringkas adegan wanvid2 — salin ke folder kerja sebagai adegan.py."""
import sys, math
import numpy as np

sys.path.insert(0, "/home/rwanda/.gemini/config/skills/wanvid2/scripts")
from rakit import *

v = Video("NAMA BENDA", tema="studio", bahasa="id")
v.judul_thumb = "Rakit *NAMA BENDA*|dari nol!"
v.chip_thumb = ("Cara kerja nama benda", "simpel!")
# v.stempel_thumb = ("95%", "fakta singkat")  # opsional; angka wajib ada di naskah

# ---------------------------------------------------------------- komponen 3D (pakai helper siap pakai)
# Contoh:
# v.tambah("badan", rumah_silinder(0.55, 1.0, sirip=8, baut=6), "baja", pos=(0, 0.7, 0), kilap=0.7)
# v.tambah("modul", kotak_halus(1.0, 0.4, 0.7), "biru_mesin", pos=(0, 0.6, 0), kilap=0.45)

def _fi(c):
    fs = [m for m, l, _ in c.v.frasa if l == c.li]
    return max([0] + [k for k, m in enumerate(fs) if m <= c.T + 1e-6])

# ---------------------------------------------------------------- cerita (10–13 langkah, isi >= 40 dtk)
v.cerita(
    Langkah("Kalau kamu ... | *komponen awal* ... | kamu sudah membuat ... .",
            Kam((0, 0.6, 0), (28, 42), 18, 6.2), baru=["modul"], sendiri=1,
            fokus=["modul", None, None],
            label={"modul": ("KOMPONEN", EMAS, (0, 0.3, 0.3))}),
    Langkah("Tapi ... | masalah *...* .",
            Kam((0, 0.6, 0), (35, 50), 18, 6.4),
            fokus=["modul", None]),
    Langkah("Jadi pasang *...* | di ... .",
            Kam((0, 0.7, 0), (25, 45), 20, 6.6), baru=[],
            fokus=[None, None]),
    Langkah("Selamat! | Kamu baru saja membuat | *NAMA BENDA*!",
            Kam((0, 0.65, 0), (34, 20), (16, 20), 7.2), selamat=True),
)

if __name__ == "__main__":
    utama(v)
