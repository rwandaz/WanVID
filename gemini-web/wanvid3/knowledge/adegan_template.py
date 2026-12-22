"""Template ringkas adegan wanvid3 — multi-lokasi, bentuk lengkung halus, efek cahaya parallax, outro WanDrone."""
import sys, math
import numpy as np

sys.path.insert(0, "/home/rwanda/.gemini/config/skills/wanvid3/scripts")
from rakit import *
from komponen_halus import (
    ease_halus, ease_out_kubik, ease_back_halus,
    bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
    tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
)

# Tema awal (bisa diganti per Langkah lewat Langkah(..., tema="alam|kota|sungai|bengkel|teknologi|siang|studio"))
v = Video("NAMA BENDA", tema="bengkel", bahasa="id")
v.judul_thumb = "Rakit *NAMA BENDA*|dari nol!"
v.chip_thumb = ("Cara kerja nama benda", "simpel!")
v.transisi = 1.35

# ---------------------------------------------------------------- alas & properti lingkungan (tidak mengambang)
# v.tambah("alas_meja", kotak_halus(7.8, 0.14, 7.2), "besi", pos=(0, -0.07, 0), kilap=0.14)
# v.tambah("pohon_l", pohon_halus(2.2), "hijau_tua", pos=(-3.2, 0, -2.5), kilap=0.05)

# ---------------------------------------------------------------- komponen 3D utama (utamakan bentuk lengkung halus!)
# v.tambah("badan", bodi_aerodinamis(1.1, 0.42, 1.6), "baja", pos=(0, 0.72, 0), kilap=0.45)

# ---------------------------------------------------------------- cerita multi-lokasi (10–13 langkah, isi >= 40 dtk)
v.cerita(
    Langkah("Kalau kamu ... | *komponen awal* ... | kamu sudah membuat ... .",
            Kam((0, 0.65, 0), (26, 38), 18, 7.8, fov=32),
            tema="bengkel", baru=[], sendiri=1, fokus=[None, None, None]),
    Langkah("Tapi ... | masalah *...* .",
            Kam((0, 0.72, 0), (34, 22), 16, 8.2, fov=32),
            tema="alam", fokus=[None, None]),
    Langkah("Jadi ... | *solusi* ... .",
            Kam((0, 0.75, 0), (22, 36), 18, 8.6, fov=32),
            tema="teknologi", fokus=[None, None]),
    Langkah("Selamat! | Kamu baru saja membuat | *NAMA BENDA*!",
            Kam((0, 0.80, 0), (30, 14), (16, 20), 9.0, fov=32),
            tema="sungai", selamat=True),
)

if __name__ == "__main__":
    utama(v)
