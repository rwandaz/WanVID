---
name: wanvid5
description: "wanvid5 = generasi mandiri WanVID berbasis Python + raster.c (bisa jalan penuh di Claude gratisan claude.ai, TANPA Chromium/Node.js & TANPA aset Age of Palembang): alur 3 langkah, format sheet 4 kolom 240x427 (1 frame per langkah + outro), thumbnail zona aman, multi-lokasi & multi-objek wajib, karakter detail bervariasi (KONTEKS_PAKAIAN), validator logika cek_logika.py, GPU h264_nvenc (--draft 15fps), dan outro WanDrone Palembang. wanvid4 tidak pernah diubah."
---

# wanvid5

Folder skill: `/run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/SKILL AI/WanVID/wanvid5/` (symlink `~/.gemini/config/skills/wanvid5/` & `~/.claude/skills/wanvid5/`).  
**Berjalan penuh 100% Python + C (`raster.c`) + `ffmpeg`** — cocok untuk **Claude gratisan (`claude.ai`)** maupun PC lokal, **tanpa aset dari Age of Palembang**, dan **`wanvid4` tidak diubah sama sekali**.

## Alur (3 Langkah — Langsung Eksekusi, Hemat Token)
1. **Buat naskah** → tulis `adegan.py` dari `scripts/adegan_template.py` (~56 baris), cek `naskah` & `waktu`, kirim persis output `python3 adegan.py naskah` dalam **1 blok kode** (`Multilingual v2, stability ±0,45, speed 1,05–1,10`) — **baris terakhir WAJIB `Follow WanDrone Palembang!`**. Tunggu OK.
2. **Validasi & Buat sheet** → jalankan:
   ```bash
   python3 ~/.claude/skills/wanvid5/scripts/cek_logika.py adegan.py
   python3 adegan.py stills
   ```
   Cek `sheet.jpg` (`kolom=4`, `240×427`, 1 frame per langkah + outro) & `thumbnail_zona_aman.png`, kirim tautan & minta VO.
3. **Upload voice → render**:
   ```bash
   python3 adegan.py render hasil.mp4 --vo vo.mp3     # GPU h264_nvenc (opsional --draft 15fps)
   python3 ~/.claude/skills/wanvid5/scripts/cek_hasil.py hasil.mp4 --vo vo.mp3
   ```
   Kirim: tautan MP4 + `hasil_sheet_final.jpg`, **caption singkat + 4–6 tagar** (CTA persis `Follow WanDrone Palembang!`), **komentar tersemat** (≤140 karakter), & ringkasan teknis 1 paragraf.

## Aturan Wajib `wanvid5`
- **Tanpa aset eksternal:** jangan pernah mengambil aset dari `AGE OF PALEMBANG`. Semua objek dibuat parametrik dari `rakit.py`, `komponen_halus.py`, dan `aset_drone.py` di dalam `wanvid5/scripts/`.
- **Wajib Multi-Lokasi & Multi-Objek:** minimal **3–4 `tema` berbeda** per video (`studio`, `siang`, `alam`, `bengkel`, `kota`, `teknologi`, `sungai`, `grid`) dengan **1–2 adegan `tema="grid"`** khusus penjelasan teknis/peta. Jangan pakai 1 tempat atau 1 objek tunggal.
- **Karakter detail & bervariasi:** pakai `buat_orang_roblox` + `pose_orang_roblox` dengan preset `konteks=` (`pilot`, `teknisi`, `petani`, `nelayan`, `adat`, `adat_perempuan`, `tetua`, `umkm`, `warga`, `wisatawan`, `resmi`), variasikan `gender`, `postur`, `gaya_baju`, `bawahan`, `penutup`, dan `ekspresi`. Saat drone terbang (`spin_rad > 0`), orang **wajib berada jauh** dari drone.
- **Konsistensi & anti-glitch:** seluruh objek menapak permukaan dengan logis (bebas melayang / saling tembus), jarak permukaan bertumpuk ≥`0,015–0,03`, dilarang `sin(c.T * f)` dengan `f > 3`, tanpa merek/logo asli, tanpa konfeti/karakter pemandu.
- **Wajib lolos `cek_logika.py`:** pastikan `[VALIDASI] OK` sebelum mengirim `sheet.jpg`.

## Modul di `wanvid5/scripts/`
- `rakit.py`, `raster.c`, `adegan_template.py`, `cek_logika.py`, `cek_hasil.py`
- `kamera_presets.py`, `komponen_halus.py`, `aset_drone.py`
- `gaya_fyp4.py`, `intro_thumbnail.py`, `thumb_fyp4.py`, `outro_wandrone.py`
