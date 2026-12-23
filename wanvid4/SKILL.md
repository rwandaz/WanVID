---
name: wanvid4
description: "wanvid4 = generasi terbaru WanVID (evolusi wanvid3): animasi rakit 3D vertikal 9:16 dengan multi-lokasi + cahaya parallax, kamera kontinu Hann-window + preset kamera (kamera_presets.py), pustaka drone & properti siap pakai (aset_drone.py) lengkap cakram motion-blur baling-baling cepat, mode preview cepat --draft (15fps), intro thumbnail 2,65 dtk, dan outro bersih WanDrone Palembang (logo + IG @wan.drone.plg + TikTok @wan.drone). Pakai saat pengguna menyebut wanvid4."
---

# wanvid4

Folder skill: `~/.gemini/config/skills/wanvid4/` (otomatis terdeteksi di `~/.claude/skills/wanvid4/` atau `WANVID4_DIR`).

## Alur (3 Langkah — Langsung Eksekusi, Tanpa Basa-Basi)
1. **Buat naskah** → tulis `adegan.py` dari `scripts/adegan_template.py`, cek `naskah` & `waktu`, kirim persis output `python3 adegan.py naskah` dalam **1 blok kode** (`Multilingual v2, stability ±0,45, speed 1,05–1,10`) — **baris terakhir WAJIB `Follow WanDrone Palembang!`**. Tunggu OK.
2. **Buat sheet** → jalankan `python3 adegan.py stills`, cek `sheet.jpg` & `thumbnail_zona_aman.png`, kirim tautan & minta VO.
3. **Upload voice → render** → jalankan `python3 adegan.py render hasil.mp4 --vo vo.mp3` *(GPU `h264_nvenc`, opsional `--draft` 15fps)* + `cek_hasil.py hasil.mp4 --vo vo.mp3`. Langsung kirim:
   - tautan MP4 + `hasil_sheet_final.jpg`
   - **caption singkat + 4–6 tagar** (1 blok kode, panah ➡️, tanpa emoticon ekspresi, CTA persis `Follow WanDrone Palembang!`)
   - **komentar tersemat** (1 blok kode, ≤140 karakter, *"Mau bahas apa lagi?"* + 3 pilihan)
   - ringkasan teknis 1 paragraf.

## Rumus Naskah (persis `wanvid2`/`wanvid3`)
- Orang kedua (`kamu`), frasa 2–4 kata dipisah `|`, tandai **1** `*kata kunci*` per kalimat.
- Pembuka: `Kalau kamu ... | kamu sudah membuat ...` / `jadilah ...` (kata kerja logis untuk topik panduan/rute).
- Masalah: `Tapi ...` (wajib ada visual masalah).
- Solusi: `Jadi ...` / `Yuk ...` → `Itulah ...` (ulangi 4–8×).
- Penutup wajib: `Selamat! | Kamu baru saja membuat | *[BENDA]*!` atau `Selamat! | Kamu baru saja | *melakukan [AKSI]*!` (`selamat=True`).
- **CTA WAJIB** di baris terakhir naskah ElevenLabs & di akhir video: **`Follow WanDrone Palembang!`** (mesin `rakit.py` menambahkannya otomatis ke `adegan.py naskah` selama `v.outro = True` — jangan dihapus, dan jangan tulis ganda di dalam `cerita()`).
- Durasi isi: **≥40 dtk** (+2,65 dtk intro + 3,40 dtk outro). Pendek 40–55 dtk (±110–140 kata, 10–13 langkah); panjang 90–106 dtk.
- Tulis tanda baca jelas sebelum `|`, hindari nomor regulasi/singkatan kaku untuk TTS.

