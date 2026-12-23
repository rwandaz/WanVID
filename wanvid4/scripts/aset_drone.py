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
from rakit import Mesh, bubut, kotak_halus, silinder, cincin, kapsul, bola, rumah_silinder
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


# Preset pakaian kontekstual siap pakai (bisa dioverride per argumen di buat_orang_roblox)
KONTEKS_PAKAIAN = {
    "pilot": {
        "gaya_baju": "jaket", "gaya_topi": "topi", "bawah": "celana",
        "warna_baju": (42, 92, 168), "warna_celana": (38, 46, 62),
        "warna_topi": (30, 42, 62), "warna_aksen": (245, 196, 74),
    },
    "teknisi": {
        "gaya_baju": "rompi", "gaya_topi": "helm", "bawah": "celana",
        "warna_baju": (214, 132, 42), "warna_celana": (44, 52, 64),
        "warna_topi": (242, 198, 56), "warna_aksen": (235, 240, 246),
    },
    "petani": {
        "gaya_baju": "petani", "gaya_topi": "caping", "bawah": "celana",
        "warna_baju": (88, 126, 76), "warna_celana": (64, 58, 48),
        "warna_topi": (196, 162, 92), "warna_aksen": (168, 122, 66),
    },
    "nelayan": {
        "gaya_baju": "kaos", "gaya_topi": "caping", "bawah": "celana",
        "warna_baju": (52, 118, 142), "warna_celana": (48, 58, 72),
        "warna_topi": (188, 154, 86), "warna_aksen": (228, 232, 238),
    },
    "adat": {
        "gaya_baju": "baju_adat", "gaya_topi": "tanjak", "bawah": "sarung",
        "warna_baju": (146, 44, 48), "warna_celana": (118, 34, 40),
        "warna_topi": (128, 36, 40), "warna_aksen": (238, 192, 76),
    },
    "adat_perempuan": {
        "gaya_baju": "baju_adat", "gaya_topi": "hijab", "bawah": "rok",
        "warna_baju": (152, 52, 64), "warna_celana": (120, 38, 50),
        "warna_topi": (224, 186, 88), "warna_aksen": (244, 204, 96),
    },
    "tetua": {
        "gaya_baju": "kemeja", "gaya_topi": "peci", "bawah": "sarung",
        "warna_baju": (232, 226, 212), "warna_celana": (58, 72, 66),
        "warna_topi": (28, 28, 34), "warna_aksen": (212, 174, 78),
    },
    "umkm": {
        "gaya_baju": "celemek", "gaya_topi": "hijab", "bawah": "rok",
        "warna_baju": (212, 128, 62), "warna_celana": (64, 56, 52),
        "warna_topi": (186, 98, 68), "warna_aksen": (244, 236, 220),
    },
    "warga": {
        "gaya_baju": "kemeja", "gaya_topi": "rambut", "bawah": "celana",
        "warna_baju": (78, 134, 168), "warna_celana": (52, 58, 68),
        "warna_topi": (42, 36, 32), "warna_aksen": (234, 236, 240),
    },
    "wisatawan": {
        "gaya_baju": "hoodie", "gaya_topi": "beanie", "bawah": "celana",
        "warna_baju": (68, 148, 122), "warna_celana": (54, 62, 76),
        "warna_topi": (198, 88, 64), "warna_aksen": (242, 236, 224),
    },
    "resmi": {
        "gaya_baju": "kemeja", "gaya_topi": "peci", "bawah": "celana",
        "warna_baju": (234, 238, 244), "warna_celana": (34, 40, 52),
        "warna_topi": (28, 28, 34), "warna_aksen": (196, 158, 68),
    },
}


