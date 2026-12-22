"""aset_drone.py — Pustaka model drone & properti siap pakai untuk wanvid3 (hemat token & 100% konsisten).

Pemakaian di adegan.py:
    from aset_drone import (
        buat_drone_lipat, pose_drone_lipat, nav_denyut,
        buat_tutup_gimbal, buat_smart_controller, buat_landing_pad,
        buat_tas_drone, buat_meja_bengkel, buat_alam_outdoor,
    )
"""
import math
import numpy as np
from rakit import Mesh, bubut, kotak_halus, silinder, cincin, kapsul, rumah_silinder
from komponen_halus import ease_halus, tas_empuk, pohon_halus, bukit_kecil


ARM_SPECS = {
    "fl": {"piv": (-0.42, 0.04, 0.44), "len": 1.12, "ang_open": 30, "ang_fold": -90, "rx_fold": 0, "y_fold": 0.04, "x_fold": -0.42, "leg": True},
    "fr": {"piv": (0.42, 0.04, 0.44), "len": 1.12, "ang_open": -30, "ang_fold": 90, "rx_fold": 0, "y_fold": 0.04, "x_fold": 0.42, "leg": True},
    "rl": {"piv": (-0.42, -0.06, -0.44), "len": 1.06, "ang_open": -34, "ang_fold": 90, "rx_fold": 180, "y_fold": -0.10, "x_fold": -0.40, "leg": False},
    "rr": {"piv": (0.42, -0.06, -0.44), "len": 1.06, "ang_open": 34, "ang_fold": -90, "rx_fold": -180, "y_fold": -0.10, "x_fold": 0.40, "leg": False},
}


def buat_meja_bengkel(v):
    """Alas meja bengkel luas & mat kerja anti-z-fighting."""
    v.tambah("alas_meja", kotak_halus(8.8, 0.14, 8.2, r=0.06), "besi", pos=(0, -0.07, 0), kilap=0.14)
    v.tambah("mat_kerja", kotak_halus(5.6, 0.04, 4.8, r=0.04), (38, 48, 66), pos=(0, 0.02, 0), kilap=0.08)
    return ["alas_meja", "mat_kerja"]


def buat_alam_outdoor(v):
    """Tanah rata y=0 + bukit & pohon di latar belakang."""
    v.tambah("tanah_rata", silinder(5.2, 0.08, seg=36), (112, 134, 96), pos=(0, -0.04, 0), kilap=0.04)
    v.tambah("bukit_l", bukit_kecil(2.2, 0.65), "hijau", pos=(-3.9, 0.0, -3.4), kilap=0.04)
    v.tambah("bukit_r", bukit_kecil(1.9, 0.52), "hijau", pos=(4.0, 0.0, -3.5), kilap=0.04)
    v.tambah("pohon_l", pohon_halus(2.6, 0.72), "hijau_tua", pos=(-3.6, 0.0, -2.7), kilap=0.04)
    v.tambah("pohon_r", pohon_halus(2.2, 0.62), "hijau_tua", pos=(3.7, 0.0, -2.8), kilap=0.04)
    return ["tanah_rata", "bukit_l", "bukit_r", "pohon_l", "pohon_r"]


def buat_landing_pad(v):
    """Landing pad oktagonal rata di atas tanah_rata tanpa z-fighting."""
    v.tambah("landing_pad", silinder(1.70, 0.06, seg=8), "oranye", pos=(0, 0.032, 0), kilap=0.18)
    v.tambah("ring_pad", cincin(1.38, 1.22, 0.024, seg=32), "putih", pos=(0, 0.072, 0), kilap=0.10)
    v.tambah("h_pad_l", kotak_halus(0.16, 0.024, 0.72, r=0.006), "putih", pos=(-0.28, 0.072, 0), kilap=0.10)
    v.tambah("h_pad_r", kotak_halus(0.16, 0.024, 0.72, r=0.006), "putih", pos=(0.28, 0.072, 0), kilap=0.10)
    v.tambah("h_pad_c", kotak_halus(0.56, 0.024, 0.16, r=0.006), "putih", pos=(0, 0.072, 0), kilap=0.10)
    return ["landing_pad", "ring_pad", "h_pad_l", "h_pad_r", "h_pad_c"]


