# Referensi Detail Desain & Audio (`wanvid2`)

Baca file ini hanya bila perlu mengubah parameter visual, audio, atau melihat contoh caption. Semua aturan di sini **sudah otomatis dijalankan oleh `rakit.py`, `gaya_fyp4.py`, dan `thumb_fyp4.py`**.

## Desain Visual `fyp4` (Otomatis)
- **Kanvas:** 720×1280, 30 fps, H.264 `yuv420p` (`h264_nvenc` GPU otomatis bila tersedia di `ffmpeg`, fallback `libx264`), AAC 44,1 kHz. Raster 3D memakai 2×2 SSAA internal di C (`raster.c`) + kontur navy `#0D1430` AA halus ±2 px.
- **Latar:** Malam navy `#0D1430 → #39446E` + nebula atmosferik, panggung elips samar, ±85 bintang **parallax 2D multi-lapis** mengikuti gerak kamera (`yaw`, `pitch`, `target`), grain kertas + vignette ringan. `tema="studio"` (bawaan) menampilkan cincin orbit tipis; `tema="grid"` menambah lantai grid biru halus.
- **Caption:** Kiri-atas x=48, y=150, Poppins Bold 46 (turun ke 42/40/36 bila panjang), krem `#F3ECDD`, lebar maks 624 px. Frasa diketik saat diucapkan (≥24 huruf/dtk). Satu `*kata kunci*` berkotak kuning `#FCD563` teks navy.
- **Label:** Chip krem membulat, Poppins Bold 22 navy, titik kuning (merah untuk peringatan), garis siku krem 3 px ke jangkar mint, area y=430–940.
- **Intro thumbnail (2,65 dtk):** PNG 1080×1920 otomatis dari frame `selamat=True` tanpa caption + pratinjau `thumbnail_zona_aman.png` (merah 3:4, hijau 4:5, biru 1:1).
- **Outro follow (±3,4 dtk):** Frame terakhir blur + zoom + dim navy, baris akun `@wan.drone.plg` (`Instagram · WanDrone Palembang`), klik `Follow` → `Following` tepat di kata "Follow", lalu `WanDrone Palembang!` diketik (`Palembang!` kuning + coretan merah).

## Audio (Otomatis)
- **Backsound:** `backsound_edukasi.mp3` **28%** mulai t=0, fade out 3 dtk terakhir.
- **SFX 30%:** `riser_pembuka`, klik/pop/whoosh intro, `sfx_salah`/`sfx_slip` ("Tapi"), `sfx_correct`/`sfx_ding` ("Itulah/jadilah"), `sfx_pop` (komponen baru), `sfx_wow` ("Selamat!"), `sfx_hum` (`dengung=True`), dan jalur ketikan puncak **0,30**.
- **Output:** `loudnorm` −15 LUFS, true peak ≤ −1,5 dBFS. Bila VO tenggelam, laporkan satu baris dan tawarkan turunkan musik ke 15–20%.

## Animasi Pembentukan (`bangun=`, `lama_bangun=detik`)
| Nilai | Efek | Cocok untuk |
|---|---|---|
| `"tumbuh"` | tumbuh sepanjang jalur, ujung menyala emas | kawat, kabel, pipa, kumparan, aliran |
| `"susun"` | potongan muncul satu per satu | baut, sirip, sudu, modul |
| `"sapu"` | lapis demi lapis dari bawah ke atas | casing, bodi besar, rangka |
| `"masuk"` | meluncur dari arah `masuk` | hanya bila naskah bilang "masukkan/dorong" |

## Contoh Caption Posting
```text
Pernah kepikiran nggak, lokomotif sebesar itu sebenernya kerjanya gimana? 🤔🚂

Semua dimulai dari bakar solar di satu silinder 😳 ➡️ jejerkan jadi mesin diesel ➡️ mesinnya muter generator ➡️ listriknya lari ke motor di tiap roda… dan ribuan tenaga kuda langsung narik kereta! haha

Perhatiin pas badan keretanya jadi tembus pandang, mesinnya kelihatan kerja di dalam hihihi 🤩

Follow WanDrone Palembang!

#carakerja #lokomotif #kereta #sains #teknik #tahukahkamu
```

## Contoh Lama (Arsip)
Lihat `references/contoh_lama/` bila butuh inspirasi objek Inggris lama (`contoh_kipas.py`, `contoh_pompa.py`, `contoh_senter.py`).