def buat_orang_roblox(v, nama="pilot", pos=(0, 0.0, 0), rot=(0, 0, 0),
                      warna_kulit=(244, 204, 152), warna_baju=None,
                      warna_celana=None, warna_topi=None,
                      warna_aksen=None, skala=1.0, topi=True,
                      gaya_baju=None, postur=None, gaya_topi=None, gender="laki",
                      konteks=None, bawah=None):
    """Karakter stylized mulus & menyatu (laki/perempuan, preset `konteks`, variasi postur, gaya baju, bawahan, & penutup kepala)."""
    bag = []
    def add(n, mesh, col, **kw):
        v.tambah(n, mesh, col, **kw)
        bag.append(n)

    perempuan = str(gender).lower() in ("perempuan", "wanita", "cewek", "f", "female")
    # Pilih preset dari `konteks` bila diberikan; otomatis adaptasi `adat` -> `adat_perempuan` untuk karakter perempuan
    kunci_k = str(konteks).lower() if konteks else ""
    if kunci_k == "adat" and perempuan:
        kunci_k = "adat_perempuan"
    preset = KONTEKS_PAKAIAN.get(kunci_k, {})

    warna_baju = warna_baju if warna_baju is not None else preset.get("warna_baju", (48, 118, 198))
    warna_celana = warna_celana if warna_celana is not None else preset.get("warna_celana", (44, 54, 72))
    warna_topi = warna_topi if warna_topi is not None else preset.get("warna_topi", (34, 46, 68))
    warna_aksen = warna_aksen if warna_aksen is not None else preset.get("warna_aksen", (245, 196, 74))
    gaya_baju = gaya_baju if gaya_baju is not None else preset.get("gaya_baju", "jaket")
    mode_bawah = bawah if bawah is not None else preset.get("bawah", "celana")
    if gaya_topi is not None:
        mode_kepala = gaya_topi
    elif preset.get("gaya_topi") is not None:
        mode_kepala = preset["gaya_topi"]
    else:
        mode_kepala = "topi" if topi else "rambut"

    postur_eff = postur or ("ramping" if perempuan else "standar")
    # Variasi proporsi postur tubuh (tidak monoton satu bentuk)
    post = {
        "standar": (0.52, 0.48, 0.27, 0.325),
        "tegap": (0.58, 0.50, 0.29, 0.355),
        "ramping": (0.46, 0.49, 0.24, 0.295),
        "santai": (0.56, 0.44, 0.30, 0.345),
    }.get(postur_eff, (0.52, 0.48, 0.27, 0.325))
    bw, bh, bd, shx = post
    hw = max(0.38, bw - 0.095)

    # Profil halus satu-kesatuan (bubut) agar tidak muncul garis outline bola-bola bertumpuk
    mesh_kaki = bubut([
        (0.001, -0.58), (0.084, -0.57), (0.095, -0.44),
        (0.104, -0.22), (0.108, -0.02), (0.108, 0.085), (0.001, 0.095),
    ], seg=22, halus=True)
    mesh_lengan = bubut([
        (0.001, -0.50), (0.068, -0.49), (0.078, -0.40),
        (0.072, -0.24), (0.086, -0.06), (0.090, 0.02), (0.062, 0.07), (0.001, 0.08),
    ], seg=20, halus=True)
    mesh_kepala = bubut([
        (0.001, -0.21), (0.10, -0.205), (0.175, -0.14), (0.205, -0.02),
        (0.202, 0.11), (0.165, 0.195), (0.09, 0.228), (0.001, 0.235),
    ], seg=26, halus=True)
    mesh_topi = bubut([
        (0.212, 0.02), (0.216, 0.07), (0.200, 0.145),
        (0.155, 0.205), (0.082, 0.240), (0.001, 0.248),
    ], seg=26, halus=True)
    mesh_beanie = bubut([
        (0.216, 0.015), (0.222, 0.065), (0.208, 0.16),
        (0.162, 0.235), (0.085, 0.268), (0.001, 0.275),
    ], seg=26, halus=True)

    # Root
    add(nama, kotak_halus(0.001, 0.001, 0.001), warna_baju, pos=pos, rot=rot, skala=skala, kilap=0.0)

    # Kaki satu-kesatuan mulus + sepatu rapi (pivot di pinggul y=0.68)
    warna_kaki = warna_kulit if mode_bawah in ("sarung", "rok") else warna_celana
    for side, sx in (("l", -0.108), ("r", 0.108)):
        add(f"{nama}_kaki_{side}", kotak_halus(0.001, 0.001, 0.001), warna_kaki,
            pos=(sx, 0.68, 0.0), induk=nama, kilap=0.0)
        add(f"{nama}_kaki_m_{side}", mesh_kaki, warna_kaki,
            pos=(0.0, 0.0, 0.0), induk=f"{nama}_kaki_{side}", kilap=0.14)
        add(f"{nama}_sepatu_{side}", kotak_halus(0.19, 0.125, 0.27, r=0.05), (46, 54, 70),
            pos=(0.0, -0.60, 0.045), induk=f"{nama}_kaki_{side}", kilap=0.18)

    # Pivot badan atas (bernapas & condong halus)
    add(f"{nama}_torso_piv", kotak_halus(0.001, 0.001, 0.001), warna_baju,
        pos=(0.0, 0.66, 0.0), induk=nama, kilap=0.0)
    # Bawahan: celana panjang (default), sarung, atau rok panjang / kain songket
    if mode_bawah == "sarung":
        add(f"{nama}_sarung", bubut([
            (0.001, -0.46), (0.245, -0.45), (0.252, -0.22),
            (0.240, 0.02), (0.222, 0.14), (0.001, 0.15),
        ], seg=24, halus=True), warna_celana,
            pos=(0.0, 0.02, 0.0), induk=f"{nama}_torso_piv", kilap=0.12)
        add(f"{nama}_sarung_strip", silinder(0.254, 0.055, seg=24), warna_aksen,
            pos=(0.0, -0.34, 0.0), induk=f"{nama}_torso_piv", kilap=0.22)
    elif mode_bawah == "rok":
        add(f"{nama}_rok", bubut([
            (0.001, -0.48), (0.295, -0.47), (0.268, -0.26),
            (0.232, -0.02), (0.214, 0.14), (0.001, 0.15),
        ], seg=24, halus=True), warna_celana,
            pos=(0.0, 0.02, 0.0), induk=f"{nama}_torso_piv", kilap=0.12)
        add(f"{nama}_rok_tepi", silinder(0.290, 0.042, seg=24), warna_aksen,
            pos=(0.0, -0.40, 0.0), induk=f"{nama}_torso_piv", kilap=0.24)
    else:
        add(f"{nama}_pinggul", kotak_halus(hw, 0.15, bd - 0.04, r=0.048), warna_celana,
            pos=(0.0, 0.075, 0.0), induk=f"{nama}_torso_piv", kilap=0.14)
    # Sabuk & gesper tipis
    add(f"{nama}_sabuk", kotak_halus(hw + 0.015, 0.040, bd - 0.026, r=0.012), (30, 34, 42),
        pos=(0.0, 0.132, 0.0), induk=f"{nama}_torso_piv", kilap=0.22)
    add(f"{nama}_gesper", kotak_halus(0.062, 0.044, 0.020, r=0.007), warna_aksen,
        pos=(0.0, 0.132, (bd - 0.026) / 2 + 0.002), induk=f"{nama}_torso_piv", kilap=0.50)

    # Variasi gaya baju: jaket / kaos / rompi / hoodie / kemeja / baju_adat / petani / celemek
    add(f"{nama}_badan", kotak_halus(bw, bh, bd, r=0.095), warna_baju,
        pos=(0.0, 0.375, 0.0), induk=f"{nama}_torso_piv", kilap=0.16)
    zf = bd / 2 + 0.002
    warna_lengan = warna_baju
    if gaya_baju == "jaket":
        add(f"{nama}_zip", kotak_halus(0.028, bh * 0.74, 0.022, r=0.009), warna_aksen,
            pos=(0.0, 0.375, zf), induk=f"{nama}_torso_piv", kilap=0.35)
    elif gaya_baju == "kaos":
        add(f"{nama}_kerah", silinder(0.12, 0.045, seg=20), (236, 240, 246),
            pos=(0.0, 0.375 + bh / 2 - 0.01, 0.0), induk=f"{nama}_torso_piv", kilap=0.14)
        add(f"{nama}_strip_dada", kotak_halus(bw * 0.72, 0.048, 0.018, r=0.008), warna_aksen,
            pos=(0.0, 0.43, zf), induk=f"{nama}_torso_piv", kilap=0.20)
    elif gaya_baju == "rompi":
        warna_lengan = (224, 228, 236)
        add(f"{nama}_zip", kotak_halus(0.026, bh * 0.76, 0.022, r=0.009), (32, 36, 44),
            pos=(0.0, 0.375, zf), induk=f"{nama}_torso_piv", kilap=0.25)
        for sx in (-bw * 0.25, bw * 0.25):
            add(f"{nama}_saku_{'l' if sx < 0 else 'r'}", kotak_halus(0.11, 0.095, 0.024, r=0.010), warna_aksen,
                pos=(sx, 0.29, zf + 0.004), induk=f"{nama}_torso_piv", kilap=0.20)
    elif gaya_baju == "hoodie":
        add(f"{nama}_saku_depan", kotak_halus(bw * 0.56, 0.14, 0.032, r=0.018),
            tuple(max(0, c - 24) for c in warna_baju),
            pos=(0.0, 0.255, zf + 0.004), induk=f"{nama}_torso_piv", kilap=0.14)
        for sx in (-0.06, 0.06):
            add(f"{nama}_tali_{'l' if sx < 0 else 'r'}", kotak_halus(0.018, 0.13, 0.016, r=0.007), (238, 240, 246),
                pos=(sx, 0.48, zf + 0.004), induk=f"{nama}_torso_piv", kilap=0.15)
    elif gaya_baju == "kemeja":
        add(f"{nama}_kerah_k", silinder(0.125, 0.052, seg=20), tuple(min(255, c + 14) for c in warna_baju),
            pos=(0.0, 0.375 + bh / 2 - 0.008, 0.0), induk=f"{nama}_torso_piv", kilap=0.16)
        add(f"{nama}_plaket", kotak_halus(0.036, bh * 0.78, 0.022, r=0.008), tuple(max(0, c - 22) for c in warna_baju),
            pos=(0.0, 0.375, zf), induk=f"{nama}_torso_piv", kilap=0.14)
        for ky in (0.48, 0.39, 0.30):
            add(f"{nama}_kancing_{int(ky * 100)}", bola(0.013, seg=10), warna_aksen,
                pos=(0.0, ky, zf + 0.014), induk=f"{nama}_torso_piv", kilap=0.35)
        add(f"{nama}_saku_dada", kotak_halus(0.105, 0.088, 0.022, r=0.008),
            tuple(max(0, c - 18) for c in warna_baju),
            pos=(bw * 0.24, 0.43, zf + 0.004), induk=f"{nama}_torso_piv", kilap=0.14)
    elif gaya_baju == "baju_adat":
        # Tunik / baju kurung Melayu + selempang emas diagonal
        add(f"{nama}_tunik_bawah", kotak_halus(bw + 0.03, 0.16, bd + 0.02, r=0.065), warna_baju,
            pos=(0.0, 0.16, 0.0), induk=f"{nama}_torso_piv", kilap=0.16)
        add(f"{nama}_kerah_adat", silinder(0.132, 0.048, seg=20), warna_aksen,
            pos=(0.0, 0.375 + bh / 2 - 0.008, 0.0), induk=f"{nama}_torso_piv", kilap=0.36)
        add(f"{nama}_selempang", kotak_halus(0.085, bh * 0.96, 0.024, r=0.010), warna_aksen,
            pos=(0.0, 0.375, zf + 0.008), rot=(0, 0, -28), induk=f"{nama}_torso_piv", kilap=0.40)
        add(f"{nama}_lis_bawah", kotak_halus(bw + 0.038, 0.034, bd + 0.028, r=0.012), warna_aksen,
            pos=(0.0, 0.11, 0.0), induk=f"{nama}_torso_piv", kilap=0.36)
    elif gaya_baju == "petani":
        # Kemeja kerja lapangan + ikat pinggang kain
        add(f"{nama}_kerah_p", silinder(0.125, 0.046, seg=20), tuple(max(0, c - 20) for c in warna_baju),
            pos=(0.0, 0.375 + bh / 2 - 0.01, 0.0), induk=f"{nama}_torso_piv", kilap=0.12)
        add(f"{nama}_ikat_kain", kotak_halus(bw + 0.024, 0.062, bd + 0.022, r=0.018), warna_aksen,
            pos=(0.0, 0.21, 0.0), induk=f"{nama}_torso_piv", kilap=0.12)
        add(f"{nama}_plaket_p", kotak_halus(0.030, bh * 0.62, 0.020, r=0.008), tuple(max(0, c - 28) for c in warna_baju),
            pos=(0.0, 0.40, zf), induk=f"{nama}_torso_piv", kilap=0.12)
    elif gaya_baju == "celemek":
        # Baju UMKM / dapur kuliner + celemek depan rapi
        add(f"{nama}_celemek", kotak_halus(bw * 0.72, bh * 0.84, 0.028, r=0.014), warna_aksen,
            pos=(0.0, 0.32, zf + 0.006), induk=f"{nama}_torso_piv", kilap=0.14)
        add(f"{nama}_saku_cem", kotak_halus(bw * 0.44, 0.11, 0.026, r=0.010),
            tuple(max(0, c - 20) for c in warna_aksen),
            pos=(0.0, 0.27, zf + 0.022), induk=f"{nama}_torso_piv", kilap=0.12)
        for sx in (-bw * 0.22, bw * 0.22):
            add(f"{nama}_tali_cem_{'l' if sx < 0 else 'r'}", kotak_halus(0.026, 0.14, 0.022, r=0.008), warna_aksen,
                pos=(sx, 0.54, zf + 0.004), induk=f"{nama}_torso_piv", kilap=0.14)

    # Lengan satu-kesatuan mulus (tanpa bola bahu/siku/tangan terpisah)
    for side, sx in (("l", -shx), ("r", shx)):
        add(f"{nama}_bahu_{side}", kotak_halus(0.001, 0.001, 0.001), warna_lengan,
            pos=(sx, 0.50, 0.0), induk=f"{nama}_torso_piv", kilap=0.0)
        add(f"{nama}_lengan_{side}", mesh_lengan, warna_lengan,
            pos=(0.0, 0.0, 0.0), induk=f"{nama}_bahu_{side}", kilap=0.16)
        add(f"{nama}_siku_{side}", kotak_halus(0.001, 0.001, 0.001), warna_kulit,
            pos=(0.0, -0.49, 0.0), induk=f"{nama}_bahu_{side}", kilap=0.0)
        add(f"{nama}_tangan_{side}", bola(0.072, seg=16), warna_kulit,
            pos=(0.0, -0.02, 0.0), induk=f"{nama}_siku_{side}", kilap=0.20)

    # Leher menyatu & pivot kepala
    add(f"{nama}_leher", silinder(0.078, 0.14, seg=18), warna_kulit,
        pos=(0.0, 0.63, 0.0), induk=f"{nama}_torso_piv", kilap=0.16)
    add(f"{nama}_kepala_piv", kotak_halus(0.001, 0.001, 0.001), warna_kulit,
        pos=(0.0, 0.85, 0.0), induk=f"{nama}_torso_piv", kilap=0.0)
    # Kepala satu-kesatuan halus
    add(f"{nama}_kepala", mesh_kepala, warna_kulit,
        pos=(0.0, 0.0, 0.0), induk=f"{nama}_kepala_piv", kilap=0.20)

    # Wajah ekspresif bersih (mata berkilau, alis dinamis, senyum hangat)
    for side, sx in (("l", -0.072), ("r", 0.072)):
        add(f"{nama}_mata_{side}", bola(0.028, seg=14), (22, 24, 32),
            pos=(sx, 0.015, 0.186), induk=f"{nama}_kepala_piv", kilap=0.75)
        add(f"{nama}_kilau_{side}", bola(0.010, seg=10), (255, 255, 255),
            pos=(sx + 0.009, 0.025, 0.210), induk=f"{nama}_kepala_piv", kilap=0.9)
        add(f"{nama}_alis_{side}", kotak_halus(0.068, 0.019, 0.016, r=0.007), (42, 34, 30),
            pos=(sx, 0.075, 0.192), rot=(0, 0, -6 if side == "l" else 6),
            induk=f"{nama}_kepala_piv", kilap=0.2)
    add(f"{nama}_mulut", kotak_halus(0.105, 0.022, 0.020, r=0.009), (168, 66, 62),
        pos=(0.0, -0.072, 0.188), induk=f"{nama}_kepala_piv", kilap=0.25)
    if perempuan:
        for side, sx in (("l", -0.095), ("r", 0.095)):
            add(f"{nama}_bulu_{side}", kotak_halus(0.036, 0.012, 0.012, r=0.005), (30, 24, 24),
                pos=(sx, 0.034, 0.194), rot=(0, 0, -24 if side == "l" else 24),
                induk=f"{nama}_kepala_piv", kilap=0.15)
            add(f"{nama}_pipi_{side}", silinder(0.028, 0.012, seg=12), (242, 148, 146),
                pos=(sx * 1.12, -0.038, 0.178), rot=(90, 0, 0),
                induk=f"{nama}_kepala_piv", kilap=0.08)

    # Variasi kepala: topi / beanie / hijab / peci / caping / tanjak / helm / rambut
    if mode_kepala == "topi":
        add(f"{nama}_topi_kubah", mesh_topi, warna_topi,
            pos=(0.0, 0.04, -0.005), induk=f"{nama}_kepala_piv", kilap=0.16)
        add(f"{nama}_topi_strip", kotak_halus(0.105, 0.036, 0.022, r=0.011), warna_aksen,
            pos=(0.0, 0.145, 0.205), induk=f"{nama}_kepala_piv", kilap=0.35)
        add(f"{nama}_topi_lidah", kotak_halus(0.30, 0.028, 0.22, r=0.014), warna_topi,
            pos=(0.0, 0.095, 0.22), rot=(10, 0, 0), induk=f"{nama}_kepala_piv", kilap=0.18)
        if perempuan:
            add(f"{nama}_kuncir", bubut([(0.001, -0.22), (0.042, -0.20), (0.058, -0.08), (0.046, 0.02), (0.001, 0.04)], seg=16, halus=True),
                (38, 32, 30), pos=(0.0, 0.02, -0.215), rot=(26, 0, 0),
                induk=f"{nama}_kepala_piv", kilap=0.16)
    elif mode_kepala == "beanie":
        add(f"{nama}_beanie", mesh_beanie, warna_topi,
            pos=(0.0, 0.045, -0.006), induk=f"{nama}_kepala_piv", kilap=0.10)
        add(f"{nama}_beanie_lipat", silinder(0.220, 0.055, seg=24), warna_aksen,
            pos=(0.0, 0.09, -0.004), induk=f"{nama}_kepala_piv", kilap=0.12)
        if perempuan:
            add(f"{nama}_rambut_bawah", kotak_halus(0.42, 0.20, 0.18, r=0.07), (38, 32, 30),
                pos=(0.0, -0.10, -0.11), induk=f"{nama}_kepala_piv", kilap=0.14)
    elif mode_kepala == "hijab":
        add(f"{nama}_hijab_kubah", mesh_beanie, warna_topi,
            pos=(0.0, 0.02, -0.014), induk=f"{nama}_kepala_piv", kilap=0.12)
        add(f"{nama}_hijab_leher", kotak_halus(0.46, 0.22, 0.28, r=0.09), warna_topi,
            pos=(0.0, -0.15, -0.015), induk=f"{nama}_kepala_piv", kilap=0.12)
    elif mode_kepala == "peci":
        add(f"{nama}_peci", silinder(0.212, 0.155, seg=24), warna_topi,
            pos=(0.0, 0.175, -0.004), induk=f"{nama}_kepala_piv", kilap=0.14)
        add(f"{nama}_peci_tutup", silinder(0.204, 0.028, seg=24), warna_topi,
            pos=(0.0, 0.248, -0.004), induk=f"{nama}_kepala_piv", kilap=0.12)
        add(f"{nama}_peci_lis", silinder(0.216, 0.020, seg=24), warna_aksen,
            pos=(0.0, 0.115, -0.004), induk=f"{nama}_kepala_piv", kilap=0.32)
    elif mode_kepala == "caping":
        mesh_caping = bubut([
            (0.001, 0.22), (0.14, 0.15), (0.30, 0.07), (0.43, 0.01),
            (0.41, 0.00), (0.20, 0.09), (0.001, 0.15),
        ], seg=28, halus=True)
        add(f"{nama}_caping", mesh_caping, warna_topi,
            pos=(0.0, 0.115, 0.0), induk=f"{nama}_kepala_piv", kilap=0.10)
        add(f"{nama}_caping_lingkar", silinder(0.215, 0.026, seg=24), warna_aksen,
            pos=(0.0, 0.115, 0.0), induk=f"{nama}_kepala_piv", kilap=0.12)
    elif mode_kepala == "tanjak":
        add(f"{nama}_tanjak_lilit", silinder(0.220, 0.11, seg=24), warna_topi,
            pos=(0.0, 0.145, -0.004), induk=f"{nama}_kepala_piv", kilap=0.18)
        add(f"{nama}_tanjak_lipat", kotak_halus(0.26, 0.15, 0.08, r=0.024), warna_topi,
            pos=(0.02, 0.23, 0.115), rot=(-18, 8, -14), induk=f"{nama}_kepala_piv", kilap=0.18)
        add(f"{nama}_tanjak_pin", kotak_halus(0.075, 0.030, 0.024, r=0.010), warna_aksen,
            pos=(0.0, 0.165, 0.214), induk=f"{nama}_kepala_piv", kilap=0.45)
    elif mode_kepala == "helm":
        add(f"{nama}_helm_kubah", mesh_beanie, warna_topi,
            pos=(0.0, 0.055, -0.004), induk=f"{nama}_kepala_piv", kilap=0.42)
        add(f"{nama}_helm_tepi", silinder(0.258, 0.026, seg=26), warna_topi,
            pos=(0.0, 0.095, 0.018), induk=f"{nama}_kepala_piv", kilap=0.40)
        add(f"{nama}_helm_puncak", kotak_halus(0.055, 0.045, 0.28, r=0.016), warna_aksen,
            pos=(0.0, 0.295, -0.004), induk=f"{nama}_kepala_piv", kilap=0.45)
    else:
        add(f"{nama}_rambut", mesh_topi, (38, 32, 30),
            pos=(0.0, 0.05, -0.012), induk=f"{nama}_kepala_piv", kilap=0.18)
        if perempuan:
            add(f"{nama}_rambut_belakang", kotak_halus(0.44, 0.34, 0.22, r=0.09), (38, 32, 30),
                pos=(0.0, -0.06, -0.085), induk=f"{nama}_kepala_piv", kilap=0.16)
            add(f"{nama}_poni", kotak_halus(0.28, 0.06, 0.11, r=0.028), (38, 32, 30),
                pos=(0.0, 0.148, 0.142), rot=(12, -5, 0), induk=f"{nama}_kepala_piv", kilap=0.18)
        else:
            add(f"{nama}_poni", kotak_halus(0.24, 0.065, 0.12, r=0.03), (38, 32, 30),
                pos=(0.02, 0.145, 0.145), rot=(14, -8, 0), induk=f"{nama}_kepala_piv", kilap=0.18)

    return bag


