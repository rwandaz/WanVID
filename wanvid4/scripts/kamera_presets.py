"""kamera_presets.py — Preset kamera halus & deterministik untuk wanvid4 (hemat token, bebas sudut buruk).

Pemakaian di adegan.py:
    from kamera_presets import orbit_halus, dolly_in, drone_follow, wide_reveal, focus_detail
"""
from rakit import Kam


def orbit_halus(target=(0, 0.72, 0), yaw_a=22, yaw_b=40, pitch=18, jarak=9.8, fov=32):
    """Orbit tenang untuk pengenalan objek tanpa lompatan sudut."""
    return Kam(target, (yaw_a, yaw_b), pitch, jarak, fov=fov)


def dolly_in(target=(0, 0.56, 0.55), yaw=28, pitch=16, jarak_a=9.6, jarak_b=7.2, fov=32):
    """Dorong masuk perlahan untuk menyorot detail komponen."""
    return Kam(target, (yaw - 3, yaw + 3), pitch, (jarak_a, jarak_b), fov=fov)


def drone_follow(target=(0, 1.12, 0), yaw_a=24, yaw_b=14, pitch=16, jarak=13.8, fov=32):
    """Wide shot aman saat drone terbang — seluruh bentang baling-baling masuk utuh di frame."""
    return Kam(target, (yaw_a, yaw_b), pitch, jarak, fov=fov)


def wide_reveal(target=(0, 0.96, 0), yaw_a=28, yaw_b=16, pitch=(16, 22), jarak=(12.2, 14.2), fov=32):
    """Pull-back lega untuk penutup / Selamat! atau pengungkapan multi-lokasi."""
    return Kam(target, (yaw_a, yaw_b), pitch, jarak, fov=fov)


def focus_detail(target=(0, 0.48, 0.72), yaw=18, pitch=14, jarak=6.8, fov=32):
    """Close-up stabil untuk pemeriksaan detail kecil (gimbal, lensa, klip pengunci)."""
    return Kam(target, (yaw - 2, yaw + 2), pitch, jarak, fov=fov)