def buat_drone_lipat(v, pos=(0, 0.72, 0)):
    """Drone lipat 1-kamera 3-axis (2 sensor bulat penuh, perut pelindung gimbal, 4 lampu navigasi)."""
    v.tambah("drone", kotak_halus(0.90, 0.34, 1.58, r=0.14), (150, 156, 166), pos=pos, kilap=0.45)
    v.tambah("baterai_atas", kotak_halus(0.58, 0.08, 0.68, r=0.036), (122, 128, 138), pos=(0, 0.16, -0.24), induk="drone", kilap=0.38)
    v.tambah("led_daya", kapsul(0.042, 0.03), (82, 242, 168), pos=(0, 0.21, -0.46), induk="drone", kilap=0.85)
    for side, sx in (("l", -0.24), ("r", 0.24)):
        v.tambah(f"sensor_rim_{side}", cincin(0.062, 0.046, 0.022, seg=22), (72, 80, 94),
                 pos=(sx, 0.04, 0.805), rot=(90, 0, 0), induk="drone", kilap=0.65)
        v.tambah(f"sensor_f_{side}", silinder(0.048, 0.032, seg=22), (18, 22, 32),
                 pos=(sx, 0.04, 0.808), rot=(90, 0, 0), induk="drone", kilap=0.94)
    v.tambah("perut_drone", kotak_halus(0.78, 0.14, 1.12, r=0.065), (96, 102, 112), pos=(0, -0.16, -0.06), induk="drone", kilap=0.34)

    parts = ["drone", "baterai_atas", "led_daya", "sensor_rim_l", "sensor_rim_r", "sensor_f_l", "sensor_f_r", "perut_drone"]
    for tag, sp in ARM_SPECS.items():
        sign = -1 if tag.endswith("l") else 1
        L = sp["len"]
        nav_col = (255, 76, 66) if tag.startswith("f") else (76, 245, 132)
        v.tambah(f"piv_{tag}", silinder(0.068, 0.11, seg=14), (72, 78, 90), pos=sp["piv"], rot=(0, sp["ang_open"], 0), induk="drone", kilap=0.45)
        v.tambah(f"lengan_{tag}", kotak_halus(L, 0.095, 0.125, r=0.028), (126, 132, 142), pos=(sign * L * 0.48, 0.0, 0.0), induk=f"piv_{tag}", kilap=0.40)
        v.tambah(f"motor_{tag}", rumah_silinder(0.142, 0.20, sirip=6, baut=4), (48, 54, 66), pos=(sign * L * 0.96, 0.03, 0.0), induk=f"piv_{tag}", kilap=0.68)
        v.tambah(f"nav_{tag}", kapsul(0.036, 0.025), nav_col, pos=(sign * L * 0.96, -0.078, 0.0), induk=f"piv_{tag}", kilap=0.92)
        v.tambah(f"prop_{tag}", silinder(0.052, 0.04, seg=12), (52, 58, 68), pos=(sign * L * 0.96, 0.145, 0.0), induk=f"piv_{tag}", kilap=0.45)
        v.tambah(f"blade_{tag}_a", kotak_halus(0.66, 0.022, 0.108, r=0.01), (36, 40, 48), pos=(0.33, 0.0, 0.0), induk=f"prop_{tag}", kilap=0.32)
        v.tambah(f"tip_{tag}_a", kotak_halus(0.14, 0.024, 0.112, r=0.008), "oranye", pos=(0.30, 0.0, 0.0), induk=f"blade_{tag}_a", kilap=0.25)
        v.tambah(f"blade_{tag}_b", kotak_halus(0.66, 0.022, 0.108, r=0.01), (36, 40, 48), pos=(-0.33, 0.0, 0.0), induk=f"prop_{tag}", kilap=0.32)
        v.tambah(f"tip_{tag}_b", kotak_halus(0.14, 0.024, 0.112, r=0.008), "oranye", pos=(-0.30, 0.0, 0.0), induk=f"blade_{tag}_b", kilap=0.25)
        # Cakram motion-blur tipis (muncul otomatis saat baling-baling berputar cepat di udara)
        v.tambah(f"blur_{tag}", silinder(0.66, 0.012, seg=28), (190, 200, 214), pos=(sign * L * 0.96, 0.148, 0.0), skala=0.001, induk=f"piv_{tag}", bening=0.72, kilap=0.20)
        v.tambah(f"blur_rim_{tag}", cincin(0.67, 0.62, 0.014, seg=28), "oranye", pos=(0, 0, 0), induk=f"blur_{tag}", bening=0.52, kilap=0.20)
        parts.extend([f"piv_{tag}", f"lengan_{tag}", f"motor_{tag}", f"nav_{tag}", f"prop_{tag}",
                      f"blade_{tag}_a", f"blade_{tag}_b", f"tip_{tag}_a", f"tip_{tag}_b",
                      f"blur_{tag}", f"blur_rim_{tag}"])
        if sp["leg"]:
            v.tambah(f"kaki_{tag}", kapsul(0.048, 0.34), (92, 98, 110), pos=(sign * L * 0.96, -0.22, 0.0), induk=f"piv_{tag}", kilap=0.28)
            parts.append(f"kaki_{tag}")

    # Gimbal 3-axis 1-kamera detail
    v.tambah("gimbal_pivot", silinder(0.102, 0.09, seg=24), (40, 44, 54), pos=(0, -0.14, 0.72), induk="drone", kilap=0.65)
    v.tambah("gmb_top_ring", cincin(0.112, 0.080, 0.024, seg=24), "emas", pos=(0, -0.04, 0.0), induk="gimbal_pivot", kilap=0.82)
    v.tambah("gmb_arm_y", kotak_halus(0.22, 0.052, 0.085, r=0.018), (60, 66, 78), pos=(0.10, -0.05, -0.02), induk="gimbal_pivot", kilap=0.58)
    v.tambah("gmb_arm_d", kotak_halus(0.056, 0.21, 0.082, r=0.018), (60, 66, 78), pos=(0.20, -0.15, -0.02), induk="gimbal_pivot", kilap=0.58)
    v.tambah("gmb_mtr_r", silinder(0.078, 0.072, seg=20), (34, 38, 46), pos=(0.0, -0.22, -0.11), rot=(90, 0, 0), induk="gimbal_pivot", kilap=0.72)
    v.tambah("gmb_mtr_p", silinder(0.076, 0.068, seg=20), (34, 38, 46), pos=(0.19, -0.22, 0.07), rot=(0, 0, 90), induk="gimbal_pivot", kilap=0.72)
    v.tambah("kamera", kotak_halus(0.32, 0.26, 0.28, r=0.068), (36, 40, 50), pos=(0, -0.22, 0.08), induk="gimbal_pivot", kilap=0.58)
    v.tambah("cam_face", kotak_halus(0.25, 0.20, 0.05, r=0.028), (20, 24, 32), pos=(0, -0.22, 0.205), induk="gimbal_pivot", kilap=0.68)
    v.tambah("lensa", silinder(0.108, 0.09, seg=28), (22, 26, 36), pos=(0, -0.22, 0.255), rot=(90, 0, 0), induk="gimbal_pivot", kilap=0.90)
    v.tambah("ring_lensa", cincin(0.118, 0.092, 0.022, seg=28), "emas", pos=(0, -0.22, 0.292), rot=(90, 0, 0), induk="gimbal_pivot", kilap=0.88)
    v.tambah("kaca_lensa", silinder(0.086, 0.026, seg=26), (98, 184, 232), pos=(0, -0.22, 0.302), rot=(90, 0, 0), induk="gimbal_pivot", kilap=0.96)
    v.tambah("pupil_lensa", silinder(0.040, 0.018, seg=20), (24, 48, 82), pos=(0, -0.22, 0.312), rot=(90, 0, 0), induk="gimbal_pivot", kilap=0.98)
    parts.extend(["gimbal_pivot", "gmb_top_ring", "gmb_arm_y", "gmb_arm_d", "gmb_mtr_r", "gmb_mtr_p",
                  "kamera", "cam_face", "lensa", "ring_lensa", "kaca_lensa", "pupil_lensa"])
    return parts