def pose_orang_roblox(c, nama="pilot", ang_lengan_l=-6.0, ang_lengan_r=-6.0, jalan=0.0,
                      ekspresi="senang", ang_kepala=(0.0, 0.0, 0.0), siku_l=0.0, siku_r=0.0):
    """Animasi hidup karakter pilot (bernapas, menoleh halus, ayun lengan luwes, ekspresi wajah)."""
    t = c.T
    napas = math.sin(t * 2.1)
    sw = math.sin(t * 2.4) * 18.0 * jalan
    bob = abs(math.sin(t * 2.4)) * 0.026 * jalan + napas * 0.010
    # Torso hidup: bernapas + condong halus
    c.pose(f"{nama}_torso_piv", pos=(0.0, 0.66 + bob, 0.0),
           rot=(napas * 1.4 + 2.5 * jalan, math.sin(t * 1.1) * 3.0, math.sin(t * 1.3) * 1.2))
    # Kepala ikut menoleh lembut
    kx, ky, kz = ang_kepala
    c.pose(f"{nama}_kepala_piv",
           rot=(kx + math.sin(t * 1.6) * 2.2, ky + math.sin(t * 0.95) * 4.5, kz + math.sin(t * 1.2) * 2.0))
    # Bahu natural (sedikit membuka ke luar)
    c.pose(f"{nama}_bahu_l", rot=(ang_lengan_l - sw, 0, -9.0 - napas * 1.6))
    c.pose(f"{nama}_bahu_r", rot=(ang_lengan_r + sw, 0, 9.0 + napas * 1.6))
    # Kaki
    c.pose(f"{nama}_kaki_l", rot=(sw, 0, -1.5))
    c.pose(f"{nama}_kaki_r", rot=(-sw, 0, 1.5))
    # Ekspresi alis & mulut
    ek = {
        "senang": (0.078, -6.0, 6.0, (1.05, 1.15, 1.0), -0.072),
        "fokus": (0.064, 10.0, -10.0, (0.78, 0.72, 1.0), -0.076),
        "kaget": (0.095, -14.0, 14.0, (0.62, 1.85, 1.0), -0.080),
        "bangga": (0.084, -10.0, 10.0, (1.18, 1.25, 1.0), -0.069),
        "serius": (0.066, 14.0, -14.0, (0.88, 0.70, 1.0), -0.078),
    }.get(ekspresi, (0.078, -6.0, 6.0, (1.05, 1.15, 1.0), -0.072))
    ay, rz_l, rz_r, sm, my = ek
    c.pose(f"{nama}_alis_l", pos=(-0.072, ay, 0.192), rot=(0, 0, rz_l))
    c.pose(f"{nama}_alis_r", pos=(0.072, ay, 0.192), rot=(0, 0, rz_r))
    c.pose(f"{nama}_mulut", pos=(0.0, my, 0.188), skala=sm)
