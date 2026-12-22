"""Template ringkas adegan wanvid4 — portabel, preset kamera, rotor blur, mode --draft, multi-lokasi, outro WanDrone."""
import os, sys, math
import numpy as np

# Deteksi otomatis folder scripts wanvid4 (Antigravity, Claude Code, atau WANVID4_DIR)
_CANDS = [
    os.environ.get("WANVID4_DIR", ""),
    os.path.expanduser("~/.gemini/config/skills/wanvid4/scripts"),
    os.path.expanduser("~/.claude/skills/wanvid4/scripts"),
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
from kamera_presets import orbit_halus, dolly_in, drone_follow, wide_reveal, focus_detail

v = Video("NAMA BENDA", tema="bengkel", bahasa="id")
v.judul_thumb = "Rakit *NAMA BENDA*|dari nol!"
v.chip_thumb = ("Cara kerja nama benda", "simpel!")
v.transisi = 1.35

# ---------------------------------------------------------------- contoh cepat (hemat token)
# meja = buat_meja_bengkel(v)
# drone = buat_drone_lipat(v, pos=(0, 0.72, 0))
# tutup = buat_tutup_gimbal(v)
# rc = buat_smart_controller(v, pos=(1.05, 0.42, 1.65))

# ---------------------------------------------------------------- cerita multi-lokasi (10–13 langkah, isi >= 40 dtk)
v.cerita(
    Langkah("Kalau kamu ... | *komponen awal* ... | kamu sudah membuat ... .",
            orbit_halus((0, 0.68, 0), 22, 38, jarak=9.4),
            tema="bengkel", baru=[], sendiri=1, fokus=[None, None, None]),
    Langkah("Tapi ... | masalah *...* .",
            dolly_in((0, 0.56, 0.55), 28, jarak_a=9.6, jarak_b=7.2),
            tema="bengkel", fokus=[None, None]),
    Langkah("Saat terbang ... | *bebas* di udara.",
            drone_follow((0, 1.12, 0), 24, 14, jarak=13.8),
            tema="alam", fokus=[None, None]),
    Langkah("Selamat! | Kamu baru saja membuat | *NAMA BENDA*!",
            wide_reveal((0, 1.05, 0), 28, 16),
            tema="sungai", selamat=True),
)

if __name__ == "__main__":
    utama(v)