def buat_tutup_gimbal(v):
    """Tutup gimbal kubah melengkung halus (bukan kotak!) + 4 pengait snap-latch luar."""
    prof = [(0.02, -0.26), (0.18, -0.26), (0.28, -0.22), (0.32, -0.06), (0.31, 0.14), (0.25, 0.27), (0.16, 0.31), (0.02, 0.32)]
    m = bubut(prof, seg=32, halus=True).putar(rx=90)
    P = m.P.copy()
    P[:, :, 1] = np.where(P[:, :, 1] > 0.14, 0.14 + (P[:, :, 1] - 0.14) * 0.32, P[:, :, 1])
    v.tambah("pengunci", Mesh(P, m.N.copy(), m.UV.copy()).skala(0.96, 0.92, 1.02), (176, 202, 226),
             pos=(0, -0.34, 0.80), induk="drone", bening=0.40, kilap=0.80)
    v.tambah("kunci_klip", kotak_halus(0.26, 0.045, 0.20, r=0.014), (66, 74, 88), pos=(0, 0.20, -0.14), induk="pengunci", kilap=0.48)
    v.tambah("kunci_kait_bawah", kotak_halus(0.24, 0.042, 0.30, r=0.014), (66, 74, 88), pos=(0, -0.26, -0.22), induk="pengunci", kilap=0.45)
    for side, sx in (("l", -0.31), ("r", 0.31)):
        v.tambah(f"kunci_kait_{side}", kotak_halus(0.04, 0.14, 0.20, r=0.012), (76, 84, 98), pos=(sx, -0.02, -0.12), induk="pengunci", kilap=0.48)
    return ["pengunci", "kunci_klip", "kunci_kait_bawah", "kunci_kait_l", "kunci_kait_r"]


