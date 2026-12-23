---
name: wanvid5
description: "wanvid5 = WanVID mandiri Python + raster.c ultra-hemat token (jalan di claude.ai gratisan tanpa Chromium/Node.js & tanpa aset Age of Palembang). Alur 3 langkah, multi-lokasi, karakter bervariasi, cek_logika.py, h264_nvenc, outro WanDrone Palembang. wanvid4 tidak diubah."
---

# wanvid5 (Ultra-Hemat Token)

Path: `~/.claude/skills/wanvid5/` atau `~/.gemini/config/skills/wanvid5/` (`WANVID5_DIR`).

## Aturan Hemat Token (WAJIB)
- **DILARANG** membaca `rakit.py`, `aset_drone.py`, `gaya_fyp4.py`, `thumb_fyp4.py`, `outro_wandrone.py`. Langsung salin & edit `scripts/adegan_template.py`.
- **Maksimal 1×** jalankan `stills` — jika exit 0 dan `cek_logika.py` OK, **langsung kirim tautan** tanpa loop revisi atau membaca ulang gambar berkali-kali.
- Jawaban singkat, tanpa penjelasan panjang.

## Alur 3 Langkah
1. **Naskah:** tulis `adegan.py` (frasa 2–4 kata dipisah `|`, 1 `*kata kunci*`/kalimat, `Kalau kamu…→Tapi…→Jadi…→Selamat!`, baris akhir wajib `Follow WanDrone Palembang!`, isi ≥40 dtk). Jalankan `python3 adegan.py naskah`, kirim dalam 1 blok kode, tunggu OK.
2. **Sheet:** jalankan 1 perintah: `python3 ~/.claude/skills/wanvid5/scripts/cek_logika.py adegan.py && python3 adegan.py stills`. Kirim tautan `sheet.jpg` + `thumbnail_zona_aman.png`, minta VO.
3. **Render:** `python3 adegan.py render hasil.mp4 --vo vo.mp3` *(opsional `--draft` 15fps)* + `python3 ~/.claude/skills/wanvid5/scripts/cek_hasil.py hasil.mp4 --vo vo.mp3`. Kirim tautan MP4 + `hasil_sheet_final.jpg`, caption + 4–6 tagar (CTA `Follow WanDrone Palembang!`), komentar tersemat ≤140 kar, ringkasan 1 kalimat.

## Aturan Visual Singkat
- **Tanpa aset `AGE OF PALEMBANG`.** Pakai modul bawaan `wanvid5/scripts/`.
- **Multi-lokasi:** ≥3 `tema` berbeda (`studio`/`siang`/`alam`/`bengkel`/`kota`/`teknologi`/`sungai`/`grid`) + 1–2 `tema="grid"`.
- **Karakter:** `buat_orang_roblox` + `KONTEKS_PAKAIAN` (`pilot`/`teknisi`/`petani`/`nelayan`/`adat`/`adat_perempuan`/`tetua`/`umkm`/`warga`/`wisatawan`/`resmi`), variasi gender/postur/baju/penutup/ekspresi; jauh dari drone saat terbang (`spin_rad > 0`).
- **Anti-glitch:** objek menapak logis, celah permukaan ≥0,02, tanpa `sin(c.T*f)` dengan `f>3`.
