---
name: wanvid5
description: "wanvid5 = generasi mandiri WanVID berbasis Python + raster.c (bisa jalan penuh di Claude gratisan claude.ai, TANPA Chromium/Node.js & TANPA aset Age of Palembang): alur 3 langkah, format sheet 4 kolom 240x427 (1 frame per langkah + outro), thumbnail zona aman, multi-lokasi & multi-objek wajib, karakter detail bervariasi (KONTEKS_PAKAIAN), validator logika cek_logika.py, GPU h264_nvenc (--draft 15fps), dan outro WanDrone Palembang. wanvid4 tidak pernah diubah."
---

# wanvid5

Folder skill: `/run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/SKILL AI/WanVID/wanvid5/` (symlink `~/.gemini/config/skills/wanvid5/` & `~/.claude/skills/wanvid5/`).  
**Berjalan penuh 100% Python + C (`raster.c`) + `ffmpeg`** — cocok untuk **Claude gratisan (`claude.ai`)** maupun PC lokal, **tanpa aset dari Age of Palembang**, dan **`wanvid4` tidak diubah sama sekali**.

## Mode Hemat Token (WAJIB di Langkah 2 — `sheet.jpg`)
- **DILARANG** membaca penuh `rakit.py` (110 KB) atau `aset_drone.py` (36 KB). Langsung tulis `adegan.py` dari `scripts/adegan_template.py`.
- Gabung validasi + render sheet dalam **1 perintah**: `python3 ~/.claude/skills/wanvid5/scripts/cek_logika.py adegan.py && python3 adegan.py stills`.
- **Cek `sheet.jpg` maksimal 1×** (hanya perbaiki bila ada bug fatal: objek terpotong/tumpang tindih/melayang). Jangan mengulang loop render sheet berkali-kali.
- Keluaran Langkah 2 cukup **singkat**: tautan `sheet.jpg` + `thumbnail_zona_aman.png` + minta VO.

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
- **Tanpa aset eksternal:** jangan pernah mengambil aset dari `AGE OF PALEMBANG`. Semua objek dibuat parametrik dari `rakit.py`, `komponen_halus.py`, dan `aset_drone.py` di dalam `wanvid5/scripts/` (dan versi Three.js `aset_drone_three.js` + `orang_three.js` bila dipakai).
- **Wajib Multi-Lokasi & Multi-Objek:** minimal **3–4 `tema` berbeda** per video (`studio`, `siang`, `alam`, `bengkel`, `kota`, `teknologi`, `sungai`, `grid`) dengan **1–2 adegan `tema="grid"`** khusus penjelasan teknis/peta. Jangan pakai 1 tempat atau 1 objek tunggal.
- **Standar Drone, Remote & Lipatan (`aset_drone.py` / `aset_drone_three.js`):**
  - Gunakan model drone lipat standar (dilarang membuat drone kotak sederhana): fuselage aerodinamis + 2 sensor obstacle visor gelap, lengan komposit *tapered*, motor brushless outrunner (bell chamfered + koil tembaga + ring perak), baling-baling airfoil *pitch twist* + strip ujung oranye, cakram *motion-blur* saat terbang, gimbal CNC 3-axis 1-kamera (optik multi-layer, **batas bawah kamera/gimbal wajib di atas tapak kaki pendaratan** agar tidak menembus meja), dan tutup gimbal kubah polikarbonat + 4 pengait *snap-latch*.
  - **Aturan lipat drone (`Euler 'YXZ'`, `kTotal=0`):** lengan **depan** (`fl/fr`) dilipat engsel ke **belakang** sejajar bodi (motor menghadap atas); lengan **belakang** (`rl/rr`) diputar ke **depan** dengan twist `rx=±180°` sehingga **motor menghadap ke bawah**; bodi drone **lurus sejajar** terhadap lengan yang terlipat (tanpa lengan hilang/menembus bodi).
  - **Smart Controller:** layar cyan menyatu, 2 joystick, tombol RTH/switch/power, LED daya, dan **2 antena pipih mengarah ke atas** (bukan menembus ke bawah meja).
- **Karakter detail & ekspresif (`aset_drone.py` / `orang_three.js`):** pakai preset `konteks=` (`pilot`, `teknisi`, `petani`, `nelayan`, `adat`, `adat_perempuan`, `tetua`, `umkm`, `warga`, `wisatawan`, `resmi`), variasikan `gender`, `postur`, `gaya_baju`, `bawahan`, `penutup`, dan `ekspresi` (`senang`, `bangga`, `kaget`, `fokus`, `serius`, `cemas`). Wajah berlapis (sclera, iris, pupil, *catchlight*, alis artikulasi di atas visor topi/helm, hidung, telinga, rona pipi, mulut sesuai ekspresi), kedipan mata otomatis, napas halus, sabuk + gesper, sepatu bersol putih. Saat drone terbang (`spin_rad > 0`), orang **wajib berada jauh** dari drone.
- **Anti-tembus & anti-glitch mutlak:** **dilarang ada antar objek saling menembus** (`gimbal` vs meja, `remote`/antena vs meja/charger, `kain` vs `tutup gimbal`, `debu` vs bodi/lensa, `silica gel` vs dinding tas, cincin inspeksi vs lengan drone). Seluruh objek menapak permukaan dengan logis, jarak permukaan bertumpuk ≥`0,015–0,03`, dilarang `sin(c.T * f)` dengan `f > 3`, tanpa merek/logo asli, tanpa konfeti/karakter pemandu.
- **Wajib lolos validator:** pastikan `cek_logika.py` / `cek_tabrakan.js` (mendaftarkan **semua karakter, meja, drone, remote, dan properti**) mencetak **`[VALIDASI] OK`** sebelum mengirim `sheet.jpg`.

## Modul di `wanvid5/scripts/`
- `rakit.py`, `raster.c`, `adegan_template.py`, `cek_logika.py`, `cek_hasil.py`
- `kamera_presets.py`, `komponen_halus.py`, `aset_drone.py`
- `aset_drone_three.js` (port Three.js PBR drone lipat standar, lipat `YXZ`, gimbal CNC di atas tapak kaki, tutup gimbal kubah, Smart Controller 2 antena ke atas), `orang_three.js` (karakter stylized 3D detail & ekspresif), `cek_tabrakan.js`
- `gaya_fyp4.py`, `intro_thumbnail.py`, `thumb_fyp4.py`, `outro_wandrone.py`