def buat_smart_controller(v, pos=(0, 0.30, 1.72), rot=(58, 0, 0)):
    """Remote RC layar menyatu (tanpa merek) + 2 antena pipih mengarah ke atas."""
    v.tambah("remote", kotak_halus(1.52, 0.26, 1.08, r=0.14), (138, 144, 154), pos=pos, rot=rot, kilap=0.30)
    v.tambah("layar_hp", kotak_halus(1.26, 0.032, 0.56, r=0.04), (24, 28, 36), pos=(0, 0.128, 0.18), induk="remote", kilap=0.86)
    v.tambah("layar_isi", kotak_halus(1.18, 0.036, 0.49, r=0.025), (42, 184, 206), pos=(0, 0.130, 0.18), induk="remote", kilap=0.92)
    v.tambah("layar_ring", cincin(0.115, 0.092, 0.040, seg=24), "putih", pos=(0, 0.134, 0.18), induk="remote", kilap=0.90)
    for side, sx in (("l", -0.48), ("r", 0.48)):
        v.tambah(f"rc_well_{side}", silinder(0.155, 0.034, seg=24), (42, 46, 54), pos=(sx, 0.126, -0.26), induk="remote", kilap=0.30)
        v.tambah(f"rc_stick_{side}", silinder(0.022, 0.17, seg=14), (196, 202, 212), pos=(sx, 0.205, -0.26), induk="remote", kilap=0.82)
        v.tambah(f"rc_cap_{side}", silinder(0.056, 0.030, seg=16), (92, 98, 108), pos=(sx, 0.29, -0.26), induk="remote", kilap=0.45)
    v.tambah("rc_btn_rth", silinder(0.048, 0.034, seg=18), (52, 56, 66), pos=(-0.18, 0.128, -0.24), induk="remote", kilap=0.45)
    v.tambah("rc_switch", kotak_halus(0.18, 0.038, 0.075, r=0.018), (52, 56, 66), pos=(0.0, 0.128, -0.24), induk="remote", kilap=0.42)
    v.tambah("rc_btn_pow", silinder(0.048, 0.034, seg=18), (52, 56, 66), pos=(0.18, 0.128, -0.24), induk="remote", kilap=0.45)
    v.tambah("rc_led_bat", kotak_halus(0.24, 0.028, 0.028, r=0.01), (82, 242, 168), pos=(0.0, 0.128, -0.37), induk="remote", kilap=0.85)
    for side, sx in (("l", -0.32), ("r", 0.32)):
        v.tambah(f"rc_ant_{side}", kotak_halus(0.115, 0.046, 0.44, r=0.016), (40, 44, 52), pos=(sx, 0.06, -0.66), rot=(26, 0, 0), induk="remote", kilap=0.35)
    return ["remote", "layar_hp", "layar_isi", "layar_ring", "rc_well_l", "rc_well_r",
            "rc_stick_l", "rc_stick_r", "rc_cap_l", "rc_cap_r", "rc_btn_rth", "rc_switch",
            "rc_btn_pow", "rc_led_bat", "rc_ant_l", "rc_ant_r"]


