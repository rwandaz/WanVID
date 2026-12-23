---
name: wanvid5
description: "wanvid5 = seluruh alur, format sheet (kolom=4, 240x427, 1 frame per langkah + outro), thumbnail + zona aman, caption kuning diketik, SFX/backsound, GPU h264_nvenc, mode --draft 15fps, dan outro WanDrone Palembang dari wanvid4 — HANYA mesin render 3D-nya yang diganti ke Three.js WebGL PBR (diekstrak dari Age of Palembang), lengkap dengan karakter detail orang_three.js, air transparan PBR, dan validator anti-tabrakan otomatis cek_tabrakan.js. wanvid4 tidak pernah diubah."
---

# wanvid5

Folder skill: `/run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/SKILL AI/WanVID/wanvid5/` (symlink `~/.gemini/config/skills/wanvid5/`).  
**Seluruhnya mengikuti `wanvid4`**, hanya mesin render 3D (`raster.c`) yang diganti ke **Three.js WebGL PBR**. **`wanvid4` tidak diubah sama sekali.**

## Format Sheet, Thumbnail & Outro (Persis `wanvid4`)
- `sheet.jpg`: **1 frame per `Langkah` + outro** (`window.__STILL_TIMES`), grid **4 kolom (`kolom=4`)**, tile **`240×427`**, padding hitam di baris terakhir.
- `thumbnail.png` (`1080×1920`) + `thumbnail_zona_aman.png` (`540×960`): dibuat lewat `buat_paket_stills.py` (memakai `thumb_fyp4.py` mandiri di `wanvid5/scripts/`).
- Outro bersih **WanDrone Palembang** (`@wan.drone.plg` + `@wan.drone` + Following, `3,40 dtk`) dibuat lewat `outro_wandrone.py` dan otomatis ditempel ke akhir `sheet.jpg`.
- Encoding GPU **`h264_nvenc`** (`-g 30 -bf 0 -movflags +faststart`), mode cepat `--draft` 15fps.

## Aturan Konsistensi, Logika, Multi-Lokasi & Anti-Tembus (WAJIB)
1. **Wajib Multi-Lokasi & Multi-Objek (Dilarang 1 Tempat / 1 Objek):**
   - Setiap video **wajib berpindah ke minimal 3–4 lokasi/panggung 3D berbeda** mengikuti alur cerita (gunakan `setLokasiAktif(scene, stages, nama)` dari `engine_aop.js` agar suasana langit, kabut, pencahayaan, dan objek benar-benar berganti antar bab — misalnya `sungai`, `dermaga_pasar`, `hutan_rawa`, `desa_adat`, `panggung`, `kota`, `bengkel`, `alam`, atau `grid`).
   - Dilarang keras seluruh video hanya berputar-putar di 1 tempat yang sama atau hanya menampilkan 1 objek tunggal. Setiap lokasi **wajib memiliki minimal 3–5 jenis objek berbeda** (bangunan/properti utama + pepohonan/alam + properti aktivitas + karakter `orang_three.js`).
   - Bila cerita memuat penjelasan peta/mekanisme/inspeksi, sertakan **1–2 adegan `grid`** (seperti `wanvid4`), jangan dipakai di semua adegan.