## Modul Visual Siap Pakai
- `tema` per `Langkah`: `studio` · `siang` · `alam` · `bengkel` · `kota` · `teknologi` · `sungai` · `grid` (cahaya parallax + crossfade otomatis).
- `kamera_presets.py`: `orbit_halus`, `dolly_in`, `drone_follow`, `wide_reveal`, `focus_detail`.
- `komponen_halus.py`: `ease_halus`, `bodi_aerodinamis`, `lengan_taper`, `blower_pir`, `kain_lembut`, `tas_empuk`, `pohon_halus`, `bukit_kecil`, `gedung_kota`.
- `aset_drone.py`: `buat_drone_lipat`, `pose_drone_lipat`, `buat_tutup_gimbal`, `buat_smart_controller`, `buat_landing_pad`, `buat_tas_drone`, `buat_meja_bengkel`, `buat_alam_outdoor`, `buat_orang_roblox`, `pose_orang_roblox`, `KONTEKS_PAKAIAN`.
- Bawaan `rakit.py`: kamera kontinu *Hann-window* (`N=13`, `v.transisi=0.85`, `v.potong=False`) setajam & semulus `wanvid1`, *subpixel AA*, tanpa *ghosting* frame (`v.motion_blur=0.0` default, opsional jika ingin diaktifkan), GOP terkunci (`-g 30 -bf 0`) + `+faststart` anti-framedrop di batas potong paralel, tag/label terkunci sisi (deadzone `±120px` + smoothing, anti-bolak-balik kiri–kanan), bayangan elips logis (hilang di `sungai`/`teknologi`/`y >= 1,15`), outro bersih **WanDrone Palembang**.

## Aturan Visual Wajib
- Multi-lokasi (`tema` per `Langkah`), sertakan **1–2 adegan `tema="grid"`** (grid perspektif halus seperti `wanvid1`) khusus pada bagian teknis/inspeksi/penjelasan — **jangan pakai grid di semua adegan** (`alam`/`kota`/`sungai` tetap bebas grid). Siluet bersih minim tumpukan kotak, *wide shot* utuh saat terbang (tanpa ujung terpotong), pisahkan ruang bila ada 2 objek.
- Drone lipat: 2 sensor depan bulat penuh, `perut_drone`, gimbal 1 kamera 3-axis, 4 lampu navigasi denyut lembut (`≤1,5 Hz`), buka depan→belakang, masuk tas sudah terlipat penuh (*twist-fold* `rx=±180°` + bilah & `tip_*` rapat), tutup gimbal kubah halus + pengait *snap-latch* luar, Smart Controller layar bawah + 2 antena pipih ke atas, `landing_pad` di atas `tanah_rata`, tas menutup penuh.
- Orang/pilot: karakter stylized mulus menyatu (`buat_orang_roblox` + `pose_orang_roblox`), **WAJIB sesuaikan pakaian dengan konteks cerita** — pakai preset `konteks=` (`pilot`, `teknisi`, `petani`, `nelayan`, `adat`, `adat_perempuan`, `tetua`, `umkm`, `warga`, `wisatawan`, `resmi`; jangan seragam jaket/topi pilot untuk semua tokoh). Variasikan juga **gender** (`laki`/`perempuan`), **postur** (`standar`/`tegap`/`ramping`/`santai`), **gaya baju** (`jaket`/`kaos`/`rompi`/`hoodie`/`kemeja`/`baju_adat`/`petani`/`celemek`), **bawahan** (`celana`/`sarung`/`rok`), dan **penutup kepala** (`topi`/`beanie`/`hijab`/`peci`/`caping`/`tanjak`/`helm`/`rambut`) sesuai adegan, dengan ekspresi `senang`/`fokus`/`kaget`/`bangga`/`serius`. Saat drone terbang (`spin_rad > 0`), orang **wajib berada jauh** dari drone (pisahkan posisi & ketinggian dengan jarak aman, jangan pernah tumpang tindih atau terkena baling-baling/bodi drone).
- Baling-baling cepat saat terbang (`spin_rad=22.0`, cakram *motion-blur* otomatis aktif).
- Anti-glitch: jarak permukaan bertumpuk ≥`0,015–0,03`, dilarang `bening` pada bidang luas, dilarang `sin(c.T * f)` dengan `f > 3`, tanpa merek/logo asli, tanpa konfeti/karakter pemandu.