def buat_tas_drone(v):
    """Tas drone penuh yang menutupi 100% seluruh badan drone terlipat."""
    v.tambah("tas", tas_empuk(2.15, 1.12, 2.95), (42, 48, 60), pos=(0, 0.56, 0.0), kilap=0.14)
    v.tambah("tas_tutup", tas_empuk(2.18, 0.22, 2.98), (62, 70, 84), pos=(0, 1.18, 0.0), kilap=0.18)
    v.tambah("tas_pegangan", kapsul(0.08, 0.62), "oranye", pos=(0, 1.18, 1.54), rot=(0, 0, 90), kilap=0.24)
    return ["tas", "tas_tutup", "tas_pegangan"]


def nav_denyut(c, freq=1.2):
    """Denyut lembut lampu navigasi (anti-strobo, <=1.5 Hz)."""
    k = 0.5 + 0.5 * math.sin(c.T * math.pi * 2.0 * freq)
    cf = (int(110 + 145 * k), int(42 + 34 * k), int(38 + 28 * k))
    cr = (int(38 + 38 * k), int(105 + 140 * k), int(58 + 74 * k))
    c.warna("nav_fl", cf); c.warna("nav_fr", cf)
    c.warna("nav_rl", cr); c.warna("nav_rr", cr)


def pose_drone_lipat(c, k_total=1.0, mode="buka", spin_rad=22.0):
    """Urutan mekanisme asli: buka depan->belakang, lipat belakang->depan; baling-baling cepat saat terbang!"""
    nav_denyut(c)
    if mode == "buka":
        kf = ease_halus(min(1.0, max(0.0, k_total / 0.55)))
        kr = ease_halus(min(1.0, max(0.0, (k_total - 0.45) / 0.55)))
    else:
        kr = 1.0 - ease_halus(min(1.0, max(0.0, k_total / 0.55)))
        kf = 1.0 - ease_halus(min(1.0, max(0.0, (k_total - 0.45) / 0.55)))
    for tag, sp in ARM_SPECS.items():
        k = kf if tag.startswith("f") else kr
        sign = -1 if tag.endswith("l") else 1
        px, py, pz = sp["piv"]
        xx = sp["x_fold"] + (px - sp["x_fold"]) * k
        yy = sp["y_fold"] + (py - sp["y_fold"]) * k
        ry = sp["ang_fold"] + (sp["ang_open"] - sp["ang_fold"]) * k
        rx = sp["rx_fold"] * (1.0 - k)
        c.pose(f"piv_{tag}", pos=(xx, yy, pz), rot=(rx, ry, 0))
        fold_b = 1.0 - k
        arah_in = -1.0 if sign > 0 else 1.0
        c.pose(f"blade_{tag}_a", pos=(arah_in * 0.33 * fold_b + 0.33 * k, 0.0, 0.055 * fold_b),
               rot=(0, 180.0 * fold_b if sign > 0 else 0.0, 0))
        c.pose(f"blade_{tag}_b", pos=(arah_in * 0.33 * fold_b - 0.33 * k, 0.0, -0.055 * fold_b),
               rot=(0, 180.0 * fold_b if sign < 0 else 0.0, 0))
        if spin_rad > 0.05 and k > 0.85:
            dir_ = 1 if tag in ("fl", "rr") else -1
            if spin_rad >= 10.0:
                # Hindari strobing/ngeframe bilah padat di 30fps: pakai putaran lembut + cakram motion-blur dominan
                c.pose(f"prop_{tag}", rot=(0, math.degrees(c.T * 6.5) * dir_, 0), skala=0.92)
                c.pose(f"blur_{tag}", skala=1.0)
            else:
                c.pose(f"prop_{tag}", rot=(0, math.degrees(c.T * spin_rad) * dir_, 0), skala=1.0)
                c.pose(f"blur_{tag}", skala=0.001)
        else:
            c.pose(f"prop_{tag}", rot=(0, 0, 0), skala=1.0)
            c.pose(f"blur_{tag}", skala=0.001)