2. **Air agak transparan PBR:** gunakan `buildRiverWater(tex, ...)` dari `engine_aop.js` (`transparent: true, opacity: 0.72, depthWrite: false, roughness: 0.14`) lengkap dengan **dasar sungai** (`bedY = -3.8`). Tiang dermaga wajib memanjang sampai `bedY`, perahu & buaya terkunci di `waterY`.
3. **Karakter detail & bervariasi (`orang_three.js`):** gunakan `buatOrang({ konteks, gender, postur, gaya_baju, bawahan, penutup, ekspresi, skala })` dan `poseOrang(...)`. Preset `KONTEKS_PAKAIAN`: `pilot`, `teknisi`, `petani`, `nelayan`, `adat`, `adat_perempuan`, `tetua`, `umkm`, `warga`, `wisatawan`, `resmi`. Jangan pakai 1 seragam untuk semua tokoh; kaki wajib menapak `groundY` (`y=0`).
4. **Variasi & detail objek:** tambahkan `buildEcengGondok`, `buildBoatWake`, lentera, karung/properti tepian, dan variasi `seed`/rotasi/skala antar bangunan/pohon agar tidak monoton.
5. **Validator otomatis (`cek_tabrakan.js`):** daftarkan `window.__VALIDATE = () => validateScene(...)` di setiap `scene.html`. `render_three.mjs --stills` wajib mencetak `[VALIDASI] OK` (0 tabrakan `Box3`, 0 objek melayang, 0 kamera terhalang `Raycaster`) sebelum `sheet.jpg` dikirim ke pengguna.
6. **Jarak aman:** karakter wajib berjarak aman dari baling-baling drone, perahu bergerak, dan buaya.

## Alur (3 Langkah — Persis `wanvid4`)
1. **Buat naskah** → ikuti rumus `wanvid4` (frasa 2–4 kata dipisah `|`, 1 `*kata kunci*` per kalimat, `Kalau kamu ... → Tapi ... → Jadi ... → Selamat!`, baris terakhir wajib `Follow WanDrone Palembang!`). Tunggu OK.
2. **Buat sheet + thumbnail + outro** → jalankan:
   ```bash
   node ~/.gemini/config/skills/wanvid5/scripts/render_three.mjs --scene scene.html --dur <DUR> --stills
   python3 ~/.gemini/config/skills/wanvid5/scripts/buat_paket_stills.py --hero hero_clean.png --dir . --judul "..." --chip-label "..." --chip-value "..." --tema sungai --sheet sheet.jpg
   ```
   Pastikan `[VALIDASI] OK`, kirim `sheet.jpg`, `thumbnail.png`, `thumbnail_zona_aman.png`, `outro_preview.png`, lalu minta VO.
3. **Upload voice → render**:
   ```bash
   node ~/.gemini/config/skills/wanvid5/scripts/render_three.mjs --scene scene.html --dur <DUR> --draft
   node ~/.gemini/config/skills/wanvid5/scripts/render_three.mjs --scene scene.html --dur <DUR> --out hasil.mp4 --vo vo.mp3
   ```

## Hemat Token (`stage_three.js`) & Mode Claude Gratisan
- Selalu gunakan `stage_three.js` + `templates/scene_template.html` (~56 baris saja per video, setara `adegan_template.py` di `wanvid4`). Jangan menulis ulang boilerplate HTML/CSS caption, renderer, lighting, sky dome, atau `__VALIDATE` di dalam `scene.html`.
- **Mode Claude.ai (gratisan / tanpa Chromium lokal):** jangan menyuruh pengguna pindah ke Claude Code. Tetap selesaikan Langkah 1 (naskah) dan buat `scene.html` (memakai CDN `three@0.170.0` di `importmap` agar bisa langsung diputar sebagai preview HTML). Saat dirender di PC lokal dengan `render_three.mjs`, URL CDN otomatis dialihkan ke `/three/` lokal (offline + GPU `h264_nvenc`).

## Modul di `wanvid5/scripts/`
- Mesin 3D Three.js PBR: `stage_three.js`, `engine_aop.js`, `aset_drone_three.js` (port 1:1 drone lipat, tutup gimbal kubah + pengait, Smart Controller 2 antena, landing pad, & cakram motion-blur dari `aset_drone.py`), `orang_three.js`, `cek_tabrakan.js`, `render_three.mjs`, `buat_paket_stills.py`.
- Salinan penuh modul `wanvid4`: `rakit.py`, `adegan_template.py`, `aset_drone.py`, `kamera_presets.py`, `komponen_halus.py`, `gaya_fyp4.py`, `intro_thumbnail.py`, `outro_wandrone.py`, `thumb_fyp4.py`, `cek_hasil.py`.
