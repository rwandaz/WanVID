"""Template ringkas adegan wanvid3 — portabel (Antigravity / Claude / WANVID3_DIR), multi-lokasi, bentuk halus, outro WanDrone."""
import os, sys, math
import numpy as np

# Deteksi otomatis folder scripts wanvid3 (jalan di Antigravity, Claude Code, maupun komputer lain)
_CANDS = [
    os.environ.get("WANVID3_DIR", ""),
    os.path.expanduser("~/.gemini/config/skills/wanvid3/scripts"),
    os.path.expanduser("~/.claude/skills/wanvid3/scripts"),
]
_SK_DIR = next((p for p in _CANDS if p and os.path.isdir(p)), "")
if _SK_DIR and _SK_DIR not in sys.path:
    sys.path.insert(0, _SK_DIR)

from rakit import *
from komponen_halus import (
    ease_halus, ease_out_kubik, ease_back_halus,
    bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
    tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
)
from aset_drone import (
    buat_drone_lipat, pose_drone_lipat, nav_denyut,
    buat_tutup_gimbal, buat_smart_controller, buat_landing_pad,
    buat_tas_drone, buat_meja_bengkel, buat_alam_outdoor,
)

# Tema awal (bisa diganti per Langkah lewat Langkah(..., tema="alam|kota|sungai|bengkel|teknologi|siang|studio|grid"))
v = Video("NAMA BENDA", tema="bengkel", bahasa="id")
v.judul_thumb = "Rakit *NAMA BENDA*|dari nol!"
v.chip_thumb = ("Cara kerja nama benda", "simpel!")
v.transisi = 1.35

# ---------------------------------------------------------------- contoh cepat (hemat token)
# meja = buat_meja_bengkel(v)
# drone = buat_drone_lipat(v, pos=(0, 0.72, 0))
# rc = buat_smart_controller(v, pos=(1.05, 0.42, 1.65))

# ---------------------------------------------------------------- cerita multi-lokasi (10–13 langkah, isi >= 40 dtk)
v.cerita(
    Langkah("Kalau kamu ... | *komponen awal* ... | kamu sudah membuat ... .",
            Kam((0, 0.68, 0), (26, 36), 18, 9.2, fov=32),
            tema="bengkel", baru=[], sendiri=1, fokus=[None, None, None]),
    Langkah("Tapi ... | masalah *...* .",
            Kam((0, 0.76, 0), (32, 20), 16, 10.6, fov=32),
            tema="alam", fokus=[None, None]),
    Langkah("Jadi ... | *solusi* ... .",
            Kam((0, 0.78, 0), (20, 32), 18, 11.2, fov=32),
            tema="teknologi", fokus=[None, None]),
    Langkah("Selamat! | Kamu baru saja membuat | *NAMA BENDA*!",
            Kam((0, 1.05, 0), (28, 14), (16, 20), 13.8, fov=32),
            tema="sungai", selamat=True),
)

if __name__ == "__main__":
    utama(v)