def buat_orang_roblox(v, nama="pilot", pos=(0, 0.0, 0), rot=(0, 0, 0),
                      warna_kulit=(244, 206, 118), warna_baju=(64, 128, 196),
                      warna_celana=(48, 56, 72), skala=1.0):
    """Karakter orang bergaya Roblox klasik (kepala/badan/lengan/kaki kotak membulat, bersendi rapi)."""
    v.tambah(f"{nama}", kotak_halus(0.01, 0.01, 0.01), warna_baju, pos=pos, rot=rot, skala=skala, kilap=0.0)
    # Kaki kiri & kanan bersendi di pinggul (y=0.68)
    for side, sx in (("l", -0.17), ("r", 0.17)):
        v.tambah(f"{nama}_kaki_{side}", kotak_halus(0.28, 0.66, 0.28, r=0.03), warna_celana,
                 pos=(sx, 0.34, 0.0), induk=nama, kilap=0.14)
    # Torso kotak membulat (y=1.02)
    v.tambah(f"{nama}_badan", kotak_halus(0.64, 0.68, 0.32, r=0.04), warna_baju,
             pos=(0.0, 1.02, 0.0), induk=nama, kilap=0.18)
    # Lengan kiri & kanan (pivot di bahu)
    for side, sx in (("l", -0.47), ("r", 0.47)):
        v.tambah(f"{nama}_bahu_{side}", kapsul(0.06, 0.02), warna_baju,
                 pos=(sx, 1.24, 0.0), induk=nama, kilap=0.15)
        v.tambah(f"{nama}_lengan_{side}", kotak_halus(0.26, 0.62, 0.26, r=0.03), warna_kulit,
                 pos=(0.0, -0.22, 0.0), induk=f"{nama}_bahu_{side}", kilap=0.18)
    # Kepala silinder-membulat ala Roblox + 2 mata + senyum sederhana
    v.tambah(f"{nama}_kepala", silinder(0.21, 0.38, seg=20), warna_kulit,
             pos=(0.0, 1.56, 0.0), induk=nama, kilap=0.22)
    for side, sx in (("l", -0.075), ("r", 0.075)):
        v.tambah(f"{nama}_mata_{side}", silinder(0.024, 0.02, seg=10), (20, 22, 28),
                 pos=(sx, 1.60, 0.205), rot=(90, 0, 0), induk=nama, kilap=0.6)
    v.tambah(f"{nama}_mulut", kotak_halus(0.11, 0.024, 0.02, r=0.008), (28, 28, 34),
             pos=(0.0, 1.49, 0.205), induk=nama, kilap=0.3)
    return [
        nama, f"{nama}_badan", f"{nama}_kepala", f"{nama}_mata_l", f"{nama}_mata_r", f"{nama}_mulut",
        f"{nama}_kaki_l", f"{nama}_kaki_r",
        f"{nama}_bahu_l", f"{nama}_lengan_l", f"{nama}_bahu_r", f"{nama}_lengan_r",
    ]


def pose_orang_roblox(c, nama="pilot", ang_lengan_l=0.0, ang_lengan_r=0.0, jalan=0.0):
    """Animasi halus bahu/kaki karakter Roblox (jalan=0 diam, jalan>0 ayun tenang)."""
    sw = math.sin(c.T * 2.2) * 16.0 * jalan
    c.pose(f"{nama}_bahu_l", rot=(ang_lengan_l - sw, 0, 0))
    c.pose(f"{nama}_bahu_r", rot=(ang_lengan_r + sw, 0, 0))
    c.pose(f"{nama}_kaki_l", rot=(sw, 0, 0))
    c.pose(f"{nama}_kaki_r", rot=(-sw, 0, 0))
