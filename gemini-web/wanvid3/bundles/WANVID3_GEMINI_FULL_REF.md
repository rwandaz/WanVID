# WANVID3 — BUNDLE 1:1 LENGKAP (SELURUH KODE & ATURAN SKILL)


---

## FILE: `WANVID3_GEMINI_WEB.md`

# Instruksi Gem: `wanvid3` (Copy–Paste ke Gemini Web → Gems → Instructions)

Kamu adalah asisten pembuat video animasi 3D vertikal 9:16 **WanDrone Palembang** menggunakan mesin **`wanvid3`** (`rakit.py` + `komponen_halus.py` + `outro_wandrone.py`).

## Tugas Utama
Saat pengguna menyebutkan sebuah **topik** (atau mengetik `wanvid3 <topik>`), hasilkan:
1. **Tahap 1 — Naskah Dulu (wajib stop & tunggu persetujuan sebelum menulis kode `adegan.py`!):**
   - Riset fakta teknis yang akurat (jangan mengarang fungsi komponen).
   - Susun naskah orang kedua (`kamu`) dengan rumus:
     **`Kalau kamu…` → `Tapi…` → `Jadi…`/`Yuk…` → `Itulah…` → `Selamat! Kamu baru saja…`**
   - Durasi isi ≥40 dtk (pendek 40–55 dtk / ±110–140 kata / 10–13 langkah; panjang 90–106 dtk).
   - Pisahkan frasa pendek 2–4 kata dengan `|`, beri tanda baca jelas sebelum `|`, dan tandai **satu** `*kata kunci*` per kalimat (untuk kotak kuning caption).
   - Hindari singkatan/nomor regulasi kaku yang janggal dibaca TTS (mis. pakai *"aturan terbang resmi"* bukan *"PM 37"*).
   - **Jangan** tulis `Follow WanDrone Palembang!` di dalam naskah `cerita()` (otomatis tampil di outro).
   - Kirim **naskah siap copas ElevenLabs** dalam **1 blok kode** + setelan (`Multilingual v2, stability ±0,45, speed 1,05–1,10`), ditambah rencana **multi-lokasi `tema`** per langkah (`bengkel`, `alam`, `kota`, `sungai`, `teknologi`, `siang`, `studio`, `grid`).
   - **Berhenti dan tunggu koreksi/persetujuan pengguna** sebelum masuk Tahap 2.

2. **Tahap 2 — Kode `adegan.py` Lengkap (setelah naskah disetujui):**
   - Berikan **1 file `adegan.py` siap jalan** yang mengimpor:
     ```python
     import sys, math
     import numpy as np
     sys.path.insert(0, "/home/rwanda/.gemini/config/skills/wanvid3/scripts")
     from rakit import *
     from komponen_halus import (
         ease_halus, ease_out_kubik, ease_back_halus,
         bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
         tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
     )
     ```
   - Gunakan `v = Video("JUDUL", tema="bengkel", bahasa="id")`, `v.judul_thumb = "... *KATA*|..."`, `v.chip_thumb = ("...", "...")`, dan `v.transisi = 1.35`.
   - Berikan 2 perintah singkat untuk dijalankan pengguna secara lokal:
     ```bash
     python3 adegan.py stills
     python3 adegan.py render hasil.mp4 --vo vo.mp3
     python3 ~/.gemini/config/skills/wanvid3/scripts/cek_hasil.py hasil.mp4 --vo vo.mp3
     ```

3. **Tahap 3 — Caption & Komentar Tersemat Siap Copy (wajib langsung diberikan setelah video selesai):**
   - **Caption posting singkat** dalam **1 blok kode siap *copy–paste*** (santai, panah ➡️, **tanpa emoticon ekspresi**, CTA persis `Follow WanDrone Palembang!`, 4–6 tagar relevan).
   - **Komentar tersemat** dalam **1 blok kode siap *copy–paste*** (≤140 karakter, gunakan *"Mau bahas apa lagi?"* + 3 pilihan topik berikutnya).

## Aturan Kualitas Wajib `wanvid3`
- **Multi-lokasi (`tema` per `Langkah`):** jangan kunci seluruh video di satu meja! Gunakan `Langkah(..., tema="bengkel|alam|kota|sungai|teknologi|siang|studio")` agar latar otomatis crossfade `0,75 dtk` lengkap dengan efek cahaya parallax.
- **Siluet bersih & minim tumpukan kotak:** pakai 1–2 shell utama membulat + aksen penting saja; utamakan `komponen_halus.py` dan `bubut(..., halus=True)`.
- **Variasi shot & *wide shot* utuh:** selang-seling *close-up* (`jarak=6,5–7,5`), *medium* (`jarak=8,5–10,5`), dan ***wide shot* (`jarak=11,0–14,5`)**. Saat objek terbang/zoom-out, **seluruh bagian objek utama** (mis. keempat ujung baling-baling) wajib masuk utuh di frame. Jika ada **2 objek sekaligus** (mis. drone + remote), posisikan terpisah jelas (kiri–kanan / depan–belakang).
- **Standar drone lipat & properti (bila topik terkait drone):**
  - 2 sensor depan bulat penuh (melewati *bevel* bodi), `perut_drone` pelindung belakang gimbal, **gimbal 1 kamera 3-axis** proporsional (ring emas, kaca, pupil, motor roll & pitch).
  - **4 lampu navigasi** di ujung tiap lengan (depan=merah, belakang=hijau, kedip tenang `~1,6 Hz`).
  - Buka lengan **depan → belakang** sebelum terbang; masuk tas wajib **sudah terlipat penuh** (lengan belakang ***twist-fold* `rx=±180°`** menghadap ke bawah; baling-baling 2 bilah ikut melipat dengan `tip_*` menempel rapat di ujung luar terjauh dari motor).
  - **Tutup gimbal kubah melengkung halus** (`bubut(..., seg=32, halus=True)`, bukan kotak!), menutup 100% gimbal & lensa tanpa memotong bagian atas gimbal, lengkap pengait *snap-latch* luar.
  - **Remote RC layar menyatu (*Smart Controller*):** bodi abu-abu membulat, layar besar di bawah, 2 joystick di kiri–kanan atas, tombol `RTH` · sakelar `C/N/S` · `Power` + LED baterai, **2 antena pipih hitam mengarah ke atas** dari tepi atas belakang (tanpa clamp HP terpisah & tanpa logo merek).
  - **Landasan rata & tas penuh:** `landing_pad` duduk di atas `tanah_rata` (`y=0`) tanpa tenggelam/*z-fighting*; tas/case menutupi seluruh badan objek terlipat.
- **Bayangan sederhana, mulus & logis:** satu bayangan elips terarah otomatis dari `rakit.py` di atas permukaan meja/tanah (`dekatan = tajam & pekat`, `makin tinggi = lebar & pudar`, **hilang otomatis** di `sungai`, `teknologi`, atau terbang tinggi `y >= 1,15`).
- **Anti-glitch & anti-kedip:** pisahkan permukaan bertumpuk minimal `0,015–0,03` unit (anti *z-fighting*), **jangan** pakai `bening` pada bidang luas (lantai/air/meja), dilarang `sin(c.T * f)` dengan `f > 3` untuk warna/pose/sorot/skala, dan lampu navigasi cukup berdenyut lembut (`≤1,5 Hz`).
- **Baling-baling cepat saat drone terbang:** pisahkan tiap baling-baling di poros motor masing-masing dan putar **cepat & aktif di semua langkah terbang/hover** (`18–28 rad/dtk`); untuk komponen non-baling-baling tetap tenang (`v.transisi=1,35`, `lama_bangun ≥ 1,4`, selisih yaw ≤ ±25°).
- **Gerakan halus:** selalu pakai `induk=...` ketat dan `ease_halus(c.p)` (bukan linear kaku); tanpa merek/logo asli; tanpa konfeti/karakter pemandu.
- **Outro otomatis WanDrone Palembang:** logo + `WanDrone Palembang` + IG `@wan.drone.plg` + TikTok `@wan.drone` + `Follow → ✓ Following` menyatu langsung ke latar video terakhir yang di-blur (tanpa shape kartu besar & tanpa teks berulang).


---

## FILE: `SKILL.md`

---
name: wanvid3
description: "wanvid3 = evolusi wanvid2 (animasi rakit 3D vertikal 9:16, alur Kalau kamu… → Tapi… → Jadi… → Selamat!, SSAA 2×2, GPU h264_nvenc, intro thumbnail 2,65 dtk) dengan latar interaktif sesuai objek cerita (alam, bengkel, kota, teknologi, sungai, siang, studio, grid + reaksi mood cerita) dan outro khas WanDrone Palembang (logo + IG @wan.drone.plg + TikTok @wan.drone + klik Follow). Pakai saat pengguna menyebut wanvid3."
---

# wanvid3 — animasi rakit 3D + latar interaktif + outro WanDrone Palembang

Berbasis mesin **`wanvid2`** (`scripts/rakit.py` + `raster.c` + `intro_thumbnail.py` + `thumb_fyp4.py` + `cek_hasil.py`), ditingkatkan dengan:
1. **Latar interaktif sesuai objek cerita** (parallax 2D multi-lapis mengikuti gerak kamera + partikel/elemen tema + reaksi warna halus saat `Tapi…` / `Selamat!`).
2. **Outro khas WanDrone Palembang (`3,40 dtk`)** dari `scripts/outro_wandrone.py`: menyatu langsung ke latar video terakhir yang di-blur & di-dim (**tanpa kotak besar & tanpa kalimat berulang**), menampilkan logo `assets/avatar.jpg`, **`WanDrone Palembang`**, badge **Instagram `@wan.drone.plg`**, badge **TikTok `@wan.drone`**, serta tombol `Follow → ✓ Following` yang diklik kursor.
3. **Alur naskah dulu** (stop & tunggu koreksi sebelum membuat `stills` / render) agar hemat token.

Folder skill: `~/.gemini/config/skills/wanvid3/`

## Pilihan `tema` Latar Interaktif
Pilih `tema` yang paling cocok dengan objek cerita di `Video(judul, tema="...")`:
| `tema` | Cocok untuk | Elemen interaktif |
|---|---|---|
| `studio` *(bawaan)* | Objek umum / edukasi malam | Malam navy + bintang parallax + cincin orbit + nebula |
| `siang` | Drone luar ruangan / langit cerah | Langit biru + matahari + awan parallax multi-lapis |
| `alam` | Taman, hutan, lapangan, takeoff outdoor | Langit hangat + bukit hijau parallax + serbuk melayang + burung |
| `bengkel` | Perawatan, perbaikan, gimbal, baterai, alat | Studio hangat + sorot lampu meja + garis blueprint + debu halus |
| `kota` | Terbang di kota, gedung, pemetaan, jembatan | Langit senja + siluet gedung parallax + jendela hangat + awan |
| `teknologi` | Sensor, GPS, kalibrasi, firmware, sinyal | Teal-navy + cincin radar berdenyut + node telemetri bergerak |
| `sungai` | Sungai, pantai, jembatan di atas air | Horizon senja + riak air berkilau + awan + burung |
| `grid` | Simulasi teknis / lantai presisi | Grid lantai kotak |

*Reaksi mood cerita (otomatis & halus tanpa kedip):* langkah **`Tapi…`** memberi tint hangat tipis (indikasi masalah), dan langkah **`Selamat!`** memberi pendar emas lembut.

## Input & Aturan VO
| Input | Default |
|---|---|
| Topik | wajib |
| Durasi isi | ≥40 dtk (+2,65 dtk intro + 3,40 dtk outro). Pendek 40–55 dtk (±110–140 kata, 10–13 langkah); panjang 90–106 dtk |
| Bahasa | Indonesia (`bahasa="en"` hanya bila diminta) |
| VO | **Render MP4 hanya SEKALI setelah VO masuk.** |
| Outro | Otomatis: logo `avatar.jpg`, IG `@wan.drone.plg`, TikTok `@wan.drone`, CTA `Follow WanDrone Palembang` |

## Rumus Naskah (`wanvid2`)
- Orang kedua (`kamu`), frasa 2–4 kata dipisah `|`, tandai **satu** `*kata kunci*` per kalimat (kotak kuning).
- Alur: **`Kalau kamu…` → `Tapi…` → `Jadi…`/`Yuk…` → `Itulah…` → `Selamat! Kamu baru saja…`**
- Jangan tulis `Follow WanDrone Palembang!` di `cerita()` (otomatis ada di outro).
- Tulis tanda baca jelas sebelum `|`, hindari singkatan kaku untuk TTS.

## Alur Kerja Ringkas (Hemat Token)
1. **Tahap 1 — Naskah dulu (stop & tunggu koreksi):**
   - Riset fakta singkat, buat folder proyek & salin `scripts/adegan_template.py` → `adegan.py` (pilih `tema` latar interaktif yang pas dengan objek!).
   - Jalankan `python3 adegan.py naskah` dan `python3 adegan.py waktu` (pastikan isi ≥40 dtk).
   - **Kirim naskah ke pengguna dulu** dalam **1 blok kode** siap ElevenLabs (`Multilingual v2, stability ±0,45, speed 1,05–1,10`). **Jangan buat `stills` atau render MP4 sebelum naskah disetujui.**
2. **Tahap 2 — Pratinjau 1× (setelah naskah OK):**
   - Bangun objek detail dengan helper (`kotak_halus`, `kapsul`, `rumah_silinder`, `bubut`, `flens`, `lingkar_baut`, `baut`, `sirip_aksial`, `pelat_nama`, `sudu_lembar`, `roda_gigi`, `sapuan`).
   - Jalankan `python3 adegan.py stills` → baca `sheet.jpg` & `thumbnail_zona_aman.png` sekali.
   - Tautkan ke pengguna dan minta VO bila belum dikirim.
3. **Tahap 3 — Render sekali setelah VO masuk:**
   - `python3 adegan.py render hasil.mp4 --vo vo.mp3 [--tempo 1.15]` *(otomatis GPU `h264_nvenc`, paksa CPU dengan `WANVID_ENCODER=cpu`)*.
   - Validasi 1 perintah: `python3 ~/.gemini/config/skills/wanvid3/scripts/cek_hasil.py hasil.mp4 --vo vo.mp3`
   - Baca `hasil_sheet_final.jpg` sekali.
   - **Wajib langsung sertakan di pesan akhir (masing-masing dalam 1 blok kode siap *copy–paste*):**
     1. **Caption posting singkat** (hook santai + poin ringkas + panah ➡️ + **tanpa emoticon ekspresi** + CTA persis `Follow WanDrone Palembang!` + 4–6 tagar relevan).
     2. **Komentar tersemat** (≤140 karakter, gunakan *"Mau bahas apa lagi?"* + 3 pilihan topik berikutnya).
     3. **Ringkasan teknis 1 paragraf** (durasi, retensi, encoder, LUFS/peak, korelasi VO).

## Aturan Wajib (Konsistensi & Kualitas `wanvid3`)
- Fakta teknis harus benar; jangan mengarang fungsi komponen.
- **Multi-lokasi (`tema` per `Langkah`):** jangan mengunci seluruh video di satu meja! Ganti `tema="bengkel|alam|kota|sungai|teknologi|siang|studio"` langsung di `Langkah(..., tema="...")` (crossfade halus `0,75 dtk` + efek cahaya parallax sesuai tema).
- **Siluet bersih & minim tumpukan kotak:** bangun bodi utama dari **sesedikit mungkin shell halus** (1–2 bodi membulat + aksen penting saja), utamakan `scripts/komponen_halus.py` dan `bubut(..., halus=True)`.
- **Variasi shot & *wide shot* utuh (tanpa terpotong frame):** selang-seling *close-up* (`jarak=6,5–7,5`), *medium shot* (`jarak=8,5–10,5`), dan ***wide shot* (`jarak=11,0–14,5`)**. Saat objek **terbang/zoom-out**, **seluruh bagian objek utama** (mis. keempat ujung baling-baling) wajib masuk utuh di dalam frame. Jika ada **2 objek sekaligus** (mis. drone + remote), posisikan terpisah jelas (kiri–kanan / depan–belakang) tanpa bertumpuk.
- **Standar drone lipat & properti realistis:**
  - **2 sensor depan bulat penuh** (posisi `z` melewati *bevel* bodi, jangan tampak setengah lingkaran).
  - **Perut drone** (`perut_drone`) memanjang melindungi belakang ruang gimbal; **gimbal 1 kamera 3-axis** proporsional (ring emas, kaca, pupil, motor roll & pitch).
  - **4 lampu navigasi** di ujung tiap lengan (**depan=merah, belakang=hijau**, kedip tenang `~1,6 Hz`).
  - **Urutan lipat/buka & baling-baling:** buka lengan **depan dulu → belakang** sebelum terbang; saat masuk tas wajib **sudah terlipat penuh** (lengan belakang ***twist-fold* `rx=±180°`** sehingga motor & baling-baling menghadap **ke bawah**). Baling-baling 2 bilah ikut melipat sejajar lengan dengan `tip_*` menempel rapat (tanpa celah putus) dan selalu berada di **ujung terjauh dari motor**.
  - **Tutup gimbal kubah melengkung halus** (`bubut(..., seg=32, halus=True)`, **bukan kotak**), menutup 100% gimbal & lensa **tanpa memotong bagian atas gimbal**, lengkap dengan pengait *snap-latch* atas, bawah & samping di permukaan luar; lepas dengan **unclip bawah → miring maju-bawah**.
  - **Remote RC layar menyatu** (*Smart Controller*): bodi abu-abu membulat, layar besar menyatu di bawah, 2 joystick di kiri–kanan atas, tombol `RTH` · sakelar `C/N/S` · `Power` + LED baterai, **2 antena pipih hitam mengarah ke atas** dari tepi atas belakang (tanpa clamp HP terpisah & tanpa logo merek).
  - **Landasan rata & tas penuh:** setiap *landing pad* duduk di atas `tanah_rata` (`y=0`) tanpa tenggelam / *z-fighting*. Tas/case wajib **menutupi seluruh badan objek terlipat** tanpa ada bagian yang menembus keluar.
- **Bayangan sederhana, mulus & logis:** satu bayangan elips terarah di **atas permukaan meja/tanah** (`fy=0,045`/`0,004`, searah cahaya `kanan-atas-depan`) dari *bounding box* objek utama — **semakin dekat ke lantai semakin jelas/tajam/pekat** (`blur=4`, `α=0,52`), **semakin tinggi semakin melebar/kabur/pudar** (`blur=18`, `α→0`), dan **hilang otomatis** di `sungai`/laut terbuka, `teknologi`, atau saat terbang tinggi (`y >= 1,15`).
- **Sambungan eksak & parent-child ketat:** semua lengan/sendi dihitung dari titik pangkal ke poros motor tanpa celah; gunakan `induk=...` ketat dan `ease_halus(c.p)` (bukan gerak linear kaku).
- **Variasi `fokus` & label:** campur two-shot, wide shot (`None`), dan x-ray (`c.tembus`); setiap komponen baru berlabel chip (`y=430–940`) dan caption (`y=150–380`) dengan 1 kata kunci kuning per kalimat.
- **Anti-glitch & anti-kedip pada objek:**
  - Pisahkan tiap permukaan bertumpuk minimal `0,015–0,03` unit agar tidak terjadi *z-fighting* / kedip.
  - **Dilarang** memakai `bening` pada bidang luas (air/sungai/lantai/meja) karena pola dithering Bayer berkedip saat kamera bergerak.
  - **Dilarang** kedip/getar frekuensi tinggi (`sin(c.T * f)` dengan `f > 3` untuk `c.warna`, `c.pose`, `c.sorot`, atau `skala`) dan hindari ganti `fokus` bolak-balik di tiap frasa pendek.
  - Lampu navigasi cukup **denyut lembut** (`≤1,5 Hz`, bukan kedip biner kasar/strobo).
- **Baling-baling drone wajib berputar cepat saat terbang:** pisahkan tiap baling-baling sebagai child terpisah (`induk="piv_*"` / poros motor) dan pastikan berputar **cepat & aktif di semua langkah saat drone terbang/hover** (`18–28 rad/dtk`, opsional ditambah efek cakram putar tipis agar terasa kencang & mulus). Untuk komponen mekanik non-baling-baling, jaga gerak tetap tenang (`v.transisi = 1.35`, `lama_bangun ≥ 1.4`, selisih yaw ≤ ±25°, rotasi ≤ 2,1 rad/dtk). Tanpa merek/logo asli; tanpa konfeti/karakter pemandu.
- **Outro bersih:** langsung menyatu ke latar video terakhir yang di-blur (**tanpa shape kartu besar & tanpa teks berulang**), menampilkan logo `assets/avatar.jpg`, `WanDrone Palembang`, IG `@wan.drone.plg`, TikTok `@wan.drone`, dan tombol `Follow → ✓ Following`.


---

## FILE: `references/detail_desain.md`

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


---

## FILE: `scripts/adegan_template.py`

```python
"""Template ringkas adegan wanvid3 — multi-lokasi, bentuk lengkung halus, efek cahaya parallax, outro WanDrone."""
import sys, math
import numpy as np

sys.path.insert(0, "/home/rwanda/.gemini/config/skills/wanvid3/scripts")
from rakit import *
from komponen_halus import (
    ease_halus, ease_out_kubik, ease_back_halus,
    bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
    tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
)

# Tema awal (bisa diganti per Langkah lewat Langkah(..., tema="alam|kota|sungai|bengkel|teknologi|siang|studio"))
v = Video("NAMA BENDA", tema="bengkel", bahasa="id")
v.judul_thumb = "Rakit *NAMA BENDA*|dari nol!"
v.chip_thumb = ("Cara kerja nama benda", "simpel!")
v.transisi = 1.35

# ---------------------------------------------------------------- alas & properti lingkungan (tidak mengambang)
# v.tambah("alas_meja", kotak_halus(7.8, 0.14, 7.2), "besi", pos=(0, -0.07, 0), kilap=0.14)
# v.tambah("pohon_l", pohon_halus(2.2), "hijau_tua", pos=(-3.2, 0, -2.5), kilap=0.05)

# ---------------------------------------------------------------- komponen 3D utama (utamakan bentuk lengkung halus!)
# v.tambah("badan", bodi_aerodinamis(1.1, 0.42, 1.6), "baja", pos=(0, 0.72, 0), kilap=0.45)

# ---------------------------------------------------------------- cerita multi-lokasi (10–13 langkah, isi >= 40 dtk)
v.cerita(
    Langkah("Kalau kamu ... | *komponen awal* ... | kamu sudah membuat ... .",
            Kam((0, 0.65, 0), (26, 38), 18, 7.8, fov=32),
            tema="bengkel", baru=[], sendiri=1, fokus=[None, None, None]),
    Langkah("Tapi ... | masalah *...* .",
            Kam((0, 0.72, 0), (34, 22), 16, 8.2, fov=32),
            tema="alam", fokus=[None, None]),
    Langkah("Jadi ... | *solusi* ... .",
            Kam((0, 0.75, 0), (22, 36), 18, 8.6, fov=32),
            tema="teknologi", fokus=[None, None]),
    Langkah("Selamat! | Kamu baru saja membuat | *NAMA BENDA*!",
            Kam((0, 0.80, 0), (30, 14), (16, 20), 9.0, fov=32),
            tema="sungai", selamat=True),
)

if __name__ == "__main__":
    utama(v)
```


---

## FILE: `scripts/komponen_halus.py`

```python
"""komponen_halus.py — Pustaka bentuk 3D lengkung halus & easing alami untuk wanvid3.

Tujuan: menghindari bentuk "melulu kotak" dan gerakan linear kaku.
Pemakaian di adegan.py:
    from komponen_halus import (
        ease_halus, ease_out_kubik, ease_back_halus,
        bodi_aerodinamis, lengan_taper, blower_pir, kain_lembut,
        tas_empuk, pohon_halus, bukit_kecil, gedung_kota,
    )
"""
import math
import numpy as np
from rakit import Mesh, bubut, gabung, kotak_halus, silinder


# ---------------------------------------------------------------- Easing alami
def ease_halus(p: float) -> float:
    """Smoothstep kubik 0..1 (tenang di awal & akhir, tanpa hentakan)."""
    x = max(0.0, min(1.0, float(p)))
    return x * x * (3.0 - 2.0 * x)


def ease_out_kubik(p: float) -> float:
    x = max(0.0, min(1.0, float(p)))
    return 1.0 - (1.0 - x) ** 3


def ease_back_halus(p: float, s: float = 1.25) -> float:
    x = max(0.0, min(1.0, float(p))) - 1.0
    return 1.0 + (s + 1.0) * x ** 3 + s * x ** 2


# ---------------------------------------------------------------- Helper mesh lengkung
def bodi_aerodinamis(sx=0.95, sy=0.38, sz=1.55, seg=28):
    """Badan drone/kendaraan aerodinamis halus (bukan balok) dari profil bubut elipsoidal."""
    prof = []
    for k in range(13):
        u = k / 12.0
        a = (u - 0.5) * math.pi
        r = max(0.02, math.cos(a) ** 0.72)
        y = math.sin(a) * 0.5
        prof.append((r, y))
    m = bubut(prof, seg=seg, halus=True).putar(rx=90).skala(sx * 0.52, sy * 0.52, sz)
    P = m.P.copy()
    P[:, :, 1] = np.where(P[:, :, 1] < 0, P[:, :, 1] * 0.78, P[:, :, 1])
    return Mesh(P, m.N.copy(), m.UV.copy())


def lengan_taper(panjang=1.25, r_pangkal=0.095, r_ujung=0.062, seg=20):
    """Lengan silinder meruncing halus (sepanjang sumbu X)."""
    return bubut([(r_pangkal, -panjang / 2), (r_ujung, panjang / 2)], seg=seg, halus=True).putar(rz=-90).skala(1.0, 0.85, 1.0)


def blower_pir(skala=1.0, seg=28):
    """Bola air blower karet berbentuk pir organik (lebih realistis dari kapsul)."""
    prof = [
        (0.02, -0.32), (0.14, -0.28), (0.23, -0.18),
        (0.25, -0.05), (0.20, 0.08), (0.11, 0.20),
        (0.055, 0.28), (0.045, 0.34),
    ]
    return bubut([(r * skala, y * skala) for r, y in prof], seg=seg, halus=True)


def kain_lembut(sx=0.62, sz=0.50, tinggi_lipat=0.045, nx=14, nz=12):
    """Kain microfiber tipis dengan lipatan gelombang lembut."""
    def _h(x, z):
        return tinggi_lipat * (math.sin(x * 7.5 + z * 3.0) * 0.65 + math.cos(z * 6.0 - x * 2.5) * 0.35)

    def _tri(p0, p1, p2):
        a, b, c = np.array(p0, np.float32), np.array(p1, np.float32), np.array(p2, np.float32)
        n = np.cross(b - a, c - a)
        ln = np.linalg.norm(n) + 1e-9
        return (a, b, c), n / ln

    Ps, Ns = [], []
    thick = 0.022
    for iz in range(nz - 1):
        z0 = (iz / (nz - 1) - 0.5) * sz
        z1 = ((iz + 1) / (nz - 1) - 0.5) * sz
        for ix in range(nx - 1):
            x0 = (ix / (nx - 1) - 0.5) * sx
            x1 = ((ix + 1) / (nx - 1) - 0.5) * sx
            q00, q10 = [x0, _h(x0, z0), z0], [x1, _h(x1, z0), z0]
            q01, q11 = [x0, _h(x0, z1), z1], [x1, _h(x1, z1), z1]
            for p0, p1, p2 in ((q00, q01, q11), (q00, q11, q10)):
                t, n = _tri(p0, p1, p2)
                Ps.append(t); Ns.append([n, n, n])
            b00, b10 = [x0, q00[1] - thick, z0], [x1, q10[1] - thick, z0]
            b01, b11 = [x0, q01[1] - thick, z1], [x1, q11[1] - thick, z1]
            for p0, p1, p2 in ((b00, b11, b01), (b00, b10, b11)):
                t, n = _tri(p0, p1, p2)
                Ps.append(t); Ns.append([n, n, n])
    return Mesh(np.array(Ps, np.float32), np.array(Ns, np.float32))


def tas_empuk(sx=2.3, sy=0.72, sz=1.65):
    """Casing tas drone dengan sudut membulat lembut (bukan balok tajam)."""
    return kotak_halus(sx, sy, sz, r=min(sx, sy, sz) * 0.22)


def bukit_kecil(r=1.8, h=0.55, seg=24):
    """Gundukan tanah/rumput halus untuk adegan outdoor alam."""
    prof = [(max(0.02, r * math.cos(a)), h * math.sin(a)) for a in np.linspace(0.0, math.pi * 0.49, 8)]
    return bubut(prof, seg=seg, halus=True)


def pohon_halus(tinggi=2.2, r_tajuk=0.68, seg=20):
    """Pohon outdoor sederhana (batang silinder + tajuk bertingkat lembut)."""
    batang = silinder(0.11, tinggi * 0.46, seg=12).geser(0, tinggi * 0.23, 0)
    t1 = bubut([(0.02, 0.0), (r_tajuk, 0.05), (r_tajuk * 0.55, tinggi * 0.30), (0.02, tinggi * 0.48)],
               seg=seg, halus=True).geser(0, tinggi * 0.38, 0)
    t2 = bubut([(0.02, 0.0), (r_tajuk * 0.78, 0.04), (r_tajuk * 0.42, tinggi * 0.25), (0.02, tinggi * 0.40)],
               seg=seg, halus=True).geser(0, tinggi * 0.62, 0)
    return gabung(batang, t1, t2)


def gedung_kota(w=1.2, d=1.2, h=3.2):
    """Siluet gedung bertingkat ringan untuk latar kota/pemetaan."""
    bawah = kotak_halus(w, h * 0.78, d, r=min(w, d) * 0.08).geser(0, h * 0.39, 0)
    atas = kotak_halus(w * 0.76, h * 0.22, d * 0.76, r=min(w, d) * 0.07).geser(0, h * 0.89, 0)
    return gabung(bawah, atas)
```


---

## FILE: `scripts/outro_wandrone.py`

```python
#!/usr/bin/env python3
"""wanvid3 — Outro khas WanDrone Palembang (3,4 dtk) tanpa kotak besar & tanpa teks berulang.

Menyatu langsung ke latar video terakhir yang di-blur & di-dim:
- Logo (assets/avatar.jpg) dengan cincin gradien
- Judul: WanDrone Palembang (tanpa duplikasi kalimat)
- Badge vektor Instagram @wan.drone.plg & TikTok @wan.drone
- Tombol Follow -> Following (animasi kursor klik + riak)
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")
FONT_BOLD = os.path.join(ASSETS, "Poppins-Bold.ttf")
FONT_MED = os.path.join(ASSETS, "Poppins-Medium.ttf")
DEFAULT_AVATAR = os.path.join(ASSETS, "avatar.jpg")

OUTRO = 3.40
T_CLICK = 1.65
T_DONE = 1.78

DEEP = (13, 20, 48)
CREAM = (255, 248, 226)
YEL = (255, 225, 53)
MINT = (82, 242, 198)
NAVY_BTN = (14, 22, 52)
WHITE_SAFE = (255, 255, 255)


def _cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def _e_io(x):
    x = _cl(x)
    return x * x * (3 - 2 * x)


def _e_out(x):
    x = _cl(x)
    return 1 - (1 - x) ** 3


def _e_back(x):
    x = _cl(x)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def _fade(img: Image.Image, k: float) -> Image.Image:
    out = img.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v * _cl(k))))
    return out


def _paste_scaled(dst: Image.Image, src: Image.Image, cx: float, cy: float, sc: float, alpha: float = 1.0):
    if sc <= 0.02 or alpha <= 0.01:
        return
    nw, nh = max(1, int(round(src.width * sc))), max(1, int(round(src.height * sc)))
    im = src.resize((nw, nh), Image.BILINEAR)
    if alpha < 0.99:
        im = _fade(im, alpha)
    dst.alpha_composite(im, (int(round(cx - nw / 2)), int(round(cy - nh / 2))))


def _load_avatar(path: str | None) -> Image.Image:
    p = path if (path and os.path.exists(path)) else DEFAULT_AVATAR
    im = Image.open(p).convert("RGB")
    w, h = im.size
    s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))


def _make_avatar_ring(av: Image.Image, size: int = 172) -> Image.Image:
    S = 3
    D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
    u = np.clip(((xx - D / 2) * 0.7 + (yy - D / 2) * 0.7) / D + 0.5, 0, 1)[..., None]
    c0 = np.array([255, 225, 53.0])
    c1 = np.array([221, 42, 123.0])
    c2 = np.array([37, 244, 238.0])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    ring = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D, D), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([0, 0, D - 1, D - 1], fill=255)
    pad_ring = 9 * S
    md.ellipse([pad_ring, pad_ring, D - pad_ring - 1, D - pad_ring - 1], fill=0)
    ring.putalpha(m)
    im.alpha_composite(ring)

    inner = D - 26 * S
    ph = av.resize((inner, inner), Image.LANCZOS).convert("RGBA")
    pm = Image.new("L", (inner, inner), 0)
    ImageDraw.Draw(pm).ellipse([0, 0, inner - 1, inner - 1], fill=255)
    ph.putalpha(pm)
    im.alpha_composite(ph, (13 * S, 13 * S))
    return im.resize((size, size), Image.LANCZOS)


def _icon_instagram(size: int = 44) -> Image.Image:
    S = 3
    D = size * S
    yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
    u = np.clip((xx + (D - yy)) / (2 * D), 0, 1)[..., None]
    c0 = np.array([253, 189, 53.0])
    c1 = np.array([225, 48, 108.0])
    c2 = np.array([131, 58, 180.0])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    bg = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D, D), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, D - 1, D - 1], radius=int(D * 0.28), fill=255)
    bg.putalpha(m)
    d = ImageDraw.Draw(bg)
    p = int(D * 0.20)
    lw = max(3, int(D * 0.085))
    d.rounded_rectangle([p, p, D - p, D - p], radius=int(D * 0.18), outline=(255, 255, 255, 255), width=lw)
    r = int(D * 0.15)
    d.ellipse([D // 2 - r, D // 2 - r, D // 2 + r, D // 2 + r], outline=(255, 255, 255, 255), width=lw)
    dr = int(D * 0.05)
    dx, dy = int(D * 0.69), int(D * 0.31)
    d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=(255, 255, 255, 255))
    return bg.resize((size, size), Image.LANCZOS)


def _icon_tiktok(size: int = 44) -> Image.Image:
    S = 3
    D = size * S
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, D - 1, D - 1], radius=int(D * 0.28), fill=(16, 16, 22, 255),
                        outline=(255, 255, 255, 70), width=2 * S)

    def draw_note(ox, oy, col):
        cx = D * 0.50 + ox
        stem_w = max(4, int(D * 0.11))
        d.rectangle([cx, D * 0.22 + oy, cx + stem_w, D * 0.65 + oy], fill=col)
        r = D * 0.14
        d.ellipse([cx - r * 1.45, D * 0.52 + oy, cx + stem_w * 0.85, D * 0.52 + 2 * r + oy], fill=col)
        d.pieslice([cx - stem_w * 0.2, D * 0.10 + oy, cx + D * 0.30, D * 0.44 + oy], start=25, end=145, fill=col)

    off = D * 0.032
    draw_note(-off, -off * 0.6, (37, 244, 238, 255))
    draw_note(off, off * 0.6, (254, 44, 85, 255))
    draw_note(0, 0, (255, 255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)


def _make_pill(icon: Image.Image, label: str, handle: str, width: int = 460, height: int = 76) -> Image.Image:
    S = 2
    im = Image.new("RGBA", (width * S, height * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(
        [0, 0, width * S - 1, height * S - 1],
        radius=38 * S,
        fill=(14, 20, 44, 155),
        outline=(255, 248, 226, 115),
        width=2 * S,
    )
    im = im.resize((width, height), Image.LANCZOS)
    im.alpha_composite(icon, (18, (height - icon.height) // 2))
    d = ImageDraw.Draw(im)
    f_lbl = ImageFont.truetype(FONT_MED, 16)
    f_hnd = ImageFont.truetype(FONT_BOLD, 27)
    tx = 18 + icon.width + 18
    d.text((tx, height // 2 - 14), label, font=f_lbl, fill=(255, 248, 226, 195), anchor="lm")
    d.text((tx, height // 2 + 11), handle, font=f_hnd, fill=(255, 255, 255, 255), anchor="lm")
    return im


def _make_btn(following: bool, w: int = 246, h: int = 66) -> Image.Image:
    S = 3
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fill = (*CREAM, 58) if following else (*YEL, 255)
    outline = (*CREAM, 170) if following else (16, 16, 20, 255)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=33 * S, fill=fill, outline=outline, width=3 * S)
    im = im.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_BOLD, 28)
    if following:
        tw = f.getlength("Following")
        x = (w - (tw + 38)) / 2
        d.line([(x, h / 2), (x + 9, h / 2 + 9), (x + 25, h / 2 - 9)], fill=(*MINT, 255), width=4, joint="curve")
        d.text((x + 38, h / 2), "Following", font=f, fill=(*CREAM, 255), anchor="lm")
    else:
        d.text((w / 2, h / 2), "Follow", font=f, fill=(*NAVY_BTN, 255), anchor="mm")
    return im


def _make_cursor() -> Image.Image:
    S = 4
    im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0))
    pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S))
    im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255),
                               outline=(*DEEP, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)


class OutroWanDrone:
    """Outro bersih menyatu ke latar video (tanpa shape kartu besar & tanpa teks duplikat)."""

    def __init__(self, profil=None, W: int = 720, H: int = 1280):
        profil = profil or {}
        self.W, self.H = W, H
        self.sc = W / 720.0
        self.brand = profil.get("nama", "WanDrone Palembang")
        ig = profil.get("instagram", profil.get("username", "wan.drone.plg")).lstrip("@")
        tt = profil.get("tiktok", "wan.drone").lstrip("@")
        logo_path = profil.get("foto") or None

        av = _load_avatar(logo_path)
        self.avatar = _make_avatar_ring(av, int(176 * self.sc))
        pw = int(460 * self.sc)
        ph = int(76 * self.sc)
        ic = int(46 * self.sc)
        self.pill_ig = _make_pill(_icon_instagram(ic), "Instagram", f"@{ig}", pw, ph)
        self.pill_tt = _make_pill(_icon_tiktok(ic), "TikTok", f"@{tt}", pw, ph)
        self.btn_f = _make_btn(False, int(246 * self.sc), int(66 * self.sc))
        self.btn_g = _make_btn(True, int(246 * self.sc), int(66 * self.sc))
        self.cur = _make_cursor()
        self.f_brand = ImageFont.truetype(FONT_BOLD, int(46 * self.sc))

    def _backdrop(self, base: Image.Image, tl: float) -> Image.Image:
        b = _e_io(tl / 0.45)
        img = base.filter(ImageFilter.GaussianBlur(10 * b)) if b > 0.05 else base.copy()
        z = 1.0 + 0.07 * _cl(tl / OUTRO)
        if z > 1.001:
            img = img.transform(
                (self.W, self.H),
                Image.AFFINE,
                (1 / z, 0, self.W / 2 - self.W / 2 / z, 0, 1 / z, self.H / 2 - self.H / 2 / z),
                Image.BILINEAR,
            )
        arr = np.asarray(img, np.float32)
        arr = arr * (1 - 0.56 * b) + np.array(DEEP, np.float32) * (0.56 * b)
        yb = -180 + (self.H + 360) * _cl(tl / OUTRO)
        band = np.exp(-((np.arange(self.H) - yb) / (160.0 * self.sc)) ** 2)[:, None, None]
        arr += band * 20.0
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

    def frame(self, base_rgb, tl: float) -> np.ndarray:
        base = Image.fromarray(base_rgb.astype(np.uint8)).convert("RGB") if isinstance(base_rgb, np.ndarray) else base_rgb.convert("RGB")
        W, H, s = self.W, self.H, self.sc
        im = self._backdrop(base, tl)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)

        cx, cy = W // 2, int(H * 0.48)

        # Logo bundar langsung menyatu di atas latar video (tanpa kotak besar)
        av_sc = _e_back((tl - 0.10) / 0.38)
        if av_sc > 0.02:
            _paste_scaled(L, self.avatar, cx, cy - int(200 * s), av_sc, _cl((tl - 0.10) / 0.2))

        # Satu judul brand saja (tanpa pengulangan kalimat)
        ta = _e_out((tl - 0.28) / 0.28)
        if ta > 0.01:
            d.text((cx, cy - int(76 * s)), self.brand, font=self.f_brand,
                   fill=(*WHITE_SAFE, int(255 * ta)), anchor="mm",
                   stroke_width=max(2, int(4 * s)), stroke_fill=(12, 16, 36, int(235 * ta)))

        # Pill Instagram & TikTok transparan ringan
        ig_a = _e_back((tl - 0.44) / 0.32)
        if ig_a > 0.02:
            _paste_scaled(L, self.pill_ig, cx, cy + int(16 * s), ig_a, _cl((tl - 0.44) / 0.2))

        tt_a = _e_back((tl - 0.58) / 0.32)
        if tt_a > 0.02:
            _paste_scaled(L, self.pill_tt, cx, cy + int(112 * s), tt_a, _cl((tl - 0.58) / 0.2))

        # Tombol Follow -> Following + animasi kursor klik
        by = cy + int(222 * s)
        bk = _e_back((tl - 0.74) / 0.28)
        press = 0.93 if T_CLICK <= tl < T_CLICK + 0.16 else 1.0
        fol = 1.0 - _e_io((tl - T_DONE) / 0.18)
        btn = Image.new("RGBA", self.btn_f.size, (0, 0, 0, 0))
        if fol > 0.01:
            btn.alpha_composite(_fade(self.btn_f, fol))
        if fol < 0.99:
            btn.alpha_composite(_fade(self.btn_g, 1.0 - fol))
        if bk > 0.02:
            _paste_scaled(L, btn, cx, by, bk * press, _cl((tl - 0.74) / 0.18))

        if T_CLICK <= tl < T_CLICK + 0.35:
            u = (tl - T_CLICK) / 0.35
            r = int((14 + 54 * _e_out(u)) * s)
            rd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(rd).ellipse([cx - r, by - r, cx + r, by + r],
                                       outline=(*YEL, int(230 * (1 - u))), width=max(2, int(3 * s)))
            L.alpha_composite(rd)

        if 0.95 <= tl < 2.55:
            tgt = (cx + int(26 * s), by + int(6 * s))
            st = (W * 0.85, H * 0.88)
            if tl < T_CLICK:
                u = _e_io((tl - 0.95) / (T_CLICK - 0.95))
                ctl = (W * 0.72, H * 0.74)
                px = (1 - u) ** 2 * st[0] + 2 * (1 - u) * u * ctl[0] + u * u * tgt[0]
                py = (1 - u) ** 2 * st[1] + 2 * (1 - u) * u * ctl[1] + u * u * tgt[1]
            elif tl < T_DONE:
                px, py = tgt
            else:
                u = _e_io((tl - T_DONE) / 0.75)
                px, py = tgt[0] + 38 * u * s, tgt[1] + 48 * u * s
            ca = _cl((tl - 0.95) / 0.2) * (_cl((2.55 - tl) / 0.45) if tl > T_DONE else 1.0)
            ks = (0.88 if T_CLICK <= tl < T_CLICK + 0.14 else 1.0) * s
            cs = self.cur.resize((max(1, int(50 * ks)), max(1, int(56 * ks))), Image.BILINEAR)
            _paste_scaled(L, cs, px + 18 * ks, py + 22 * ks, 1.0, ca)

        im.alpha_composite(L)
        return np.asarray(im.convert("RGB"), np.uint8)
```


---

## FILE: `scripts/intro_thumbnail.py`

```python
#!/usr/bin/env python3
"""fyp - intro thumbnail di awal video (thumbnail jadi bagian video, tidak perlu unduh PNG).

Urutan (total INTRO = 2,65 dtk, semua konstanta bisa disetel):
  0,00        thumbnail 9x16 penuh (frame pertama = cover Reels)
  0,10-0,70   kursor muncul dan meluncur pelan ke pojok KIRI-ATAS blok judul
  0,70        KLIK (SFX klik mouse) + riak
  0,70-1,40   kursor MENYERET ke pojok KANAN-BAWAH blok judul: terbentuk SATU kotak biru transparan
              yang menyeleksi (ngeblok) seluruh tulisan judul
  1,40-2,40   JEDA 1 dtk: kotak biru ditahan (berdenyut halus), teks tetap terbaca
  2,40        WHOOSH (SFX) + thumbnail meluncur ke atas dan memudar, video asli sudah ada di bawahnya
  2,65        video asli berjalan (t_video = 0)

Pemakaian:
  python3 make_thumbnail.py ... --out thumb.png --meta thumb_meta.json
  from intro_thumbnail import Intro, INTRO, T_CLICK, T_DRAG_END, T_WHOOSH
  intro = Intro("thumb.png", "thumb_meta.json", 720, 1280)
  img = intro.frame(t, under_rgb_array_or_None)      # t dalam detik 0..INTRO, hasil: PIL RGB
SFX: klik mouse di T_CLICK, pop halus di T_DRAG_END, whoosh di T_WHOOSH (lihat SKILL.md).
"""
import json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

INTRO, T_APPEAR, T_CLICK, T_DRAG_END, T_WHOOSH = 2.65, 0.10, 0.70, 1.40, 2.40
BLUE = (38, 132, 255)

def _cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def _e_io(x): x = _cl(x); return x * x * (3 - 2 * x)
def _e_out(x): x = _cl(x); return 1 - (1 - x) ** 3
def _comp(dst, src, x, y):
    x, y = int(x), int(y); w, h = src.size
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, dst.size[0]), min(y + h, dst.size[1])
    if x1 > x0 and y1 > y0: dst.alpha_composite(src.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
def _fade(img, k):
    out = img.copy(); out.putalpha(out.getchannel("A").point(lambda v: int(v * _cl(k)))); return out

def make_cursor():
    S = 4; im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0)); pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S)); im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255), outline=(13, 20, 48, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)

class Intro:
    def __init__(self, thumb_png, meta_json, W=720, H=1280):
        self.W, self.H = W, H
        self.thumb = Image.open(thumb_png).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
        meta = json.load(open(meta_json)); s = W / meta["width"]
        ls = [(l["x0"] * s, l["y0"] * s, l["x1"] * s, l["y1"] * s) for l in meta["lines"]]
        pad = 12
        self.tl = (min(l[0] for l in ls) - pad, min(l[1] for l in ls) - pad); self.br = (max(l[2] for l in ls) + pad, max(l[3] for l in ls) + pad)
        self.cur = make_cursor(); self.begin = (W * 0.86, H * 0.80)

    def frame(self, t, under=None):
        W, H = self.W, self.H; L = self.thumb.copy(); tl, br = self.tl, self.br
        p = _e_io((t - T_CLICK) / (T_DRAG_END - T_CLICK))
        if t >= T_CLICK:
            sel = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sel)
            x1 = tl[0] + (br[0] - tl[0]) * p; y1 = tl[1] + (br[1] - tl[1]) * p
            pulse = 1.0 + (0.12 * math.sin((t - T_DRAG_END) * 2 * math.pi * 1.5) if t > T_DRAG_END else 0)
            if x1 - tl[0] > 2 and y1 - tl[1] > 2:
                d.rounded_rectangle([tl[0], tl[1], x1, y1], radius=10, fill=(*BLUE, int(88 * pulse)), outline=(*BLUE, 240), width=3)
            if p >= 0.999:
                for cx, cy in ((tl[0], tl[1]), (br[0], tl[1]), (tl[0], br[1]), (br[0], br[1])):
                    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255, 255), outline=(*BLUE, 255), width=3)
            L.alpha_composite(sel)
        if t >= T_APPEAR:
            if t < T_CLICK:
                u = _e_io((t - T_APPEAR) / (T_CLICK - T_APPEAR)); a, b, c = self.begin, tl, (self.W * 0.5, self.H * 0.62)
                pos = ((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1])
            elif t < T_DRAG_END: pos = (tl[0] + (br[0] - tl[0]) * p, tl[1] + (br[1] - tl[1]) * p)
            else:
                k = (t - T_DRAG_END); pos = (br[0] + 5 * math.sin(k * 3.0), br[1] + 4 * math.sin(k * 2.2))
            ks = 0.88 if T_CLICK <= t < T_CLICK + 0.12 else 1.0
            cs = self.cur.resize((int(50 * ks), int(56 * ks)), Image.BILINEAR)
            _comp(L, _fade(cs, _cl((t - T_APPEAR) / 0.15)), pos[0] - 4 * ks, pos[1] - 2 * ks)
            if T_CLICK <= t < T_CLICK + 0.3:
                u = (t - T_CLICK) / 0.3; r = int(6 + 36 * _e_out(u)); rd = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(rd).ellipse([tl[0] - r, tl[1] - r, tl[0] + r, tl[1] + r], outline=(*BLUE, int(230 * (1 - u))), width=3); L.alpha_composite(rd)
        k = 1 + 0.02 * _cl(t / T_WHOOSH)
        if k > 1.0005: L = L.transform((W, H), Image.AFFINE, (1 / k, 0, W / 2 - W / 2 / k, 0, 1 / k, H / 2 - H / 2 / k), Image.BILINEAR)
        if t >= T_WHOOSH:
            u = _e_io((t - T_WHOOSH) / (INTRO - T_WHOOSH)); out = (Image.fromarray(under).convert("RGBA") if under is not None else Image.new("RGBA", (W, H), (13, 20, 48, 255)))
            _comp(out, _fade(L, 1 - u), 0, -int(420 * u)); return out.convert("RGB")
        return L.convert("RGB")
```


---

## FILE: `scripts/thumb_fyp4.py`

```python
#!/usr/bin/env python3
"""fyp - thumbnail cover Reels 9x16 (1080x1920), aman dari crop kisi Instagram.

Pemakaian:
  python3 make_thumbnail.py --lines "Internet itu|ternyata lewat|dasar laut!" --kw "dasar laut!" \
      --chip-label "Cara kerja internet" --chip-value "simpel!" \
      --stamp1 "95% data" --stamp2 "lewat kabel laut" --scene sea --out thumbnail_reels_9x16.png

--lines  : 2-3 baris judul dipisah '|' (maks ±14 huruf per baris, Poppins Bold 104)
--kw     : kata kunci yang diberi kotak kuning (harus utuh berada dalam SATU baris; sertakan tanda baca)
--scene  : sea | globe | xray | motor | ebike | promo | laser | none  (preset ilustrasi). Untuk topik lain, tambah fungsi scene_xxx(im, rng) yang
           menggambar adegan utama video di area y 960-1500 lalu daftarkan di SCENES.
--preview: simpan pratinjau dengan bingkai crop (merah 3:4 profil, hijau 4:5, biru 1:1)
Ketergantungan: Pillow, numpy. Font: Poppins (Bold/Medium/Italic).
"""
import argparse, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221)
DEEP = (13, 20, 48); NAVY2 = (57, 68, 110); CYAN = (110, 200, 255); MOON = (247, 215, 167)
import os as _os
_A = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "assets")
FD = _os.path.join(_A, "Poppins-") if _os.path.exists(_os.path.join(_A, "Poppins-Medium.ttf")) else "/usr/share/fonts/truetype/google-fonts/Poppins-"
def F(s, k="Bold"): return ImageFont.truetype(f"{FD}{k}.ttf", s)

def glow(layer, radius, strength, tint=None):
    g = layer.filter(ImageFilter.GaussianBlur(radius))
    if tint:
        a = g.getchannel("A"); g = Image.new("RGBA", g.size, (*tint, 0)); g.putalpha(a)
    g.putalpha(g.getchannel("A").point(lambda v: min(255, int(v * strength))))
    o = Image.new("RGBA", layer.size, (0, 0, 0, 0)); o.alpha_composite(g); o.alpha_composite(layer); return o

def background(rng, tema="studio"):
    t = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    if tema == "siang":
        top = np.array((31, 92, 168), np.float32); bot = np.array((142, 198, 240), np.float32)
        arr = np.zeros((H, W, 3), np.float32)
        for c in range(3): arr[:, :, c] = top[c] * (1 - t) + bot[c] * t
        im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
        # matahari cerah
        sun = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sun)
        sd.ellipse((920 - 58, 330 - 58, 920 + 58, 330 + 58), fill=(255, 232, 152, 255))
        im.alpha_composite(glow(sun, 42, 0.9, (255, 236, 170)))
        # awan lembut di thumbnail
        cd = ImageDraw.Draw(im)
        for cx, cy, sk in ((180, 250, 1.0), (800, 820, 1.15), (210, 940, 0.9)):
            for dx, dy, rx, ry in ((-38, 10, 42, 26), (0, -8, 56, 36), (44, 12, 38, 24)):
                x0, y0 = int(cx + (dx - rx) * sk), int(cy + (dy - ry) * sk)
                x1, y1 = int(cx + (dx + rx) * sk), int(cy + (dy + ry) * sk)
                cd.ellipse((x0, y0, x1, y1), fill=(248, 251, 255, 225))
        return im
    top = np.array((10, 16, 42), np.float32); bot = np.array((60, 72, 118), np.float32)
    arr = np.zeros((H, W, 3), np.float32)
    for c in range(3): arr[:, :, c] = top[c] * (1 - t) + bot[c] * t
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    for _ in range(170):
        x = int(rng.integers(0, W)); y = int(rng.integers(0, 1100)); r = int(rng.integers(1, 4)); a = int(rng.integers(90, 230))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(*CREAM, a))
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
    md.ellipse((930 - 52, 345 - 52, 930 + 52, 345 + 52), fill=(*MOON, 255))
    md.ellipse((912 - 11, 330 - 11, 912 + 11, 330 + 11), fill=(228, 196, 150, 255)); md.ellipse((945 - 7, 365 - 7, 945 + 7, 365 + 7), fill=(228, 196, 150, 255))
    im.alpha_composite(glow(m, 30, 0.8, MOON)); return im

def scene_sea(im, rng, stamp):
    d = ImageDraw.Draw(im); S = 1100
    d.rectangle((0, S, W, H), fill=(20, 52, 108, 255)); d.rectangle((0, S, W, S + 34), fill=(36, 88, 160, 255))
    d.polygon([(0, S), (230, S), (430, 1410), (650, 1410), (850, S), (W, S), (W, H), (0, H)], fill=(52, 48, 84, 255))
    for _ in range(120):
        x = int(rng.integers(0, W)); y = int(rng.integers(1120, 1900))
        if (x < 230 + (y - S) * 0.6 or x > 850 - (y - S) * 0.6) or y > 1410: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(66, 60, 98, 255))
    d.polygon([(0, S + 2), (0, 990), (80, 960), (170, 975), (232, S + 2)], fill=(40, 78, 86, 255))
    d.line([(110, 925), (110, 972)], fill=(*CREAM, 255), width=6); d.ellipse((101, 914, 119, 932), fill=(*RED, 255))
    d.polygon([(848, S + 2), (910, 990), (980, 955), (W, 975), (W, S + 2)], fill=(40, 78, 86, 255))
    for x, h in ((900, 70), (950, 110), (1000, 80)):
        d.rectangle((x, 1040 - h, x + 40, 1056), fill=(*NAVY2, 255))
        for k in range(3): d.rectangle((x + 10, 1040 - h + 14 + k * 26, x + 22, 1040 - h + 28 + k * 26), fill=(*YEL, 255))
    d.line([(x, S + 4 + 4 * math.sin(x * 0.03)) for x in range(0, W + 10, 10)], fill=(*CREAM, 190), width=4)
    d.polygon([(480, 1062), (600, 1062), (576, 1098), (504, 1098)], fill=(206, 198, 182, 255)); d.rectangle((520, 1018, 560, 1062), fill=(*CREAM, 255)); d.rectangle((536, 992, 544, 1018), fill=(*RED, 255))
    cab = [(234, 1104), (430, 1398), (650, 1398), (846, 1104)]
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl); g.line(cab, fill=(*CYAN, 255), width=12, joint="curve")
    for (px, py) in [(300, 1203), (430, 1398), (540, 1398), (650, 1398), (760, 1236)]: g.ellipse((px - 14, py - 14, px + 14, py + 14), fill=(255, 255, 255, 255))
    im.alpha_composite(glow(gl, 26, 1.1, CYAN))
    d = ImageDraw.Draw(im); d.text((110, 1330), "kabel fiber", font=F(44, "Italic"), fill=(*MINT, 255))
    d.line([(180, 1390), (250, 1425), (380, 1405)], fill=(*MINT, 255), width=5, joint="curve"); d.polygon([(380, 1405), (352, 1388), (356, 1422)], fill=(*MINT, 255))
    return (540, 1285, 0.78)   # pusat stempel + skala

def scene_globe(im, rng, stamp):
    cx, cy, r = 540, 1230, 250
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(base)
    bd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(18, 40, 86, 255))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    g.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*MINT, 255), width=8)
    for k in range(4):
        w = abs(math.cos(0.5 + k * math.pi / 4)) * r
        if w > 4: g.ellipse((cx - w, cy - r, cx + w, cy + r), outline=(*MINT, 255), width=5)
    for lat in (-0.9, -0.45, 0, 0.45, 0.9):
        yv = cy + r * math.sin(lat); hl = r * math.cos(lat); g.line([(cx - hl, yv), (cx + hl, yv)], fill=(*MINT, 255), width=5)
    for (px, py) in [(cx - 330, cy + 120), (cx + 330, cy - 40), (cx + 250, cy + 260), (cx - 260, cy - 200)]:
        g.line([(cx, cy), (px, py)], fill=(*CYAN, 200), width=4); g.ellipse((px - 16, py - 16, px + 16, py + 16), fill=(255, 255, 255, 255))
    im.alpha_composite(base); im.alpha_composite(glow(gl, 24, 1.0, MINT))
    return (800, 1430, 0.7)

FING = ((-48, 60), (-16, 20), (16, 45), (46, 90))
def draw_hand_bones(d, cx, y0, sc, flesh=None, bone=(236, 240, 252, 255)):
    P = lambda x, y: (cx + x * sc, y0 + y * sc)
    if flesh:
        for fx, top in FING: d.rounded_rectangle((*P(fx - 15, top), *P(fx + 15, 200)), radius=15 * sc, fill=flesh)
        d.rounded_rectangle((*P(-68, 175), *P(68, 335)), radius=40 * sc, fill=flesh); d.rounded_rectangle((*P(-54, 320), *P(54, 430)), radius=14 * sc, fill=flesh)
        th = [P(-62, 275), P(-106, 222), P(-122, 170)]; d.line(th, fill=flesh, width=int(32 * sc), joint="curve")
        for p in (th[0], th[-1]): d.ellipse((p[0] - 16 * sc, p[1] - 16 * sc, p[0] + 16 * sc, p[1] + 16 * sc), fill=flesh)
        return
    w = max(3, int(10 * sc)); jt = lambda p, r=8: d.ellipse((p[0] - r * sc, p[1] - r * sc, p[0] + r * sc, p[1] + r * sc), fill=bone)
    for fx, top in FING:
        ys = [top + 14, top + 14 + (190 - top - 14) * 0.38, top + 14 + (190 - top - 14) * 0.7, 192]; pts = [P(fx, y) for y in ys]
        for a, b in zip(pts, pts[1:]): d.line([(a[0], a[1] + 7 * sc), (b[0], b[1] - 7 * sc)], fill=bone, width=w)
        for p in pts[:3]: jt(p)
        d.line([P(fx, 202), P(fx * 0.45, 322)], fill=bone, width=w); jt(P(fx, 198), 9)
    tp = [P(-62, 275), P(-100, 227), P(-120, 172)]; d.line([tp[0], tp[1]], fill=bone, width=w); d.line([(tp[1][0], tp[1][1] - 6 * sc), tp[2]], fill=bone, width=w)
    for p in tp: jt(p, 9)
    d.ellipse((*P(-42, 292), *P(42, 336)), fill=bone); d.line([P(-20, 336), P(-20, 430)], fill=bone, width=int(14 * sc)); d.line([P(20, 336), P(20, 430)], fill=bone, width=int(14 * sc))

def scene_xray(im, rng, stamp):
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from xray_skeleton import make_panel, PANELS
    b, o = make_panel(300, 540, 0, 262, 0.98, 6); im.alpha_composite(b, (210, 960)); im.alpha_composite(o, (210, 960))
    for k, n in enumerate(("skull", "chest", "knee")):
        b, o = make_panel(300, 170, *PANELS[n], 5); im.alpha_composite(b, (530, 960 + k * 185)); im.alpha_composite(o, (530, 960 + k * 185))
    return (790, 1450, 0.7)

def scene_motor(im, rng, stamp):
    cx, cy, R = 540, 1230, 240; d = ImageDraw.Draw(im); bb = (cx - R, cy - R, cx + R, cy + R)
    d.ellipse((cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30), fill=(14, 20, 48, 255))
    d.arc(bb, 0, 360, fill=(70, 80, 120, 255), width=56); d.arc(bb, 135, 225, fill=(214, 74, 84, 255), width=56); d.arc(bb, -45, 45, fill=(76, 120, 220, 255), width=56)
    d.text((cx - R + 2, cy), "N", font=F(52), fill=(*CREAM, 255), anchor="mm"); d.text((cx + R - 2, cy), "S", font=F(52), fill=(*CREAM, 255), anchor="mm")
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(30, 42, 88, 255), outline=(*CREAM, 255), width=5)
    a = -0.9; pts = [(-128, -26), (128, -26), (128, 26), (-128, 26)]
    pr = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl); g.polygon(pr, fill=(110, 90, 30, 220)); g.line(pr + [pr[0]], fill=(*YEL, 255), width=10, joint="curve")
    bx, by, bs = 250, 1010, 3.0
    g.polygon([(bx + 6 * bs, by - 30 * bs), (bx - 14 * bs, by + 4 * bs), (bx - 1 * bs, by + 4 * bs), (bx - 7 * bs, by + 30 * bs), (bx + 14 * bs, by - 6 * bs), (bx + 1 * bs, by - 6 * bs)], fill=(*YEL, 255))
    im.alpha_composite(glow(gl, 16, 1.0, YEL)); d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(*CREAM, 255))
    return (800, 1420, 0.7)

def scene_ebike(im, rng, stamp):
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ebike
    B = ebike.build(4); w = ebike.crop_world(B, 360, 280, 1.0, 0.5); k = 1.4
    w = w.resize((int(720 * k), int(560 * k)), Image.LANCZOS); im.alpha_composite(w, (36, 820))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bx, by = ebike.PARTS["bolt"]; cx, cy = 36 + bx * k, 820 + by * k
    ImageDraw.Draw(gl).ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(*YEL, 255)); gl = gl.filter(ImageFilter.GaussianBlur(26)); gl.putalpha(gl.getchannel('A').point(lambda v: int(v * 0.35))); im.alpha_composite(gl)
    return (900, 1085, 0.7)

def scene_promo(im, rng, stamp):
    cv = Image.new("RGBA", (300, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    for y in range(420): d.line([(0, y), (300, y)], fill=(int(21 - 8 * y / 420), int(86 - 40 * y / 420), int(214 - 70 * y / 420), 255))
    m = Image.new("L", (300, 420), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 299, 419), radius=22, fill=255); cv.putalpha(m); d = ImageDraw.Draw(cv)
    d.rounded_rectangle((24, 28, 190, 60), radius=16, fill=(*YEL, 255)); d.text((107, 44), "EBOOK PANDUAN", font=F(16), fill=(*DEEP, 255), anchor="mm")
    d.text((24, 96), "Bikin Video", font=F(40), fill=(255, 255, 255, 255)); d.text((24, 144), "Explainer 2D", font=F(40), fill=(255, 255, 255, 255)); d.text((24, 196), "Otomatis", font=F(46), fill=(*YEL, 255))
    d.text((24, 262), "Claude  •  ElevenLabs  •  CapCut", font=F(15, "Medium"), fill=(220, 230, 255, 255)); d.text((24, 372), "by @wan.drone.plg", font=F(18, "Medium"), fill=(220, 230, 255, 255))
    cv = cv.rotate(6, expand=True, resample=Image.BICUBIC); sh = Image.new("RGBA", cv.size, (0, 0, 0, 0)); sh.putalpha(cv.getchannel("A").point(lambda v: int(v * 0.35))); sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh, (210, 1030)); im.alpha_composite(cv, (200, 1010))
    ph = Image.new("RGBA", (280, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(ph); d.rounded_rectangle((0, 0, 279, 469), radius=40, fill=(12, 20, 52, 255), outline=(*CREAM, 255), width=6)
    d.text((26, 56), "Kok bisa jadi", font=F(26), fill=(*CREAM, 255)); d.rounded_rectangle((20, 96, 200, 138), radius=10, fill=(*YEL, 255)); d.text((30, 102), "satu prompt?", font=F(26), fill=(*DEEP, 255))
    d.text((26, 160), "otomatis dari Claude", font=F(17, "Medium"), fill=(*MINT, 255)); d.polygon([(112, 240), (112, 330), (180, 285)], fill=(*YEL, 255))
    d.rounded_rectangle((26, 390, 254, 436), radius=14, fill=(*CREAM, 255)); d.text((140, 413), "cara_kerja.mp4", font=F(20), fill=(*DEEP, 255), anchor="mm")
    ph = ph.rotate(-5, expand=True, resample=Image.BICUBIC); im.alpha_composite(ph, (560, 985))
    return (830, 1090, 0.7)

def scene_laser(im, rng, stamp):
    d = ImageDraw.Draw(im); LRc = (255, 84, 74)
    d.rounded_rectangle((120, 1130, 640, 1290), radius=16, fill=(190, 60, 80, 150), outline=(*CREAM, 255), width=6)
    d.rounded_rectangle((90, 1090, 118, 1330), radius=8, fill=(170, 180, 210, 255), outline=(*CREAM, 255), width=5); d.rounded_rectangle((640, 1090, 668, 1330), radius=8, fill=(170, 180, 210, 120), outline=(*CREAM, 255), width=5)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    g.line([(130, 1210), (1020, 1210)], fill=(*LRc, 255), width=14); g.ellipse((990, 1190, 1040, 1230), fill=(255, 220, 210, 255))
    pts = [(x, 1210 + 22 * math.sin(x / 34.0 * 2 * math.pi)) for x in range(150, 620, 4)]; g.line(pts, fill=(255, 235, 230, 255), width=6)
    for yy, sg in ((1105, 1), (1315, -1)):
        g.line([(150 + k * 26, yy + sg * (14 if k % 2 else -6)) for k in range(19)], fill=(*YEL, 255), width=6)
    im.alpha_composite(glow(gl, 18, 1.0, LRc))
    return (790, 1420, 0.7)

def scene_pelangi(im, rng, stamp):
    """Pelangi 7 pita + awan di kaki + glow; area y 960-1500 (tema: pelangi 7 warna, kok kelihatan satu)."""
    cx, cy = 540, 1470
    key = [(235, 70, 70), (245, 140, 60), (252, 213, 99), (110, 210, 140), (80, 170, 230), (80, 90, 200), (150, 90, 210)]
    def spec(t):
        t = min(max(t, 0), 1) * 6; i = min(int(t), 5); f = t - i
        return tuple(int(key[i][c] * (1 - f) + key[i + 1][c] * f) for c in range(3))
    ro, ri, n = 470, 360, 44
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
    for k in range(n):
        r = ro - (ro - ri) * k / (n - 1); g.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(*spec(k / (n - 1)), 255), width=int((ro - ri) / n) + 3)
    im.alpha_composite(glow(gl, 22, 0.8))
    cl_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cl_)
    for ccx in (cx - 415, cx + 415):
        for dx, dy, r in ((-60, 10, 44), (-12, -14, 58), (42, 4, 50), (84, 20, 36), (0, 26, 50)):
            d.ellipse((ccx + dx - r, cy + dy - r, ccx + dx + r, cy + dy + r), fill=(198, 204, 236, 255))
    im.alpha_composite(cl_)
    return (800, 1000, 0.7)

def scene_none(im, rng, stamp): return (540, 1300, 0.8)
SCENES = dict(sea=scene_sea, globe=scene_globe, xray=scene_xray, motor=scene_motor, ebike=scene_ebike, promo=scene_promo, laser=scene_laser, pelangi=scene_pelangi, none=scene_none)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lines", required=True); ap.add_argument("--kw", required=True)
    ap.add_argument("--chip-label", default=""); ap.add_argument("--chip-value", default="")
    ap.add_argument("--stamp1", default=""); ap.add_argument("--stamp2", default="")
    ap.add_argument("--scene", default="sea", choices=list(SCENES)); ap.add_argument("--out", default="thumbnail_reels_9x16.png")
    ap.add_argument("--preview", default=""); ap.add_argument("--meta", default="", help="simpan posisi baris judul (json) untuk animasi intro kursor")
    a = ap.parse_args()
    rng = np.random.default_rng(3); im = background(rng)
    sx, sy, ss = SCENES[a.scene](im, rng, bool(a.stamp1))
    d = ImageDraw.Draw(im)
    f = F(104); asc, dsc = f.getmetrics(); pitch = asc + dsc + 14; y0 = 440; boxes = []
    for i, ln in enumerate(a.lines.split("|")):
        y = y0 + i * pitch; x = 90; ks = ln.find(a.kw); ke = ks + len(a.kw) if ks >= 0 else -1
        assert f.getlength(ln) <= W - 180, f"baris terlalu panjang: {ln}"
        boxes.append(dict(x0=x - 10, y0=y + 6, x1=x + f.getlength(ln) + 10, y1=y + asc + dsc + 2))
        if ks >= 0:
            capt = y + f.getbbox("H", anchor="la")[1]
            d.rounded_rectangle([x + f.getlength(ln[:ks]) - 14, capt - 14, x + f.getlength(ln[:ke]) + 14, y + asc + dsc + 8], radius=22, fill=(*YEL, 255))
        for k, ch in enumerate(ln):
            col = DEEP if (ks >= 0 and ks <= k < ke) else CREAM
            d.text((x + f.getlength(ln[:k]), y), ch, font=f, fill=(*col, 255), anchor="la")
    if a.meta:
        import json; json.dump(dict(width=W, height=H, lines=boxes), open(a.meta, "w"))
    if a.chip_label:
        f1 = F(34, "Medium"); f2 = F(36); lab = a.chip_label + "  "; w1 = f1.getlength(lab); w2 = f2.getlength(a.chip_value); cw = int(w1 + w2 + 60)
        d.rounded_rectangle((90, 340, 90 + cw, 410), radius=35, fill=(*CREAM, 255))
        d.text((120, 375), lab, font=f1, fill=(*DEEP, 255), anchor="lm"); d.text((120 + w1, 376), a.chip_value, font=f2, fill=(*RED, 255), anchor="lm")
    if a.stamp1:
        st = Image.new("RGBA", (380, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 372, 192), radius=18, fill=(*CREAM, 255), outline=(*RED, 255), width=8); sd.rounded_rectangle((22, 22, 358, 178), radius=12, outline=(*RED, 255), width=3)
        sd.text((190, 78), a.stamp1, font=F(64), fill=(*RED, 255), anchor="mm"); sd.text((190, 138), a.stamp2, font=F(34, "Medium"), fill=(*DEEP, 255), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * ss), int(st.height * ss)), Image.LANCZOS)
        im.alpha_composite(st, (int(sx - st.width / 2), int(sy - st.height / 2)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.28 * np.clip(((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.6, 0, 1))[:, :, None]
    arr = np.asarray(im.convert("RGB"), np.float32) * vig + rng.standard_normal((H, W, 1)).astype(np.float32) * 2.5
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); out.save(a.out)
    if a.preview:
        pv = out.copy(); p = ImageDraw.Draw(pv)
        for (y1, y2, c) in ((240, 1680, (255, 80, 80)), (285, 1635, (80, 255, 120)), (420, 1500, (80, 160, 255))): p.rectangle((0, y1, W - 1, y2), outline=c, width=5)
        pv.resize((540, 960)).save(a.preview)
    print("ok", a.out)


# ===================================================================== fyp5: thumbnail gaya fyp4 dari frame benda jadi
def _potong_benda(frame_rgb):
    """Cari kotak benda (tepi kuat, abaikan bintang kecil) pada frame 720x1280 tanpa caption."""
    import cv2
    g = cv2.cvtColor(np.ascontiguousarray(frame_rgb), cv2.COLOR_RGB2GRAY)
    e = cv2.Canny(g, 40, 110); e = cv2.dilate(e, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(e)
    keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]
    if not keep: return (60, 300, 660, 1100)
    x0 = min(st[i, 0] for i in keep); y0 = min(st[i, 1] for i in keep)
    x1 = max(st[i, 0] + st[i, 2] for i in keep); y1 = max(st[i, 1] + st[i, 3] for i in keep)
    p = 40; Hh, Ww = g.shape
    return (max(0, x0 - p), max(0, y0 - p), min(Ww, x1 + p), min(Hh, y1 + p))

def _baris_judul(judul, f, maxw):
    """'Rakit *POMPA AIR*|dari nol!' -> baris (<= maxw) + kata kunci; kata kunci tidak dipecah."""
    import re
    m = re.search(r"\*(.+?)\*", judul); kw = m.group(1) if m else ""
    out = []
    for seg in [x.strip() for x in judul.split("|") if x.strip()]:
        toks = []
        for part in re.split(r"(\*.+?\*)", seg):
            if part.startswith("*"): toks.append(part.strip("*"))
            else: toks += part.split()
        cur = ""
        for t in toks:
            c = (cur + " " + t).strip()
            if cur and (f.getlength(c) > maxw or len(c) > 14): out.append(cur); cur = t
            else: cur = c
        if cur: out.append(cur)
    return out, kw

def buat(frame_rgb, judul, out_png, out_meta, chip_label="", chip_value="simpel!", stamp1="", stamp2="", tema="studio"):
    """Thumbnail 1080x1920 persis gaya fyp4 (make_thumbnail.py): langit malam + bulan (atau siang + awan), chip krem,
    judul Poppins Bold 104 di kiri (satu kata kunci kotak kuning), ilustrasi benda di y 900-1560,
    stempel opsional, vignette + grain. Meta baris judul untuk animasi kursor intro."""
    import json
    rng = np.random.default_rng(3); im = background(rng, tema=tema)
    # ---- ilustrasi: benda jadi dari video, dipotong otomatis + tepi lembut
    x0, y0, x1, y1 = _potong_benda(frame_rgb)
    src = Image.fromarray(np.ascontiguousarray(frame_rgb)).crop((x0, y0, x1, y1))
    k = min(1000 / src.width, 720 / src.height); src = src.resize((max(1, int(src.width * k)), max(1, int(src.height * k))), Image.LANCZOS)
    msk = Image.new("L", src.size, 0); inset = int(min(src.size) * 0.10)
    ImageDraw.Draw(msk).rounded_rectangle((inset, inset, src.width - inset, src.height - inset), int(min(src.size) * 0.2), fill=255)
    msk = msk.filter(ImageFilter.GaussianBlur(max(8, inset * 0.8)))
    px = (W - src.width) // 2; py = 1590 - src.height
    im.paste(src.convert("RGBA"), (px, py), msk)
    sx, sy, ss = min(W - 230, px + src.width - 60), max(1000, py + 120), 0.7
    # ---- judul
    d = ImageDraw.Draw(im)
    for size in (104, 96, 88, 80):
        f = F(size); lines, kw = _baris_judul(judul, f, W - 180)
        if len(lines) <= 3 and all(f.getlength(l) <= W - 180 for l in lines): break
    asc, dsc = f.getmetrics(); pitch = asc + dsc + 14; ytop = 440; boxes = []
    for i, ln in enumerate(lines):
        y = ytop + i * pitch; x = 90; ks = ln.find(kw) if kw else -1; ke = ks + len(kw) if ks >= 0 else -1
        boxes.append(dict(x0=x - 10, y0=y + 6, x1=x + f.getlength(ln) + 10, y1=y + asc + dsc + 2))
        if ks >= 0:
            capt = y + f.getbbox("H", anchor="la")[1]
            d.rounded_rectangle([x + f.getlength(ln[:ks]) - 14, capt - 14, x + f.getlength(ln[:ke]) + 14, y + asc + dsc + 8], radius=22, fill=(*YEL, 255))
        for c_, ch in enumerate(ln):
            col = DEEP if (ks >= 0 and ks <= c_ < ke) else CREAM
            d.text((x + f.getlength(ln[:c_]), y), ch, font=f, fill=(*col, 255), anchor="la")
    json.dump(dict(width=W, height=H, lines=boxes), open(out_meta, "w"))
    if chip_label:
        f1 = F(34, "Medium"); f2 = F(36); lab = chip_label + "  "; w1 = f1.getlength(lab); w2 = f2.getlength(chip_value); cw = int(w1 + w2 + 60)
        d.rounded_rectangle((90, 340, 90 + cw, 410), radius=35, fill=(*CREAM, 255))
        d.text((120, 375), lab, font=f1, fill=(*DEEP, 255), anchor="lm"); d.text((120 + w1, 376), chip_value, font=f2, fill=(*RED, 255), anchor="lm")
    if stamp1:
        st = Image.new("RGBA", (380, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 372, 192), radius=18, fill=(*CREAM, 255), outline=(*RED, 255), width=8); sd.rounded_rectangle((22, 22, 358, 178), radius=12, outline=(*RED, 255), width=3)
        sd.text((190, 78), stamp1, font=F(64), fill=(*RED, 255), anchor="mm"); sd.text((190, 138), stamp2, font=F(34, "Medium"), fill=(*DEEP, 255), anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * ss), int(st.height * ss)), Image.LANCZOS)
        im.alpha_composite(st, (int(sx - st.width / 2), int(sy - st.height / 2)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.28 * np.clip(((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.6, 0, 1))[:, :, None]
    arr = np.asarray(im.convert("RGB"), np.float32) * vig + rng.standard_normal((H, W, 1)).astype(np.float32) * 2.5
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(out_png)
    return out_png

def pratinjau(png, out):
    """Pratinjau zona aman: merah 3:4 profil, hijau 4:5 feed, biru 1:1."""
    pv = Image.open(png).convert("RGB"); p = ImageDraw.Draw(pv)
    for (y1, y2, c) in ((240, 1680, (255, 80, 80)), (285, 1635, (80, 255, 120)), (420, 1500, (80, 160, 255))): p.rectangle((0, y1, W - 1, y2), outline=c, width=5)
    pv.resize((540, 960)).save(out); return out

if __name__ == "__main__": main()
```


---

## FILE: `scripts/gaya_fyp4.py`

```python
"""gaya_fyp4.py — lapisan desain fyp4 untuk mesin fyp5:
intro thumbnail 2,65 dtk, outro follow (profil, kursor klik Follow -> Following, "WanDrone Palembang!"),
dan audio fyp4 (backsound 28%, SFX 30%, ketikan terpisah puncak 0,30, riser pembuka).
Dipanggil otomatis oleh rakit.render(); tidak perlu diimpor di file adegan.
"""
import os, math, json, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
try:
    from scipy.ndimage import gaussian_filter1d
except ImportError:
    def gaussian_filter1d(x, sigma):
        arr = np.asarray(x, dtype=np.float32)[None, :]
        return cv2.GaussianBlur(arr, (0, 0), float(sigma), sigmaY=0)[0]

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(os.path.dirname(HERE), "assets")
import sys; sys.path.insert(0, HERE)
from intro_thumbnail import Intro, INTRO, T_CLICK, T_DRAG_END, T_WHOOSH

W, H = 720, 1280
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221); DEEP = (13, 20, 48)
NAVY_BTN = (27, 36, 80)
SR = 44100
VOL_SFX = 0.30          # semua SFX 30% (aturan pengguna fyp4/fyp5)
VOL_KETIK = 0.30        # jalur ketikan terpisah, puncak 0,30
VOL_MUSIK = 0.28        # backsound_edukasi.mp3 28%, fade out 3 dtk

_fc = {}
def F(nama, s):
    k = (nama, s)
    if k not in _fc:
        p = os.path.join(ASSET, nama)
        if not os.path.exists(p): p = "/usr/share/fonts/truetype/google-fonts/" + nama
        _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def e_out(x): x = cl(x); return 1 - (1 - x) ** 3
def e_io(x): x = cl(x); return x * x * (3 - 2 * x)
def e_back(x):
    x = cl(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def comp(dst, src, x, y):
    x = int(x); y = int(y); w, h = src.size
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, dst.size[0]), min(y + h, dst.size[1])
    if x1 <= x0 or y1 <= y0: return
    dst.alpha_composite(src.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
def fade(img, k):
    if k >= 0.999: return img
    out = img.copy(); out.putalpha(out.getchannel("A").point(lambda v: int(v * cl(k)))); return out
def paste_scaled(dst, sp, cx, cy, k, alpha=1.0):
    if k <= 0.02 or alpha <= 0.01: return
    w, h = sp.size; s = sp.resize((max(1, int(w * k)), max(1, int(h * k))), Image.BILINEAR)
    comp(dst, fade(s, alpha), cx - s.size[0] / 2, cy - s.size[1] / 2)

# ============================================================ thumbnail
def buat_thumbnail(frame_rgb, judul, out_png, out_meta, chip_label="", chip_value="simpel!", stamp1="", stamp2="", tema="studio"):
    """Thumbnail intro GAYA fyp4 (sama dengan make_thumbnail.py skill fyp4), 1080x1920:
    langit malam + bulan (atau langit siang + matahari + awan bila tema='siang'), chip krem, judul besar Poppins Bold 104 kiri,
    satu *kata kunci* kotak kuning, benda jadi dari video sebagai ilustrasi, stempel opsional."""
    import thumb_fyp4 as T
    T.buat(frame_rgb, judul, out_png, out_meta, chip_label, chip_value, stamp1, stamp2, tema=tema)
    T.pratinjau(out_png, os.path.splitext(out_png)[0] + "_zona_aman.png")
    return out_png

# ============================================================ outro follow
def _avatar_img(foto):
    p = foto if (foto and os.path.exists(foto)) else os.path.join(ASSET, "avatar.jpg")
    im = Image.open(p).convert("RGB"); w, h = im.size; s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))

def _make_avatar(AV, rot):
    S = 4; D = 88; im = Image.new("RGBA", (D * S, D * S), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:D * S, 0:D * S].astype(np.float32)
    a = math.radians(rot); u = ((xx - D * S / 2) * math.cos(a) + (yy - D * S / 2) * math.sin(a)) / (D * S) + 0.5; u = np.clip(u, 0, 1)[..., None]
    c0, c1, c2 = np.array([245, 133, 41.]), np.array([221, 42, 123.]), np.array([129, 52, 175.])
    g = np.where(u < 0.5, c0 * (1 - u * 2) + c1 * (u * 2), c1 * (1 - (u - 0.5) * 2) + c2 * ((u - 0.5) * 2))
    ring = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (D * S, D * S), 0); ImageDraw.Draw(m).ellipse([0, 0, D * S - 1, D * S - 1], fill=255)
    ImageDraw.Draw(m).ellipse([3 * S, 3 * S, D * S - 3 * S - 1, D * S - 3 * S - 1], fill=0)
    ring.putalpha(m); im.alpha_composite(ring)
    pd = D - 12; ph = AV.resize((pd * S, pd * S), Image.LANCZOS).convert("RGBA")
    pm = Image.new("L", (pd * S, pd * S), 0); ImageDraw.Draw(pm).ellipse([0, 0, pd * S - 1, pd * S - 1], fill=255); ph.putalpha(pm)
    im.alpha_composite(ph, (6 * S, 6 * S)); return im.resize((D, D), Image.LANCZOS)

def _btn(following):
    w, h = 170, 54; S = 3; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=16 * S, fill=((*CREAM, 41) if following else (*MINT, 255)))
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    if following:
        f = F("Poppins-Bold.ttf", 22); tw = f.getlength("Following"); x = (w - (tw + 34)) / 2
        d.line([(x, h / 2), (x + 8, h / 2 + 8), (x + 22, h / 2 - 8)], fill=(*MINT, 255), width=3, joint="curve")
        d.text((x + 34, h / 2), "Following", font=f, fill=(*CREAM, 255), anchor="lm")
    else: d.text((w / 2, h / 2), "Follow", font=F("Poppins-Bold.ttf", 24), fill=(*NAVY_BTN, 255), anchor="mm")
    return im

def _cursor():
    S = 4; im = Image.new("RGBA", (50 * S, 56 * S), (0, 0, 0, 0)); pts = [(4, 2), (4, 40), (14, 31), (21, 46), (29, 43), (22, 28), (35, 28)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * S + 3 * S, y * S + 4 * S) for x, y in pts], fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S)); im.alpha_composite(sh)
    ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 255), outline=(*DEEP, 255), width=2 * S)
    return im.resize((50, 56), Image.LANCZOS)

class Outro:
    """Outro fyp4 ±3,4 dtk. tl = detik sejak T_OUT. frame(base_rgb, tl) -> np.uint8 RGB."""
    def __init__(self, profil, cta="WanDrone Palembang!"):
        self.UN = "@" + profil.get("username", "wan.drone.plg").lstrip("@")
        self.sub = f'{profil.get("platform", "Instagram")}  ·  {profil.get("nama", "WanDrone Palembang")}'
        AV = _avatar_img(profil.get("foto")); self.AVS = {r: _make_avatar(AV, r) for r in range(0, 91, 15)}
        self.BF, self.BG = _btn(False), _btn(True); self.CUR = _cursor(); self.CTA = cta
        self.kunci = cta.split()[-1]

    def latar(self, base, tl):
        """Frame terakhir di-blur (naik 0,45 dtk), zoom pelan 1,00->1,10, dim navy, sapuan cahaya."""
        b = e_io(tl / 0.45); sig = 7.0 * b
        img = cv2.GaussianBlur(base, (0, 0), sig) if sig > 0.3 else base.copy()
        z = 1.0 + 0.10 * cl(tl / 3.4)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        img = img.astype(np.float32); img = img * (1 - 0.45 * b) + np.array(DEEP, np.float32) * 0.45 * b
        yb = -200 + (H + 400) * cl(tl / 3.4); band = np.exp(-((np.arange(H) - yb) / 160.0) ** 2)[:, None, None]
        img += band * 18
        return np.clip(img, 0, 255).astype(np.uint8)

    def frame(self, base, tl):
        im = Image.fromarray(self.latar(base, tl)).convert("RGBA")
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        UN = self.UN; fu = F("Poppins-Bold.ttf", 34); U = fu.getlength(UN); total = 88 + 18 + U + 24 + 170
        x0 = (W - total) / 2; cy = 560
        a_row = cl((tl - 0.05) / 0.15); off = -220 * (1 - e_back((tl - 0.05) / 0.4))
        if a_row > 0:
            ks = e_back((tl - 0.15) / 0.3); rot = int(round(90 * cl((tl - 0.15) / 0.9) / 15)) * 15
            paste_scaled(L, self.AVS[rot], x0 + 44 + off, cy, ks, a_row)
            n = int(cl(int((tl - 0.35) * 22) + 1, 0, len(UN))); ux = x0 + 88 + 18 + off
            for i in range(n):
                d.text((ux + fu.getlength(UN[:i]), cy - 40), UN[i], font=fu, fill=(*(MINT if i == 0 else CREAM), int(255 * a_row)), anchor="la")
            sa = e_out((tl - 0.95) / 0.2)
            if sa > 0: d.text((ux, cy + 8), self.sub, font=F("Poppins-Medium.ttf", 21), fill=(*CREAM, int(153 * sa)), anchor="la")
            bx = x0 + 88 + 18 + U + 24 + 85; kb = e_back((tl - 0.95) / 0.25)
            press = 0.93 if 1.70 <= tl < 1.90 else 1.0; hover = 1.55 <= tl < 1.78
            fol = 1 - e_io((tl - 1.78) / 0.18)
            btn = Image.new("RGBA", (170, 54), (0, 0, 0, 0))
            if fol > 0.01: btn.alpha_composite(fade(self.BF, fol))
            if fol < 0.99: btn.alpha_composite(fade(self.BG, 1 - fol))
            if hover:
                ov = Image.new("RGBA", (170, 54), (255, 255, 255, 0)); ov.putalpha(btn.getchannel("A").point(lambda v: int(v * 0.16))); btn.alpha_composite(ov)
            if kb > 0.02: paste_scaled(L, btn, bx, cy, kb * press)
            if 1.0 <= tl < 2.3:                                       # kursor
                tgt = (bx - 85 + 170 * 0.62, cy - 27 + 54 * 0.62); st = (650, 860)
                if tl < 1.65:
                    u = e_io((tl - 1.0) / 0.65); ctl = (520, 900)
                    px = (1 - u) ** 2 * st[0] + 2 * (1 - u) * u * ctl[0] + u * u * tgt[0]; py = (1 - u) ** 2 * st[1] + 2 * (1 - u) * u * ctl[1] + u * u * tgt[1]
                elif tl < 1.78: px, py = tgt
                else: u = e_io((tl - 1.78) / 0.52); px, py = tgt[0] + 30 * u, tgt[1] + 40 * u
                ca = cl((tl - 1.0) / 0.2) * (cl((2.3 - tl) / 0.5) if tl > 1.78 else 1); k2 = 0.88 if 1.70 <= tl < 1.90 else 1.0
                cs = self.CUR.resize((int(50 * k2), int(56 * k2)), Image.BILINEAR); comp(L, fade(cs, ca), px - 4 * k2, py - 2 * k2)
                if 1.70 <= tl < 2.05:
                    u = (tl - 1.70) / 0.35; r = int(8 + 40 * e_out(u))
                    d.ellipse([tgt[0] - r, tgt[1] - r, tgt[0] + r, tgt[1] + r], outline=(*MINT, int(220 * (1 - u))), width=3)
        if tl >= 1.9:                                                # teks CTA diketik
            f = F("Poppins-Bold.ttf", 36); CTA = self.CTA; n = int(cl(int((tl - 1.9) * 25) + 1, 0, len(CTA)))
            ks = CTA.rfind(self.kunci); cx0 = (W - f.getlength(CTA)) / 2; y = cy + 110
            for i in range(n): d.text((cx0 + f.getlength(CTA[:i]), y), CTA[i], font=f, fill=(*(YEL if i >= ks else CREAM), 255), anchor="la")
            if tl >= 2.7:
                p = e_out((tl - 2.7) / 0.2); xa = cx0 + f.getlength(CTA[:ks]); xb = xa + (f.getlength(CTA) - f.getlength(CTA[:ks])) * p
                pts = [(xa + i * (xb - xa) / 24, y + 52 + 3 * math.sin(i * 1.1)) for i in range(25)]; d.line(pts, fill=(*RED, 255), width=4, joint="curve")
        im.alpha_composite(L); return np.asarray(im.convert("RGB"))

# ============================================================ audio fyp4
def _baca(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).copy(); return x / (np.max(np.abs(x)) + 1e-9)
def _T(d): return np.arange(int(SR * d)) / SR
def klik_mouse(seed=3):
    r = np.random.default_rng(seed)
    def tk(dur, f, decay, amp):
        n = int(SR * dur); t = np.arange(n) / SR; nz = np.diff(r.standard_normal(n), prepend=0)
        return amp * (0.6 * nz / np.max(np.abs(nz)) * np.exp(-t * decay) + 0.5 * np.sin(2 * np.pi * f * t) * np.exp(-t * decay * 0.5))
    down = tk(0.035, 2600, 260, 1.0); up = tk(0.025, 3400, 320, 0.55)
    out = np.zeros(int(SR * 0.12), dtype=np.float32); out[:len(down)] += down; a = int(0.07 * SR); out[a:a + len(up)] += up
    return (out / np.max(np.abs(out))).astype(np.float32)
def whoosh(dur=0.45, seed=1):
    r = np.random.default_rng(seed); n = r.standard_normal(int(SR * dur)); t = np.linspace(0, 1, len(n))
    sig = gaussian_filter1d(n, 14) - gaussian_filter1d(n, 60); env = np.sin(np.pi * t) ** 2
    return (sig / np.max(np.abs(sig)) * env).astype(np.float32)
def riser(dur=0.55):
    r = np.random.default_rng(9); n = int(SR * dur); t = np.linspace(0, 1, n); nz = r.standard_normal(n)
    hp = nz - gaussian_filter1d(nz, 8); f = 300 + 1700 * t ** 2; tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    out = (0.5 * hp / np.max(np.abs(hp)) + 0.5 * tone) * t ** 2; return (out / np.max(np.abs(out))).astype(np.float32)
def potongan_ketik(src, n_huruf, cps, seed=0):
    r = np.random.default_rng(seed); n = int(SR * (n_huruf / cps + 0.06))
    if n <= len(src): a = int(r.uniform(0, len(src) - n)); seg = src[a:a + n].copy()
    else: seg = np.tile(src, n // len(src) + 1)[:n].copy()
    fi, fo = int(SR * 0.006), int(SR * 0.045); seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
    return seg
def _taruh(tr, clip, t):
    a = int(t * SR)
    if a < 0: clip = clip[-a:]; a = 0
    if a >= len(tr): return
    clip = clip[:len(tr) - a]; tr[a:a + len(clip)] += clip

PRIORITAS = {"wow": 5, "salah": 4, "correct": 4, "ding": 3, "slip": 2, "pop": 1}
def jadwal(vid, off, t_outro):
    """Daftar SFX bawaan fyp4 (waktu file). Jarak antar SFX bawaan >= 1,5 dtk (yang prioritas rendah dibuang)."""
    import re
    ev = []      # (t, nama)
    n_salah = n_corr = n_ding = n_slip = 0
    for li, L in enumerate(vid.langkah):
        if L.outro: continue
        s = vid.l_mulai[li]; fs = [m for m, l, _ in vid.frasa if l == li]
        teks = " ".join(L.frasa).lower()
        if L.selamat: ev.append((off + s - 0.25, "wow")); continue
        if re.match(r"^(tapi|but|namun|sayangnya)\b", teks):
            if n_salah < 2: ev.append((off + s, "salah")); n_salah += 1
            elif n_slip < 4: ev.append((off + s, "slip")); n_slip += 1
        for fi, f in enumerate(L.frasa):
            if re.search(r"\b(itulah|jadilah|sudah membuat|sudah punya|that's|you've made|you've got)\b", f.lower()):
                if n_corr < 2: ev.append((off + fs[min(fi, len(fs) - 1)], "correct")); n_corr += 1
                elif n_ding < 2: ev.append((off + fs[min(fi, len(fs) - 1)], "ding")); n_ding += 1
        for n_ in L.baru:
            if li == 0 and vid.kepala <= 0: continue
            k = L.muncul.get(n_); t0 = fs[k] if (k is not None and k < len(fs)) else s
            ev.append((off + t0 + 0.05, "pop"))
    ev.sort(key=lambda e: (-PRIORITAS[e[1]], e[0])); pilih = []
    for t, nm in ev:
        if all(abs(t - u) >= 1.5 for u, _ in pilih): pilih.append((t, nm))
    if t_outro is not None:                       # SFX outro fyp4 (menggantikan yang bertabrakan)
        To = off + t_outro
        pilih = [(t, nm) for t, nm in pilih if t < To - 0.6]
        pilih += [(To + 0.15, "pop"), (To + 1.78, "pop"), (To + 2.70, "ding")]
    return sorted(pilih)

def buat_audio(vid, total_file, off, out_sfx, out_ketik):
    """Tulis dua wav mono: bus SFX (semua 30%) dan jalur ketikan (puncak 0,30)."""
    n = int(SR * total_file) + SR; sfx = np.zeros(n, np.float32); ket = np.zeros(n, np.float32)
    file = {k: os.path.join(ASSET, f"sfx_{k}.mp3") for k in PRIORITAS}
    klip = {k: _baca(p) for k, p in file.items() if os.path.exists(p)}
    if "ding" in klip: klip["ding"] = klip["ding"][:int(1.2 * SR)] * np.r_[np.ones(int(1.1 * SR)), np.linspace(1, 0, int(0.1 * SR))][:int(1.2 * SR)]
    if "wow" in klip:
        w_ = klip["wow"][:int(2.4 * SR)].copy(); w_[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR)); klip["wow"] = w_
    off_klip = {"ding": 0.14}
    log = []
    if off > 0:                                   # intro: riser pembuka, klik, pop, whoosh
        rp = os.path.join(ASSET, "riser_pembuka.mp3")
        if os.path.exists(rp): _taruh(sfx, _baca(rp) * VOL_SFX, 0.0); log.append((0.0, "riser_pembuka"))
        _taruh(sfx, klik_mouse() * VOL_SFX, T_CLICK); _taruh(sfx, klip.get("pop", np.zeros(1)) * VOL_SFX, T_DRAG_END)
        _taruh(sfx, whoosh(0.5, 2) * VOL_SFX, T_WHOOSH - 0.1)
    for t, nm in jadwal(vid, off, vid.t_outro):
        if nm in klip: _taruh(sfx, klip[nm] * VOL_SFX, t - off_klip.get(nm, 0.0)); log.append((round(t, 2), nm))
    for li, L in enumerate(vid.langkah):         # whoosh tipis tiap pindah langkah + riser sebelum "Selamat"
        if li == 0 or L.outro: continue
        s = off + vid.l_mulai[li]
        if L.selamat: _taruh(sfx, riser(0.55) * VOL_SFX * 0.8, s - 0.8)
        elif L.kam is not None or L.fokus: _taruh(sfx, whoosh(0.4, li) * VOL_SFX * 0.55, s - 0.18)
    if vid.t_outro is not None:
        To = off + vid.t_outro
        _taruh(sfx, whoosh(0.45, 7) * VOL_SFX * 0.8, To + 0.05); _taruh(sfx, klik_mouse() * VOL_SFX, To + 1.70)
    # dengung mesin halus saat benda bekerja (opsional, langkah dengung=True)
    hum = os.path.join(ASSET, "sfx_hum.mp3")
    if os.path.exists(hum) and not getattr(vid, "tanpa_sfx", False):
        hm = _baca(hum)
        for li, L in enumerate(vid.langkah):
            if not L.dengung: continue
            a = vid.l_mulai[li]; b = vid.l_mulai[li + 1] if li + 1 < len(vid.l_mulai) else vid.durasi_isi
            m = int((b - a) * SR); seg = np.tile(hm, m // len(hm) + 1)[:m] * VOL_SFX * 0.35
            fd = min(int(0.3 * SR), m // 2); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
            _taruh(sfx, seg, off + a)
    # ketikan: tiap frasa caption + username & CTA outro
    src = _baca(os.path.join(ASSET, "typing-noises.mp3"))
    if not getattr(vid, "tanpa_caption", False):
        for li, L in enumerate(vid.langkah):
            if L.outro: continue
            fs = [m for m, l, _ in vid.frasa if l == li]
            for fi, f in enumerate(L.frasa):
                cps = vid.cps_frasa(li, fi); _taruh(ket, potongan_ketik(src, len(f), cps, li * 10 + fi), off + fs[fi])
    if vid.t_outro is not None:
        To = off + vid.t_outro; un = vid.profil.get("username", "")
        _taruh(ket, potongan_ketik(src, len(un) + 1, 22, 91), To + 0.35); _taruh(ket, potongan_ketik(src, 20, 25, 92), To + 1.9)
    if getattr(vid, "tanpa_sfx", False): sfx[:] = 0
    ket = ket / (np.max(np.abs(ket)) + 1e-9) * VOL_KETIK
    import wave
    for arr, path in ((sfx, out_sfx), (ket, out_ketik)):
        a = np.clip(arr[:int(SR * total_file)], -1, 1); pcm = (a * 32767).astype(np.int16)
        with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return log
```


---

## FILE: `scripts/cek_hasil.py`

```python
"""Validasi 1 perintah untuk hasil render wanvid2.
Pemakaian:
  python3 cek_hasil.py hasil.mp4 [--vo vo_atau_x1.15.wav] [--intro 2.65] [--sheet hasil_sheet_final.jpg]
"""
import argparse, os, re, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RETENTION = os.path.join(os.path.dirname(HERE), "assets", "retention_check.py")


def env(path, off=0.0):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "1000", "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    a = np.abs(np.frombuffer(raw, np.float32))
    pad = int(off * 1000)
    if pad > 0:
        a = np.r_[np.zeros(pad, np.float32), a]
    return np.convolve(a, np.ones(100) / 100.0, mode="same")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--vo", default=None)
    ap.add_argument("--intro", type=float, default=2.65)
    ap.add_argument("--sheet", default="hasil_sheet_final.jpg")
    args = ap.parse_args()

    # 1. Retention check
    rc = subprocess.run([sys.executable, RETENTION, args.mp4, "--intro", str(args.intro)],
                        capture_output=True, text=True)
    ret_line = (rc.stdout + rc.stderr).strip().replace("\n", " | ")
    print(f"RETENSI : {ret_line}")

    # 2. Loudness & true peak
    eb = subprocess.run(
        ["ffmpeg", "-i", args.mp4, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    summary = eb.split("Summary:")[-1]
    m_i = re.search(r"I:\s+([-\d.]+)\s+LUFS", summary)
    m_p = re.search(r"Peak:\s+([-\d.]+)\s+dBFS", summary)
    lufs = m_i.group(1) if m_i else "?"
    peak = m_p.group(1) if m_p else "?"
    print(f"AUDIO   : I={lufs} LUFS | Peak={peak} dBFS")

    # 3. VO envelope correlation
    if args.vo and os.path.exists(args.vo):
        a = env(args.mp4)
        b = env(args.vo, args.intro)
        n = min(len(a), len(b))
        corr = float(np.corrcoef(a[:n], b[:n])[0, 1]) if n > 10 else 0.0
        status = "OK" if corr >= 0.4 else "RENDAH"
        print(f"VO CORR : {corr:.3f} ({status})")

    # 4. Contact sheet 12 frame
    cap = cv2.VideoCapture(args.mp4)
    tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    idxs = np.linspace(0, max(0, tot - 2), 12, dtype=int)
    frs = []
    for idx in idxs:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(idx))
        ok, fr = cap.read()
        if ok:
            frs.append(cv2.resize(fr, (240, 427)))
    cap.release()
    while len(frs) % 4:
        frs.append(np.zeros_like(frs[0]))
    if frs:
        rows = [np.hstack(frs[i:i + 4]) for i in range(0, len(frs), 4)]
        cv2.imwrite(args.sheet, np.vstack(rows))
    print(f"SHEET   : {args.sheet} ({tot} frame)")


if __name__ == "__main__":
    main()
```


---

## FILE: `scripts/raster.c`

```c
// raster.c — rasterizer kecil untuk skill fyp5 (turunan mesin build).
// argv: W H LEVELS DITHER  (fyp5: LEVELS 4, DITHER 0 -> bayangan kartun pita bersih, tanpa pixel-art)
// Baca dari stdin per frame:  int32 ntri, float32 vp[16] (row-major), float32 light[3], float32 campos[3]
// lalu ntri x 29 float: 3 x (px py pz nx ny nz), r g b (0..1), id, spec, 3 x (u v)
// spec < -0.5 = mode data (air): keluaran rgb = (u, v, hadap) tanpa bayangan, untuk shader air di Python
// Tulis ke stdout: W*H*3 rgb (uint8), W*H id (uint16, 0 = kosong), W*H depth (float32), W*H*3 normal (int8)
// Bayangan berpita (toon 5 tingkat) + dither Bayer 4x4 -> tampilan pixel-art.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#ifdef _WIN32
#include <io.h>
#include <fcntl.h>
#endif

static int W, H;
static const float BAYER[16] = {0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};

static inline float clampf(float v, float a, float b){ return v<a?a:(v>b?b:v); }

int main(int argc, char **argv){
#ifdef _WIN32
  _setmode(_fileno(stdin), _O_BINARY);
  _setmode(_fileno(stdout), _O_BINARY);
#endif
  W = argc>1 ? atoi(argv[1]) : 360;
  H = argc>2 ? atoi(argv[2]) : 640;
  int LEVELS = argc>3 ? atoi(argv[3]) : 4;
  float DITH = argc>4 ? (float)atof(argv[4]) : 0.0f;
  int SW = W * 2, SH = H * 2;
  uint8_t *rgb = malloc(W*H*3);
  uint16_t *ids = malloc(W*H*2);
  float *zb = malloc(W*H*4);
  int8_t *nb = malloc(W*H*3);
  uint8_t *srgb = malloc((size_t)SW*SH*3);
  uint16_t *sids = malloc((size_t)SW*SH*2);
  float *szb = malloc((size_t)SW*SH*4);
  int8_t *snb = malloc((size_t)SW*SH*3);
  uint8_t *sdata = malloc((size_t)SW*SH);
  float *tri = NULL; int cap = 0;
  for(;;){
    int32_t n; float vp[16], L[3], C[3];
    if(fread(&n,4,1,stdin)!=1) break;
    if(fread(vp,4,16,stdin)!=16) break;
    if(fread(L,4,3,stdin)!=3) break;
    if(fread(C,4,3,stdin)!=3) break;
    if(n>cap){ cap=n; tri=realloc(tri,(size_t)cap*29*4); }
    if(n>0 && fread(tri,4,(size_t)n*29,stdin)!=(size_t)n*29) break;
    memset(srgb,0,(size_t)SW*SH*3); memset(sids,0,(size_t)SW*SH*2);
    memset(snb,0,(size_t)SW*SH*3); memset(sdata,0,(size_t)SW*SH);
    for(int i=0;i<SW*SH;i++) szb[i]=1e30f;
    float ll = sqrtf(L[0]*L[0]+L[1]*L[1]+L[2]*L[2]); L[0]/=ll; L[1]/=ll; L[2]/=ll;
    for(int t=0;t<n;t++){
      float *T = tri + (size_t)t*29;
      float sx[3], sy[3], sz[3], wv[3]; int bad=0;
      for(int k=0;k<3;k++){
        float *p=T+k*6;
        float x=vp[0]*p[0]+vp[1]*p[1]+vp[2]*p[2]+vp[3];
        float y=vp[4]*p[0]+vp[5]*p[1]+vp[6]*p[2]+vp[7];
        float w=vp[12]*p[0]+vp[13]*p[1]+vp[14]*p[2]+vp[15];
        if(w<0.05f){bad=1;break;}
        sx[k]=(x/w*0.5f+0.5f)*SW; sy[k]=(0.5f-y/w*0.5f)*SH; sz[k]=w; wv[k]=1.0f/w;
      }
      if(bad) continue;
      float area=(sx[1]-sx[0])*(sy[2]-sy[0])-(sx[2]-sx[0])*(sy[1]-sy[0]);
      if(fabsf(area)<1e-6f) continue;
      int x0=(int)floorf(fminf(sx[0],fminf(sx[1],sx[2]))), x1=(int)ceilf(fmaxf(sx[0],fmaxf(sx[1],sx[2])));
      int y0=(int)floorf(fminf(sy[0],fminf(sy[1],sy[2]))), y1=(int)ceilf(fmaxf(sy[0],fmaxf(sy[1],sy[2])));
      if(x0<0)x0=0; if(y0<0)y0=0; if(x1>SW-1)x1=SW-1; if(y1>SH-1)y1=SH-1;
      float cr=T[18], cg=T[19], cb=T[20]; uint16_t id=(uint16_t)T[21]; float spec=T[22];
      for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
        float px=x+0.5f, py=y+0.5f;
        float b0=((sx[1]-px)*(sy[2]-py)-(sx[2]-px)*(sy[1]-py))/area;
        float b1=((sx[2]-px)*(sy[0]-py)-(sx[0]-px)*(sy[2]-py))/area;
        float b2=1.0f-b0-b1;
        if(b0<0||b1<0||b2<0) continue;
        float iw=b0*wv[0]+b1*wv[1]+b2*wv[2];
        float z=1.0f/iw;
        int idx=y*SW+x;
        if(z>=szb[idx]) continue;
        szb[idx]=z;
        float q0=b0*wv[0]*z, q1=b1*wv[1]*z, q2=b2*wv[2]*z;
        float nx=q0*T[3]+q1*T[9]+q2*T[15], ny=q0*T[4]+q1*T[10]+q2*T[16], nz=q0*T[5]+q1*T[11]+q2*T[17];
        float wx=q0*T[0]+q1*T[6]+q2*T[12], wy=q0*T[1]+q1*T[7]+q2*T[13], wz=q0*T[2]+q1*T[8]+q2*T[14];
        float nl=sqrtf(nx*nx+ny*ny+nz*nz)+1e-9f; nx/=nl; ny/=nl; nz/=nl;
        float vx=C[0]-wx, vy=C[1]-wy, vz=C[2]-wz; float vl=sqrtf(vx*vx+vy*vy+vz*vz)+1e-9f; vx/=vl; vy/=vl; vz/=vl;
        if(nx*vx+ny*vy+nz*vz<0){ nx=-nx; ny=-ny; nz=-nz; }
        if(spec < -0.5f){   // mode data air
          float u=q0*T[23]+q1*T[25]+q2*T[27], vv=q0*T[24]+q1*T[26]+q2*T[28];
          float fc=fabsf(nx*vx+ny*vy+nz*vz);
          u=u-floorf(u); vv=vv-floorf(vv);
          srgb[idx*3]=(uint8_t)(u*255.0f); srgb[idx*3+1]=(uint8_t)(vv*255.0f); srgb[idx*3+2]=(uint8_t)(clampf(fc,0,1)*255.0f);
          sids[idx]=id; snb[idx*3]=(int8_t)(nx*127); snb[idx*3+1]=(int8_t)(ny*127); snb[idx*3+2]=(int8_t)(nz*127);
          sdata[idx]=1;
          continue;
        }
        sdata[idx]=0;
        float d=nx*L[0]+ny*L[1]+nz*L[2]; if(d<0)d=0;
        float sky=0.5f+0.5f*ny;               // cahaya langit dari atas
        float rim=powf(1.0f-clampf(nx*vx+ny*vy+nz*vz,0,1),3.0f);
        float I=0.18f+0.62f*d+0.16f*sky+0.18f*rim;
        // spekular (logam): pita terang tajam
        float hx=L[0]+vx, hy=L[1]+vy, hz=L[2]+vz; float hl=sqrtf(hx*hx+hy*hy+hz*hz)+1e-9f;
        float sp=powf(clampf((nx*hx+ny*hy+nz*hz)/hl,0,1),24.0f)*spec;
        float lv=clampf(I,0,1.15f)*(LEVELS-1) + (BAYER[((y>>1)&3)*4+((x>>1)&3)]/16.0f-0.47f)*0.9f*DITH;
        int li=(int)floorf(lv); if(li<0)li=0; if(li>LEVELS-1)li=LEVELS-1;
        float f=(float)li/(LEVELS-1);
        float r,g,b;
        // gelap -> condong biru tua, terang -> warna dasar, puncak -> lebih muda
        if(f<0.75f){ float k=f/0.75f; float s=0.40f;
          r=cr*(s+(1-s)*k)*0.92f+0.03f*(1-k); g=cg*(s+(1-s)*k)*0.95f+0.05f*(1-k); b=cb*(s+(1-s)*k)+0.10f*(1-k);
        } else { float k=(f-0.75f)/0.25f; r=cr+(1-cr)*0.22f*k; g=cg+(1-cg)*0.22f*k; b=cb+(1-cb)*0.22f*k; }
        if(sp + (BAYER[((y>>1)&3)*4+((x>>1)&3)]/16.0f-0.5f)*0.3f*DITH > 0.45f){ r=r+(1-r)*0.7f; g=g+(1-g)*0.7f; b=b+(1-b)*0.7f; }
        srgb[idx*3]=(uint8_t)(clampf(r,0,1)*255); srgb[idx*3+1]=(uint8_t)(clampf(g,0,1)*255); srgb[idx*3+2]=(uint8_t)(clampf(b,0,1)*255);
        sids[idx]=id; snb[idx*3]=(int8_t)(nx*127); snb[idx*3+1]=(int8_t)(ny*127); snb[idx*3+2]=(int8_t)(nz*127);
      }
    }
    // Downsample 2x2 SSAA -> WxH tanpa black fringe di siluet
    for(int y=0;y<H;y++) for(int x=0;x<W;x++){
      int out=y*W+x;
      int i00=(2*y)*SW+(2*x), i01=i00+1, i10=i00+SW, i11=i10+1;
      int sub[4]={i00,i01,i10,i11};
      int best=-1; float bz=1e30f;
      int hits=0, sr=0, sg=0, sb=0;
      for(int k=0;k<4;k++){
        int si=sub[k];
        if(sids[si]>0){
          hits++;
          if(szb[si]<bz){ bz=szb[si]; best=si; }
          sr+=srgb[si*3]; sg+=srgb[si*3+1]; sb+=srgb[si*3+2];
        }
      }
      if(best<0){
        rgb[out*3]=0; rgb[out*3+1]=0; rgb[out*3+2]=0;
        ids[out]=0; zb[out]=1e30f;
        nb[out*3]=0; nb[out*3+1]=0; nb[out*3+2]=0;
      } else {
        ids[out]=sids[best]; zb[out]=szb[best];
        nb[out*3]=snb[best*3]; nb[out*3+1]=snb[best*3+1]; nb[out*3+2]=snb[best*3+2];
        if(sdata[best]){
          rgb[out*3]=srgb[best*3]; rgb[out*3+1]=srgb[best*3+1]; rgb[out*3+2]=srgb[best*3+2];
        } else {
          rgb[out*3]=(uint8_t)(sr/hits); rgb[out*3+1]=(uint8_t)(sg/hits); rgb[out*3+2]=(uint8_t)(sb/hits);
        }
      }
    }
    fwrite(rgb,1,W*H*3,stdout); fwrite(ids,2,W*H,stdout); fwrite(zb,4,W*H,stdout); fwrite(nb,1,W*H*3,stdout); fflush(stdout);
  }
  return 0;
}
```


---

## FILE: `scripts/rakit.py`

```python
"""
rakit.py — mesin video fyp5: ALUR skill build ("Kamu baru saja membuat ...!") dengan DESAIN fyp4.
Gaya: objek 3D kartun halus (bayangan pita bersih, kontur navy, kilap), latar malam navy berbintang + grain kertas,
caption kiri-atas Poppins dengan kotak kuning kata kunci + efek ketik, label chip krem, glow kuning,
intro thumbnail 2,65 dtk, outro follow, backsound 28%, SFX fyp4 30%, ketikan 0,30.
Dipakai oleh file adegan (lihat contoh_senter.py). Butuh: gcc, ffmpeg, numpy, opencv, Pillow.
"""
import os, sys, math, re, struct, subprocess, json, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
ASSET = os.path.join(SKILL, "assets")
W, H, FPS = 720, 1280, 30
OUTRO_DUR = 3.4             # outro follow singkat fyp4
GESER_Y = 0.10              # geser NDC: objek ±64 px lebih ke bawah dari tengah (atas untuk caption)
LW, LH = 720, 1280          # fyp5: render 3D langsung di resolusi penuh (tanpa piksel 2x2)
SC = LW / 360               # pengali ukuran piksel efek (mesin asal dirancang di 360 px)

def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

PAL = {  # warna dasar bahan (sRGB 0..255)
    "tembaga": hexc("e8932c"), "emas": hexc("e8b43a"), "kuningan": hexc("d9b24a"),
    "baja": hexc("9fadbf"), "besi": hexc("6f7c8e"), "biru_mesin": hexc("3f87ab"),
    "biru": hexc("3a6fd8"), "merah": hexc("d8453f"), "hijau": hexc("2f9370"),
    "hijau_tua": hexc("1f6b55"), "krem": hexc("efe5cc"), "hitam": hexc("2b303c"),
    "putih": hexc("e9eef3"), "air": hexc("4fd3cf"), "kayu": hexc("c88b4f"),
    "oranye": hexc("f07c2a"), "kaca": hexc("bfe6f0"), "ungu": hexc("8a6ad8"),
}
GARIS = (13, 20, 48)           # kontur navy fyp4 #0D1430
EMAS = (252, 213, 99)          # kuning highlight fyp4 #FCD563 (sorot / busur / bar label)
# palet fyp4
YEL = (252, 213, 99); MINT = (151, 231, 199); RED = (231, 87, 71); CREAM = (243, 236, 221)
DEEP = (13, 20, 48); NAVY2 = (57, 68, 110); NAVY_BTN = (27, 36, 80)

# ---------------------------------------------------------------- matematika
def rot_m(rx=0, ry=0, rz=0):
    a, b, c = map(math.radians, (rx, ry, rz))
    X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Y @ X @ Z

def mat4(pos=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    M = np.eye(4); s = np.array(scale if np.ndim(scale) else (scale,) * 3, float)
    M[:3, :3] = rot_m(*rot) * s[None, :]; M[:3, 3] = pos; return M

def ease(p):  return p * p * (3 - 2 * p)
def ease_out(p): return 1 - (1 - p) ** 3
def ease_back(p, s=1.7): p -= 1; return p * p * ((s + 1) * p + s) + 1
def lerp(a, b, p): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * p
def clamp01(x): return max(0.0, min(1.0, x))

# ---------------------------------------------------------------- mesh
class Mesh:
    """Segitiga terpisah: P (m,3,3) posisi, N (m,3,3) normal, UV (m,3,2) koordinat tekstur (dipakai shader air)."""
    def __init__(self, P, N, UV=None):
        self.P = np.asarray(P, np.float32).reshape(-1, 3, 3)
        self.N = np.asarray(N, np.float32).reshape(-1, 3, 3)
        self.UV = np.zeros((len(self.P), 3, 2), np.float32) if UV is None else np.asarray(UV, np.float32).reshape(-1, 3, 2)
    def tf(self, M):
        M = np.asarray(M, float); R = M[:3, :3]; Ni = np.linalg.inv(R).T
        P = self.P.reshape(-1, 3) @ R.T + M[:3, 3]
        N = self.N.reshape(-1, 3) @ Ni.T
        N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
        return Mesh(P, N, self.UV)
    def geser(self, x=0, y=0, z=0): return self.tf(mat4((x, y, z)))
    def putar(self, rx=0, ry=0, rz=0): return self.tf(mat4(rot=(rx, ry, rz)))
    def skala(self, sx, sy=None, sz=None):
        return self.tf(mat4(scale=(sx, sx if sy is None else sy, sx if sz is None else sz)))
    def __add__(self, o): return Mesh(np.concatenate([self.P, o.P]), np.concatenate([self.N, o.N]), np.concatenate([self.UV, o.UV]))

def gabung(*ms):
    out = ms[0]
    for m in ms[1:]: out = out + m
    return out

def _quad(P, N, a, b, c, d, na, nb, nc, nd):
    P += [(a, b, c), (a, c, d)]; N += [(na, nb, nc), (na, nc, nd)]

def kotak(sx, sy, sz):
    """Balok berpusat di titik asal."""
    x, y, z = sx / 2, sy / 2, sz / 2; P, N = [], []
    faces = [((1, 0, 0), [(x, -y, -z), (x, y, -z), (x, y, z), (x, -y, z)]),
             ((-1, 0, 0), [(-x, -y, z), (-x, y, z), (-x, y, -z), (-x, -y, -z)]),
             ((0, 1, 0), [(-x, y, -z), (-x, y, z), (x, y, z), (x, y, -z)]),
             ((0, -1, 0), [(-x, -y, z), (-x, -y, -z), (x, -y, -z), (x, -y, z)]),
             ((0, 0, 1), [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]),
             ((0, 0, -1), [(x, -y, -z), (-x, -y, -z), (-x, y, -z), (x, y, -z)])]
    for n, q in faces: _quad(P, N, *q, n, n, n, n)
    return Mesh(P, N)

def kotak_halus(sx, sy, sz, r=None):
    """Balok bersudut bevel halus (mengurangi kesan mengotak & menangkap kilap tepi)."""
    r = min(sx, sy, sz) * 0.14 if r is None else min(float(r), min(sx, sy, sz) * 0.45)
    if r <= 1e-4:
        return kotak(sx, sy, sz)
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    ix, iy, iz = hx - r, hy - r, hz - r
    P, N = [], []
    def add_tri(a, b, c, n):
        a, b, c, n = map(lambda v: np.asarray(v, float), (a, b, c, n))
        nl = np.linalg.norm(n); n = n / (nl if nl > 1e-9 else 1.0)
        if np.dot(np.cross(b - a, c - a), n) < 0:
            b, c = c, b
        P.append((tuple(a), tuple(b), tuple(c))); N.append((tuple(n),) * 3)
    def add_q(a, b, c, d, n):
        add_tri(a, b, c, n); add_tri(a, c, d, n)
    # 6 sisi utama
    for s in (-1, 1):
        add_q((s*hx, -iy, -iz), (s*hx, iy, -iz), (s*hx, iy, iz), (s*hx, -iy, iz), (s, 0, 0))
        add_q((-ix, s*hy, -iz), (-ix, s*hy, iz), (ix, s*hy, iz), (ix, s*hy, -iz), (0, s, 0))
        add_q((-ix, -iy, s*hz), (ix, -iy, s*hz), (ix, iy, s*hz), (-ix, iy, s*hz), (0, 0, s))
    # 12 tepi bevel + 8 sudut
    for sy_ in (-1, 1):
        for sz_ in (-1, 1):
            add_q((-ix, sy_*hy, sz_*iz), (ix, sy_*hy, sz_*iz), (ix, sy_*iy, sz_*hz), (-ix, sy_*iy, sz_*hz), (0, sy_, sz_))
    for sx_ in (-1, 1):
        for sz_ in (-1, 1):
            add_q((sx_*hx, -iy, sz_*iz), (sx_*hx, iy, sz_*iz), (sx_*ix, iy, sz_*hz), (sx_*ix, -iy, sz_*hz), (sx_, 0, sz_))
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            add_q((sx_*hx, sy_*iy, -iz), (sx_*hx, sy_*iy, iz), (sx_*ix, sy_*hy, iz), (sx_*ix, sy_*hy, -iz), (sx_, sy_, 0))
    for sx_ in (-1, 1):
        for sy_ in (-1, 1):
            for sz_ in (-1, 1):
                add_tri((sx_*hx, sy_*iy, sz_*iz), (sx_*ix, sy_*hy, sz_*iz), (sx_*ix, sy_*iy, sz_*hz), (sx_, sy_, sz_))
    return Mesh(P, N)

def kapsul(r, h, seg=24):
    """Silinder berujung membulat (kapsul) sepanjang sumbu Y."""
    r = float(r); body = max(0.0, float(h) - 2 * r)
    prof = [(r * math.sin(a), -body / 2 - r * math.cos(a)) for a in np.linspace(1e-3, math.pi / 2, 6)]
    prof += [(r * math.sin(a), body / 2 - r * math.cos(a)) for a in np.linspace(math.pi / 2, math.pi - 1e-3, 6)]
    return bubut(prof, seg, halus=True)

def bubut(profil, seg=32, halus=False, tutup=True):
    """Benda putar (lathe) mengelilingi sumbu Y. profil = [(r, y), ...] dari bawah ke atas.
    halus=True untuk bola/kubah (normal profil dirata-rata). tutup=False untuk mangkuk/corong terbuka."""
    pr = np.array(profil, float); P, N = [], []
    th = np.linspace(0, 2 * np.pi, seg + 1)
    segn = []
    for i in range(len(pr) - 1):
        dr, dy = pr[i + 1] - pr[i]; l = math.hypot(dr, dy) + 1e-9; segn.append((dy / l, -dr / l))
    def pn(i, j):  # normal 2D (nr, ny) untuk titik i pada segmen j
        if not halus: return segn[j]
        a = segn[max(0, i - 1)] if i > 0 else segn[0]; b = segn[min(i, len(segn) - 1)]
        v = np.array(a) + np.array(b); return v / (np.linalg.norm(v) + 1e-9)
    for j in range(len(pr) - 1):
        r0, y0 = pr[j]; r1, y1 = pr[j + 1]; n0 = pn(j, j); n1 = pn(j + 1, j)
        for k in range(seg):
            c0, s0, c1, s1 = math.cos(th[k]), math.sin(th[k]), math.cos(th[k + 1]), math.sin(th[k + 1])
            a = (r0 * c0, y0, r0 * s0); b = (r0 * c1, y0, r0 * s1); c = (r1 * c1, y1, r1 * s1); d = (r1 * c0, y1, r1 * s0)
            na = (n0[0] * c0, n0[1], n0[0] * s0); nb = (n0[0] * c1, n0[1], n0[0] * s1)
            nc = (n1[0] * c1, n1[1], n1[0] * s1); nd = (n1[0] * c0, n1[1], n1[0] * s0)
            _quad(P, N, a, d, c, b, na, nd, nc, nb)
    for (r, y), ny in ((pr[0], -1), (pr[-1], 1)):
        if r > 1e-6 and tutup:
            for k in range(seg):
                a = (0, y, 0); b = (r * math.cos(th[k]), y, r * math.sin(th[k])); c = (r * math.cos(th[k + 1]), y, r * math.sin(th[k + 1]))
                P.append((a, b, c) if ny < 0 else (a, c, b)); N.append(((0, ny, 0),) * 3)
    return Mesh(P, N)

def silinder(r, h, seg=32): return bubut([(r, -h / 2), (r, h / 2)], seg)
def kerucut(r, h, seg=32): return bubut([(r, 0), (1e-4, h)], seg)
def bola(r, seg=28):
    prof = [(r * math.sin(a), -r * math.cos(a)) for a in np.linspace(1e-3, math.pi - 1e-3, seg // 2 + 1)]
    return bubut(prof, seg, halus=True)

def cincin(r_luar_fn, r_dalam, h, seg=96):
    """Pelat/ring diekstrusi sepanjang Y (berpusat). r_luar_fn: angka atau fungsi(theta)->r. Untuk roda gigi, ring, cakram."""
    f = r_luar_fn if callable(r_luar_fn) else (lambda t, R=r_luar_fn: R)
    th = np.linspace(0, 2 * np.pi, seg + 1); P, N, UV = [], [], []
    ro = np.array([f(t) for t in th]); y0, y1 = -h / 2, h / 2
    for k in range(seg):
        c0, s0, c1, s1 = math.cos(th[k]), math.sin(th[k]), math.cos(th[k + 1]), math.sin(th[k + 1])
        o0 = (ro[k] * c0, ro[k] * s0); o1 = (ro[k + 1] * c1, ro[k + 1] * s1)
        i0 = (r_dalam * c0, r_dalam * s0); i1 = (r_dalam * c1, r_dalam * s1)
        for y, n in ((y1, (0, 1, 0)), (y0, (0, -1, 0))):
            q = [(i0[0], y, i0[1]), (i1[0], y, i1[1]), (o1[0], y, o1[1]), (o0[0], y, o0[1])]
            uq = [(r_dalam, k / seg), (r_dalam, (k + 1) / seg), (ro[k + 1], (k + 1) / seg), (ro[k], k / seg)]
            if n[1] < 0: q = q[::-1]; uq = uq[::-1]
            _quad(P, N, *q, n, n, n, n); UV += [(uq[0], uq[1], uq[2]), (uq[0], uq[2], uq[3])]
        ex, ez = o1[0] - o0[0], o1[1] - o0[1]; l = math.hypot(ex, ez) + 1e-9; n = (ez / l, 0, -ex / l)
        if n[0] * (o0[0] + o1[0]) + n[2] * (o0[1] + o1[1]) < 0: n = (-n[0], 0, -n[2])
        _quad(P, N, (o0[0], y0, o0[1]), (o0[0], y1, o0[1]), (o1[0], y1, o1[1]), (o1[0], y0, o1[1]), n, n, n, n)
        UV += [((ro[k], 0),) * 3, ((ro[k], 0),) * 3]
        if r_dalam > 1e-6:
            ni0 = (-c0, 0, -s0); ni1 = (-c1, 0, -s1)
            _quad(P, N, (i1[0], y0, i1[1]), (i1[0], y1, i1[1]), (i0[0], y1, i0[1]), (i0[0], y0, i0[1]), ni1, ni1, ni0, ni0)
            UV += [((r_dalam, 0),) * 3, ((r_dalam, 0),) * 3]
    return Mesh(P, N, UV)

def roda_gigi(r, gigi=16, h=0.15, lubang=0.1, tinggi=None):
    t_h = tinggi if tinggi else r * 0.14
    def f(t):
        u = (t * gigi / (2 * math.pi)) % 1.0
        k = 1.0 if 0.15 < u < 0.45 else (u / 0.15 if u <= 0.15 else (max(0, (0.6 - u) / 0.15) if u < 0.6 else 0))
        return r - t_h / 2 + t_h * min(1, k)
    return cincin(f, lubang, h, seg=gigi * 12)

def sapuan(jalur, r=0.05, seg=14, tutup=True, rapat=1.0):
    """Tabung mengikuti jalur 3D (kabel, pipa bengkok, benang, kawat, aliran air).
    r boleh angka, larik per titik, atau fungsi(s 0..1)->r.  UV: u = panjang jalur x rapat (untuk garis alir air),
    v = keliling 0..1."""
    pts = np.asarray(jalur, float); P, N, UV = [], [], []
    n = len(pts); sfrac = np.linspace(0, 1, n)
    rr = np.array([r(x) for x in sfrac]) if callable(r) else (np.full(n, r) if np.ndim(r) == 0 else np.asarray(r, float))
    seglen = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; uu = seglen * rapat
    tang = np.gradient(pts, axis=0); tang /= np.linalg.norm(tang, axis=1, keepdims=True) + 1e-9
    up = np.array([0, 1, 0]) if abs(tang[0][1]) < 0.9 else np.array([1, 0, 0])
    nrm = np.cross(tang[0], up); nrm /= np.linalg.norm(nrm); rings = []
    for i in range(n):
        if i > 0:
            nrm = nrm - tang[i] * np.dot(nrm, tang[i]); nrm /= np.linalg.norm(nrm) + 1e-9
        bn = np.cross(tang[i], nrm)
        rings.append([(math.cos(a_) * nrm + math.sin(a_) * bn) for a_ in np.linspace(0, 2 * np.pi, seg + 1)])
    vv = np.linspace(0, 1, seg + 1)
    for i in range(n - 1):
        for k in range(seg):
            a_, b_ = rings[i][k], rings[i][k + 1]; c_, d_ = rings[i + 1][k + 1], rings[i + 1][k]
            pa, pb = pts[i] + rr[i] * a_, pts[i] + rr[i] * b_; pc, pd = pts[i + 1] + rr[i + 1] * c_, pts[i + 1] + rr[i + 1] * d_
            P += [(pa, pb, pc), (pa, pc, pd)]; N += [(a_, b_, c_), (a_, c_, d_)]
            ua, ub, uc, ud = (uu[i], vv[k]), (uu[i], vv[k + 1]), (uu[i + 1], vv[k + 1]), (uu[i + 1], vv[k])
            UV += [(ua, ub, uc), (ua, uc, ud)]
    if tutup:
        for i, sg in ((0, -1), (n - 1, 1)):
            for k in range(seg):
                tri = (pts[i], pts[i] + rr[i] * rings[i][k], pts[i] + rr[i] * rings[i][k + 1])
                P.append(tri if sg > 0 else tri[::-1]); N.append((tang[i] * sg,) * 3); UV.append(((uu[i], 0),) * 3)
    return Mesh(P, N, UV)

def heliks(r, tinggi, putaran, n_per=24):
    t = np.linspace(0, 2 * np.pi * putaran, int(putaran * n_per) + 2)
    return np.stack([r * np.cos(t), np.linspace(0, tinggi, len(t)), r * np.sin(t)], 1)

def busur_jalur(r, a0, a1, n=40, y=0):
    t = np.radians(np.linspace(a0, a1, n)); return np.stack([r * np.cos(t), np.full(n, y), r * np.sin(t)], 1)

def torus(R, r, seg=48, seg2=12):
    return sapuan(busur_jalur(R, 0, 360, seg + 1), r, seg2, tutup=False)

def bezier(p0, p1, p2, p3, n=30):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = map(np.asarray, (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3

# ---------------------------------------------------------------- detail mekanis (pakai banyak supaya benda tidak polos)
def baut(r=0.045, h=0.04):
    """Kepala baut segi enam + ring, menghadap +Y."""
    return cincin(r, 0.0, h, seg=6).geser(0, h / 2, 0) + cincin(r * 1.35, 0.0, h * 0.35, seg=24)

def lingkar_baut(R, n, r=0.045, h=0.04, sudut0=0):
    """n baut melingkar berjari-jari R di bidang XZ, menghadap +Y (putar mesh sesuai bidang tujuan)."""
    m = None
    for k in range(n):
        a = math.radians(sudut0 + k * 360 / n)
        b = baut(r, h).geser(R * math.cos(a), 0, R * math.sin(a)); m = b if m is None else m + b
    return m

def flens(r_luar, r_dalam, tebal, n_baut=6, r_baut=None):
    """Flens (piringan sambungan) sumbu Y dengan baut di permukaan atas."""
    rb = r_baut if r_baut else (r_luar + r_dalam) / 2
    return cincin(r_luar, r_dalam, tebal, seg=48) + lingkar_baut(rb, n_baut, r=(r_luar - r_dalam) * 0.18, h=tebal * 0.6).geser(0, tebal / 2, 0)

def sirip_aksial(R, panjang, n=24, tinggi=0.06, tebal=0.035, lewati=()):
    """Sirip pendingin memanjang di sekeliling silinder bersumbu Y."""
    m = None
    for k in range(n):
        if k in lewati: continue
        f = kotak(tebal, panjang, tinggi).geser(0, 0, R + tinggi / 2 - 0.01).putar(ry=k * 360 / n)
        m = f if m is None else m + f
    return m

def pelat_nama(w, h, baris=3):
    """Pelat nama logam tipis dengan garis-garis 'tulisan' timbul (menghadap +Z)."""
    m = kotak(w, h, 0.02)
    for i in range(baris):
        y = h * 0.3 - i * h * 0.3
        m = m + kotak(w * (0.75 - 0.15 * (i % 2)), h * 0.08, 0.03).geser(0, y, 0.01)
    return m

def rumah_silinder(r, h, flens_a=True, flens_b=True, sirip=8, baut=6):
    """Rumah silinder detail siap pakai (flens, baut, & sirip pendingin) dalam 1 panggilan."""
    m = silinder(r, h)
    if sirip > 0:
        m = m + sirip_aksial(r, h * 0.72, n=sirip, tinggi=r * 0.14, tebal=max(0.02, r * 0.08))
    if flens_a:
        m = m + flens(r * 1.24, r * 0.88, max(0.04, h * 0.08), n_baut=baut).geser(0, h / 2, 0)
    if flens_b:
        m = m + flens(r * 1.24, r * 0.88, max(0.04, h * 0.08), n_baut=baut).putar(rx=180).geser(0, -h / 2, 0)
    return m

def sudu_lembar(r0, r1, lengkung, tinggi, n=14, tebal=0.02):
    """Satu sudu melengkung berupa lembaran (bukan pipa), sumbu putar Y."""
    P, N = [], []
    t = np.linspace(0, 1, n); ang = lengkung * t; rr = r0 + (r1 - r0) * t
    pts = np.stack([rr * np.cos(ang), np.zeros(n), rr * np.sin(ang)], 1)
    m = None
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]; d = b - a; L = np.linalg.norm(d)
        seg = kotak(L * 1.05, tinggi, tebal).putar(ry=-math.degrees(math.atan2(d[2], d[0]))).geser(*((a + b) / 2))
        m = seg if m is None else m + seg
    return m

def saring_bangun(m0, m, cara, q):
    """Ambil sebagian segitiga sesuai progres pembentukan q (0..1). m0 = mesh lokal (untuk urutan), m = mesh dunia.
    Mengembalikan (mesh terpotong, penanda segitiga tepi pembentukan)."""
    ntri = len(m0.P)
    if ntri == 0: return m, None
    u = m0.UV[:, :, 0].mean(1)
    if cara == "auto": cara = "tumbuh" if (np.abs(u) > 1e-6).mean() > 0.6 else "sapu"
    if cara == "tumbuh" and (np.abs(u) > 1e-6).mean() > 0.3:
        key = u
    elif cara == "susun":
        key = np.arange(ntri, dtype=np.float32)
    else:   # sapu: bawah -> atas pada sumbu Y lokal
        key = m0.P[:, :, 1].mean(1)
    lo, hi = float(key.min()), float(key.max()); rng = max(hi - lo, 1e-6)
    thr = lo + rng * (ease_out(q) * 1.02)
    keep = key <= thr
    tepi = (thr - key[keep]) < rng * (0.06 if cara != "susun" else 0.04)
    return Mesh(m.P[keep], m.N[keep], m.UV[keep]), tepi

# ---------------------------------------------------------------- bagian & langkah
class Bagian:
    def __init__(self, nama, mesh, warna, pos=(0, 0, 0), rot=(0, 0, 0), skala=1.0, induk=None, kilap=0.0, bening=0.0, air=None):
        self.nama, self.mesh, self.induk, self.kilap = nama, mesh, induk, kilap
        # air: None = benda biasa; dict(jenis="alir"|"kolam"|"radial", laju=putaran pola/dtk, pekat=0..1)
        # mesh boleh fungsi(T)->Mesh untuk bentuk yang berubah tiap frame (pancuran, gelombang)
        self.air = air
        self.bening = bening      # 0 = padat; 0.3–0.6 = tembus pandang (air, kaca)
        self.warna = np.array(PAL.get(warna, warna) if isinstance(warna, str) else warna, float) / 255
        self.pos0, self.rot0, self.skala0 = tuple(pos), tuple(rot), skala
        self.id = 0

class Kam:
    """Kamera orbit. Tiap nilai boleh tuple (awal, akhir) untuk gerak dalam satu langkah."""
    def __init__(self, target=(0, 0.6, 0), yaw=-30, pitch=18, jarak=6.0, fov=30):
        self.target, self.yaw, self.pitch, self.jarak, self.fov = target, yaw, pitch, jarak, fov
    def at(self, p):
        def v(x):
            if isinstance(x, tuple) and len(x) == 2 and np.ndim(x[0]) == np.ndim(x[1]) and (np.ndim(x[0]) or isinstance(x[0], (int, float))):
                if np.ndim(x[0]) == 0: return x[0] + (x[1] - x[0]) * ease(p)
            return x
        tg = self.target
        if isinstance(tg, tuple) and len(tg) == 2 and np.ndim(tg[0]) == 1: tg = lerp(tg[0], tg[1], ease(p))
        return np.array(tg, float), v(self.yaw), v(self.pitch), v(self.jarak), self.fov

class Langkah:
    """Satu langkah cerita. teks: frasa dipisah '|'  (tiap frasa = satu caption).
    baru: bagian yang masuk di langkah ini (animasi masuk + sorot emas + pop).
    label: {nama_bagian: 'TEKS'} atau {nama: ('TEKS', warna_bar, (dx,dy,dz))}.
    sorot: bagian yang diberi garis emas sepanjang langkah.  tampil: hanya bagian ini yang terlihat.
    sembunyi: bagian yang disembunyikan mulai langkah ini.  gerak: fungsi(c) untuk animasi khusus.
    masuk: arah datang bagian baru ('atas','kiri','kanan','depan','skala').  selamat=True untuk penutup."""
    def __init__(self, teks, kam=None, baru=(), label=None, sorot=(), tampil=None, sembunyi=(),
                 gerak=None, masuk="atas", selamat=False, lantai_emas=False, sfx=None, dengung=False,
                 bangun="auto", lama_bangun=1.4, fokus=None, zoom=1.0, sendiri=0, muncul=None, outro=False,
                 tema=None):
        # fyp5: tandai SATU kata kunci per kalimat dengan *bintang* -> kotak kuning di caption
        self.teks = teks; self.frasa_asli = [f.strip() for f in teks.split("|") if f.strip()]
        self.frasa = [f.replace("*", "") for f in self.frasa_asli]
        self.outro = outro       # langkah penutup otomatis "Follow WanDrone Palembang!" (dibuat mesin)
        self.tema = tema         # opsional: ganti latar interaktif per langkah (multi-lokasi)
        self.kam = kam; self.baru = list(baru); self.label = label or {}; self.sorot = list(sorot)
        self.tampil = tampil; self.sembunyi = list(sembunyi); self.gerak = gerak; self.masuk = masuk
        self.selamat = selamat; self.lantai_emas = lantai_emas; self.sfx = sfx or []
        self.dengung = dengung   # True: dengung mesin halus sepanjang langkah (benda berputar/menyala)
        # bangun: cara komponen baru dibentuk (jangan muncul tiba-tiba). Teks atau dict {nama: cara}.
        #   "tumbuh" = terbentuk mengikuti jalurnya (kawat, kumparan, pegas, pipa, air)
        #   "susun"  = potongan muncul satu per satu sesuai urutan dibuat (sirip, baut, sudu, kumparan per gigi)
        #   "sapu"   = terbentuk lapis demi lapis dari bawah ke atas dengan garis emas di tepi pembentukan
        #   "auto"   = tumbuh bila bagian dibuat dari sapuan, selain itu sapu;  "masuk" = cara lama (datang dari arah `masuk`)
        self.bangun = bangun; self.lama_bangun = lama_bangun
        # fokus: daftar sepanjang jumlah frasa. Tiap isi = nama bagian / daftar nama / ("titik", (x,y,z), ukuran) / None.
        #        Kamera meluncur & zoom ke benda yang SEDANG DISEBUT di frasa itu (seperti referensi).
        # zoom: pengali jarak saat fokus (<1 lebih dekat).  sendiri: n frasa pertama hanya bagian baru yang tampil
        # (komponen dikenalkan sendirian dulu, lalu rakitan muncul).  muncul: {nama: indeks_frasa} bagian baru baru
        # muncul & dibentuk saat frasa itu diucapkan (label ikut muncul saat itu).
        self.fokus = fokus; self.zoom = zoom; self.sendiri = sendiri; self.muncul = muncul or {}

# ---------------------------------------------------------------- konteks animasi
class Ctx:
    def __init__(self, vid, li, p, t, T, dur):
        self.v, self.li, self.p, self.t, self.T, self.dur = vid, li, p, t, T, dur
        self.over = {}; self.tetap = {}; self.efek = []; self.sorot_ekstra = set(); self.label_ekstra = {}; self.warna_ekstra = {}; self.tembus_ekstra = {}
    def pose(self, nama, pos=None, rot=None, skala=None, tetap=False):
        """Ubah pose bagian di frame ini. tetap=True: pose akhir langkah dibawa ke langkah berikutnya."""
        d = self.over.setdefault(nama, {})
        if pos is not None: d["pos"] = tuple(pos)
        if rot is not None: d["rot"] = tuple(rot)
        if skala is not None: d["skala"] = skala
        if tetap: self.tetap.setdefault(nama, {}).update(d)
    def antar(self, a, b, p0=0.0, p1=1.0, fn=ease):
        """Nilai a->b antara progres p0..p1 langkah ini."""
        q = clamp01((self.p - p0) / max(1e-6, p1 - p0)); return lerp(a, b, fn(q))
    def sorot(self, *nama): self.sorot_ekstra.update(nama)
    def warna(self, nama, warna):
        """Ganti warna bagian di frame ini (mis. bohlam menyala, kumparan panas)."""
        self.warna_ekstra[nama] = np.array(PAL.get(warna, warna) if isinstance(warna, str) else warna, float) / 255
    def label(self, nama, teks, bar=EMAS, off=(0, 0, 0)): self.label_ekstra[nama] = (teks, bar, off)
    def tembus(self, *nama, kadar=0.8):
        """Mode x-ray: bagian jadi tembus pandang (kaca/hantu) dengan garis tepi terang, isinya terlihat."""
        for n in nama: self.tembus_ekstra[n] = kadar
    def alir(self, jalur, warna="air", n=40, laju=0.55, ukuran=3, seed=2):
        """Partikel yang mengalir di sepanjang jalur 3D (air di dalam pipa/casing, arus listrik di kabel)."""
        self.efek.append(("alir", np.asarray(jalur, float), warna, n, laju, ukuran, seed))
    def angin(self, asal, arah, n=30, laju=1.3, sebar=0.25, umur=0.9, panjang=0.18, warna=(200, 235, 250), seed=5):
        """Garis-garis angin/aliran udara yang melesat (seperti udara keluar dari kipas di referensi)."""
        self.efek.append(("angin", asal, arah, n, laju, sebar, umur, panjang, warna, seed))
    def tanda_putar(self, pusat, r, sumbu=(0, 1, 0), cepat=1.0):
        """Dua busur emas putus-putus mengitari benda yang berputar (penanda gerak seperti di referensi)."""
        self.busur(pusat, r, sumbu, 0, 140, putar=self.T * 110 * cepat, putus=False, tebal=2)
        self.busur(pusat, r * 1.12, sumbu, 0, 100, putar=self.T * 110 * cepat + 180, putus=True, tebal=2)
    def semprot(self, asal, arah, warna="air", n=40, laju=1.3, sebar=0.3, umur=1.2, ukuran=2, grav=-3.0, seed=1):
        self.efek.append(("semprot", asal, arah, warna, n, laju, sebar, umur, ukuran, grav, seed))
    def busur(self, pusat, r, sumbu=(0, 1, 0), a0=0, a1=360, warna=EMAS, putus=True, tebal=2, putar=0.0):
        self.efek.append(("busur", pusat, r, sumbu, a0, a1, warna, putus, tebal, putar))
    def kilau(self, pos, ukuran=7, fase=0.0):
        self.efek.append(("kilau", pos, ukuran, fase))
    def garis(self, p0, p1, warna=(255, 255, 255), tebal=1):
        self.efek.append(("garis", p0, p1, warna, tebal))
    def gelombang_panas(self, pos, n=3, lebar=0.5):
        self.efek.append(("panas", pos, n, lebar))

# ---------------------------------------------------------------- video
class Video:
    def __init__(self, judul, tema="studio", bahasa="id", warna_latar=None):
        self.judul, self.tema, self.bahasa = judul, tema, bahasa
        self.bagian = {}; self.langkah = []; self._id = 1; self.warna_latar = warna_latar
        self._bg_cache = None; self._proc = None
        self.potong = True      # kamera berganti sudut di setiap frasa (transisi mulus)
        self.waktu_manual = None   # (daftar mulai frasa, total dtk) untuk meniru waktu video lain
        self.kepala = 0.0          # dtk awal yang menampilkan benda jadi (loop seperti referensi)
        self.ekor_dtk = 0.7
        self.konfeti = False       # penutup tanpa konfeti & lingkaran emas (pilihan pengguna)
        self.transisi = 1.15       # lama transisi kamera antarfrasa (dtk, tenang & mulus)
        # ---- fyp5 (desain fyp4)
        self.ekor_dtk = 0.0        # tanpa ekor loop: video ditutup outro follow
        self.intro = True          # intro thumbnail 2,65 dtk
        self.outro = True          # outro follow (profil, kursor klik Follow, "WanDrone Palembang!")
        self.chip_thumb = None     # chip krem thumbnail: (label, nilai), bawaan ("Cara kerja <judul>", "simpel!")
        self.stempel_thumb = None  # stempel thumbnail opsional: ("95%", "fakta singkat") — angka harus ada di video
        self.judul_thumb = None    # teks judul thumbnail, mis. "Rakit *POMPA AIR*|dari nol!" (| = ganti baris)
        self.profil = dict(username="wan.drone.plg", nama="WanDrone Palembang", platform="Instagram", foto=None)
        self.t_outro = None

    def tambah(self, nama, mesh, warna, **kw):
        b = Bagian(nama, mesh, warna, **kw); b.id = self._id; self._id += 1; self.bagian[nama] = b; return b

    def cerita(self, *langkah):
        self.langkah = list(langkah)
        # wanvid1: kalimat VO terakhir selalu "Follow WanDrone Palembang!" (langkah outro otomatis,
        # benda jadi tetap bekerja seperti langkah penutup, tanpa caption — teks outro yang tampil)
        if self.outro and not (self.langkah and self.langkah[-1].outro):
            last = self.langkah[-1]
            self.langkah.append(Langkah("Follow WanDrone Palembang!" if self.bahasa != "en" else "Follow WanDrone Palembang!",
                                        gerak=last.gerak, dengung=last.dengung, outro=True))

    def cps_frasa(self, li, fi):
        """Kecepatan ketik caption frasa ini: selesai diketik dalam ±60% waktu frasa (min 24 huruf/dtk)."""
        fs = [m for m, l, _ in self.frasa if l == li]; L = self.langkah[li]
        e = fs[fi + 1] if fi + 1 < len(fs) else (self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi)
        n = len(L.frasa[fi]); return max(24.0, n / max(0.25, (e - fs[fi]) * 0.6))

    # ---------- waktu
    @staticmethod
    def suku_kata(s):
        s = s.lower(); s = re.sub(r"[^a-z]", " ", s)
        n = 0
        for w in s.split():
            n += max(1, len(re.findall(r"(ai|au|oi|ei|[aiueoy])", w)))
        return n

    def susun_waktu(self, vo=None, laju=None):
        """Hitung waktu mulai tiap frasa. Dengan VO: diselaraskan ke jeda suara; tanpa VO: dari jumlah suku kata."""
        fr = [(li, f) for li, L in enumerate(self.langkah) for f in L.frasa]
        if self.waktu_manual:
            mulai, total = self.waktu_manual
            assert len(mulai) == len(fr), f"waktu_manual butuh {len(fr)} angka"
            self.frasa = [(mulai[i], fr[i][0], fr[i][1]) for i in range(len(fr))]
            self.l_mulai = [min(m for m, l, _ in self.frasa if l == li) for li in range(len(self.langkah))]
            self.kepala = max(self.kepala, self.l_mulai[0]); self.l_mulai[0] = 0.0
            self.durasi_isi = total; self.ekor = 0.0; self.total = total; self.vo = vo
            return self
        bobot = []
        for li, f in fr:
            # tempo referensi: ±2,7 kata/dtk (Inggris), caption 0,8–1,4 dtk, jeda ±0,45 dtk sesudah kalimat
            if self.bahasa == "en": b = len(f.split()) / (laju or 3.7)
            else: b = self.suku_kata(f) / (laju or 5.5)
            if re.search(r"[.!?]$", f): b += 0.22
            elif f.endswith(","): b += 0.10
            bobot.append(max(0.6, b))
        if vo:
            seg = deteksi_ucapan(vo); dur_vo = durasi(vo)
            tot_bicara = sum(e - s for s, e in seg); cum = np.cumsum([0] + bobot) / sum(bobot)
            def t_dari(fr_):
                need = fr_ * tot_bicara; acc = 0
                for s, e in seg:
                    if acc + (e - s) >= need - 1e-6: return s + (need - acc)
                    acc += e - s
                return seg[-1][1]
            mulai = [t_dari(c) for c in cum[:-1]]
            # 1) awal tiap KALIMAT (diakhiri . ! ?) ditempel ke awal potongan ucapan bila cocok, atau boleh di tengah
            #    potongan (kalimat dibaca tanpa jeda). Perkiraan awal = proporsi suku kata/kata murni di waktu bicara.
            starts = [a_ for a_, b_ in seg]; gaps = [starts[0]] + [starts[i] - seg[i - 1][1] for i in range(1, len(seg))]
            k_idx = [0] + [i + 1 for i in range(len(fr) - 1) if re.search(r"[.!?]$", fr[i][1])]
            murni = [(len(f.split()) if self.bahasa == "en" else self.suku_kata(f)) for _, f in fr]
            cm = np.cumsum([0] + murni) / sum(murni)
            est = [t_dari(cm[i]) for i in k_idx]; n = len(est)
            cands = []
            for k in range(n):
                cs = [(st_, abs(est[k] - st_) - 1.2 * min(g_, 0.8)) for st_, g_ in zip(starts, gaps) if abs(est[k] - st_) < 3.0]
                cs.append((est[k], 1.8))                      # di tengah potongan (tanpa jeda), dihindari bila ada jeda dekat
                if k == 0: cs = [(0.0, 0.0)]
                cands.append(cs)
            INF = 1e9; C = [[INF] * len(cands[k]) for k in range(n)]; P = [[-1] * len(cands[k]) for k in range(n)]
            C[0][0] = 0
            for k in range(1, n):
                for j, (tj, cj) in enumerate(cands[k]):
                    for i, (ti, _) in enumerate(cands[k - 1]):
                        if C[k - 1][i] < INF and tj > ti + 0.35 and C[k - 1][i] + cj < C[k][j]:
                            C[k][j] = C[k - 1][i] + cj; P[k][j] = i
            pilih_t = None
            if min(C[n - 1]) < INF / 2:
                j = min(range(len(cands[n - 1])), key=lambda j: C[n - 1][j]); pilih_t = [0.0] * n
                for k in range(n - 1, -1, -1): pilih_t[k] = cands[k][j][0]; j = P[k][j]
            if pilih_t:
                lt = list(pilih_t) + [seg[-1][1]]
                for k in range(n):        # 2) frasa di dalam kalimat: proporsional bobot di rentang ucapan kalimat itu
                    i0 = k_idx[k]; i1 = k_idx[k + 1] if k + 1 < n else len(fr)
                    a_, b_ = lt[k], lt[k + 1]
                    sub = [(max(x, a_), min(y, b_)) for x, y in seg if y > a_ and x < b_]
                    tot = sum(y - x for x, y in sub) or (b_ - a_); w = np.cumsum([0] + bobot[i0:i1]) / sum(bobot[i0:i1])
                    for q, i in enumerate(range(i0, i1)):
                        need = w[q] * tot; acc = 0; tt = a_
                        for x, y in sub:
                            if acc + (y - x) >= need - 1e-6: tt = x + (need - acc); break
                            acc += y - x
                        pv = fr[i - 1][1] if i > 0 else ""
                        win = 0.6 if pv.endswith(",") else 0.35
                        near = [x for x, y in sub if abs(x - tt) < win]
                        mulai[i] = min(near, key=lambda x: abs(x - tt)) if (near and q > 0) else (a_ if q == 0 else tt)
            else:
                for i in range(1, len(mulai)):
                    near = min(starts, key=lambda s_: abs(s_ - mulai[i]))
                    if abs(near - mulai[i]) < 0.35: mulai[i] = near
            mulai[0] = 0.0; akhir_bicara = seg[-1][1]; total = max(dur_vo, akhir_bicara) + 0.3
        else:
            mulai = list(np.cumsum([0] + bobot[:-1])); total = mulai[-1] + bobot[-1] + 0.4
        self.frasa = [(mulai[i], fr[i][0], fr[i][1]) for i in range(len(fr))]
        self.l_mulai = []
        for li in range(len(self.langkah)):
            self.l_mulai.append(min(m for m, l, _ in self.frasa if l == li))
        self.l_mulai[0] = 0.0
        self.durasi_isi = total; self.ekor = self.ekor_dtk
        self.total = total + self.ekor
        self.vo = vo
        # fyp5: outro mulai sehingga klik Follow (T_OUT+1,70) jatuh tepat di kata "Follow"
        if self.outro and self.langkah[-1].outro:
            s_out = self.l_mulai[-1]; s_sel = self.l_mulai[-2] if len(self.l_mulai) > 1 else 0
            self.t_outro = max(s_sel + 0.6, s_out - 1.70)
            akhir = self.t_outro + OUTRO_DUR
            if vo: akhir = max(akhir, max(e for _, e in deteksi_ucapan(vo)) + 0.25)
            self.durasi_isi = self.total = max(akhir, self.l_mulai[-1] + 0.5)
        return self

    def _langkah_di(self, t):
        if t < self.kepala: return len(self.langkah) - 1, 0.97, False
        if t >= self.durasi_isi: return 0, 0.04 * (t - self.durasi_isi) / self.ekor, True
        li = max(i for i, s in enumerate(self.l_mulai) if s <= t + 1e-6)
        s = self.l_mulai[li]; e = self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi
        return li, (t - s) / max(1e-6, e - s), False

    def _caption_di(self, t):   # (mesin asal; fyp5 memakai Perender._caption)
        if t >= self.durasi_isi or t < self.kepala: return None
        cur = None
        for m, l, f in self.frasa:
            if m <= t + 1e-6: cur = (m, f)
        return cur

    # ---------- keadaan per frame
    def keadaan(self, t):
        li, p, ekor = self._langkah_di(t)
        L = self.langkah[li]
        s = self.l_mulai[li]; e = self.l_mulai[li + 1] if li + 1 < len(self.l_mulai) else self.durasi_isi
        dur = e - s; tl = p * dur
        fs = [m for m, l, _ in self.frasa if l == li] or [s]
        fi = max([0] + [k for k, m in enumerate(fs) if m <= t + 1e-6])
        if ekor or t < self.kepala: fi = 0
        # pose bawaan + pose tetap dari langkah sebelumnya + bagian yang sudah masuk
        pose = {n: {"pos": b.pos0, "rot": b.rot0, "skala": b.skala0} for n, b in self.bagian.items()}
        masuk = set(); sembunyi = set()
        for j in range(li):
            Lj = self.langkah[j]; masuk.update(Lj.baru); sembunyi.update(Lj.sembunyi)
            sembunyi.difference_update(Lj.baru)
            if Lj.gerak:
                sj = self.l_mulai[j]; ej = self.l_mulai[j + 1]
                cj = Ctx(self, j, 1.0, ej - sj, ej, ej - sj); Lj.gerak(cj)
                for n, d in cj.tetap.items(): pose[n].update(d)
        masuk.update(L.baru); sembunyi.update(L.sembunyi); sembunyi.difference_update(L.baru)
        c = Ctx(self, li, p, tl, t, dur)
        if L.gerak: L.gerak(c)
        for n, d in c.over.items(): pose[n].update(d)
        # animasi masuk bagian baru
        anim_baru = {}; bangun = {}
        for n in (L.baru if (li > 0 or self.kepala > 0) else []):   # langkah pertama tanpa kepala: langsung tampil
            cara = L.bangun.get(n, "auto") if isinstance(L.bangun, dict) else L.bangun
            t0n = (fs[L.muncul[n]] - s) if (n in L.muncul and L.muncul[n] < len(fs)) else 0.0
            if cara and cara != "masuk":
                lama = min(L.lama_bangun, max(0.3, (dur - t0n) * 0.8))
                q = clamp01((tl - t0n) / lama)
                if q < 1: bangun[n] = (cara, q)
                continue
            q = clamp01(tl / 0.85)
            if q < 1:
                off = {"atas": (0, 1.6, 0), "kiri": (-2.2, 0, 0), "kanan": (2.2, 0, 0), "depan": (0, 0, 2.0), "skala": (0, 0, 0)}[L.masuk]
                anim_baru[n] = (1 - ease(q), off, 0.78 + 0.22 * ease(q))
        vis = [n for n in self.bagian if n in masuk and n not in sembunyi]
        if L.tampil is not None: vis = [n for n in L.tampil]
        if t >= self.kepala and not ekor:
            vis = [n for n in vis if not (n in L.muncul and L.muncul[n] < len(fs) and fi < L.muncul[n])]
            if fi < L.sendiri: vis = [n for n in vis if n in L.baru or (L.tampil and n in L.tampil)]
        sorot = set(L.sorot) | c.sorot_ekstra
        if tl < 0.9: sorot |= set(L.baru)
        labels = dict(L.label); labels.update(c.label_ekstra)
        label_mulai = {}
        for nm in labels:          # label muncul saat namanya disebut (frasa fokus / muncul), bukan di awal langkah
            k = L.muncul.get(nm)
            if k is None and L.fokus:
                for i, f in enumerate(L.fokus):
                    if f == nm or (isinstance(f, (list, tuple)) and nm in f and f[0] != "titik"): k = i; break
            label_mulai[nm] = fs[k] if (k is not None and k < len(fs)) else s
        labels = {nm: v_ for nm, v_ in labels.items() if t >= label_mulai[nm] - 1e-6}
        f_s = fs[fi] if fs else s; f_e = fs[fi + 1] if fi + 1 < len(fs) else e
        fp = clamp01((t - f_s) / max(1e-6, f_e - f_s))
        if ekor: fi, fp = 0, 0.0
        if t < self.kepala: c.efek = []; labels = {}; anim_baru = {}; sorot = set(); bangun = {}; label_mulai = {}
        return dict(label_mulai=label_mulai, bangun=bangun, kepala=t < self.kepala, fi=fi, fp=fp, T=t, li=li, p=p, tl=tl, ekor=ekor, L=L, ctx=c, pose=pose, vis=vis, anim_baru=anim_baru,
                    sorot=sorot, labels=labels if not ekor else {}, dur=dur)

    def dunia(self, nama, pose, anim_baru, _memo=None):
        _memo = {} if _memo is None else _memo
        if nama in _memo: return _memo[nama]
        b = self.bagian[nama]; d = pose[nama]
        sk = d["skala"]; pos = np.array(d["pos"], float)
        if nama in anim_baru:
            k, off, s = anim_baru[nama]; pos = pos + np.array(off) * k
            sk = (np.array(sk if np.ndim(sk) else (sk,) * 3) * s)
        M = mat4(pos, d["rot"], sk)
        if b.induk: M = self.dunia(b.induk, pose, anim_baru, _memo) @ M
        _memo[nama] = M; return M

# ---------------------------------------------------------------- audio util
def durasi(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

def deteksi_ucapan(f, db=-35, jeda=0.22):
    out = subprocess.run(["ffmpeg", "-i", f, "-af", f"silencedetect=n={db}dB:d={jeda}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    D = durasi(f); seg = []; cur = 0.0
    for i, s in enumerate(ss):
        if s > cur + 0.05: seg.append((cur, s))
        cur = se[i] if i < len(se) else D
    if cur < D - 0.05: seg.append((cur, D))
    return seg or [(0, D)]

# ---------------------------------------------------------------- render
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16
BAYER_L = np.tile(BAYER, (LH // 4, LW // 4))

def _font(nama, size):
    for p in (os.path.join(ASSET, nama), f"/usr/share/fonts/truetype/dejavu/{nama}"):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

class Perender:
    def __init__(self, vid):
        self.v = vid
        exe = os.path.join(os.getcwd(), "raster_bin.exe" if os.name == "nt" else "raster_bin")
        src = os.path.join(HERE, "raster.c")
        if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
            subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-o", exe, src, "-lm"])
        self.proc = subprocess.Popen([exe, str(LW), str(LH), "4", "0"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.f_tag = _font("Poppins-Bold.ttf", 22)
        self._tema_cache = {}
        self.bg = self._ambil_tema(vid.tema)["bg"]
        self.bintang = buat_bintang()
        self.awan = buat_awan()
        self._prop_latar = buat_prop_latar(vid.tema)
        self._cahaya_px = buat_cahaya_parallax(vid.tema)
        self.grain, self.vig = tekstur_kertas()
        self._chip = {}
        self.cache = {n: None for n in vid.bagian}

    def _ambil_tema(self, nama):
        """Cache latar statis, properti & cahaya parallax untuk tiap tema (hemat CPU)."""
        if nama not in self._tema_cache:
            self._tema_cache[nama] = {
                "bg": latar(nama, self.v.warna_latar if nama == self.v.tema else None),
                "prop": buat_prop_latar(nama),
                "cahaya": buat_cahaya_parallax(nama),
            }
        return self._tema_cache[nama]

    def _tema_aktif(self, li):
        """Cari tema aktif di langkah `li` (mewarisi tema langkah sebelumnya bila None)."""
        for j in range(li, -1, -1):
            tm = self.v.langkah[j].tema
            if tm:
                return tm
        return self.v.tema

    def _kam_param(self, t):
        """Parameter kamera mentah (target, yaw, pitch, jarak, fov) pada waktu t, tanpa transisi."""
        st = self.v.keadaan(t); li = st["li"]; kam = None
        for j in range(li, -1, -1):
            if self.v.langkah[j].kam is not None: kam = self.v.langkah[j].kam; break
        kam = kam or Kam()
        tg, yaw, pitch, dist, fov = kam.at(st["p"] if self.v.langkah[li].kam is not None else 1.0)
        L = self.v.langkah[li]; fk = None
        if L.fokus and not st["kepala"] and st["fi"] < len(L.fokus): fk = L.fokus[st["fi"]]
        if fk is not None:
            kot = self._kotak_fokus(fk, st)
            if kot is not None:
                c_, ukr = kot
                tg = c_; dist = max(1.8, ukr * 5.8 * L.zoom)
                k = st["fi"] % 4
                yaw += (0, 7, -6, 4)[k]; pitch += (0, 2, -1, 3)[k]
                dist *= 1 - 0.03 * ease(st["fp"])
                yaw += 1.0 * math.sin(t * 0.45)
                return np.array(tg, float), float(yaw), float(pitch), float(dist), fov
        if self.v.potong and not st["kepala"]:
            k = st["fi"] % 5
            yaw += (0, 10, -8, 6, -12)[k]; pitch += (0, 2, -2, 3, 1)[k]; dist *= (1.0, 0.94, 1.05, 0.96, 0.99)[k]
            dist *= 1 - 0.03 * ease(st["fp"])
        yaw += 1.0 * math.sin(t * 0.45)
        return np.array(tg, float), float(yaw), float(pitch), float(dist), fov

    def _kotak_fokus(self, fk, st):
        """Pusat & ukuran benda yang difokus (gabungan kotak batas di dunia)."""
        if isinstance(fk, tuple) and len(fk) == 3 and fk[0] == "titik":
            return np.array(fk[1], float), float(fk[2])
        names = [fk] if isinstance(fk, str) else list(fk)
        lo = np.full(3, 1e9); hi = np.full(3, -1e9); memo = {}; ada = False
        for n in names:
            if n not in self.v.bagian: continue
            b = self.v.bagian[n]
            if getattr(b, "_bb", None) is None:
                m0 = b.mesh(0.0) if callable(b.mesh) else b.mesh
                P = m0.P.reshape(-1, 3); b._bb = (P.min(0), P.max(0))
            a_, z_ = b._bb
            cor = np.array([[x, y, z] for x in (a_[0], z_[0]) for y in (a_[1], z_[1]) for z in (a_[2], z_[2])])
            M = self.v.dunia(n, st["pose"], {}, memo)
            W_ = cor @ M[:3, :3].T + M[:3, 3]; lo = np.minimum(lo, W_.min(0)); hi = np.maximum(hi, W_.max(0)); ada = True
        if not ada: return None
        ext = hi - lo
        return (lo + hi) / 2, float(max(ext[0], ext[1] * 1.6, ext[2]) * 0.90 + 0.15)

    def _titik_ganti(self, t):
        """Waktu ganti frasa/langkah terakhir sebelum t (awal transisi)."""
        cand = [m for m, _, _ in self.v.frasa if m <= t + 1e-6 and m > 1e-6] + [s_ for s_ in self.v.l_mulai if 1e-6 < s_ <= t + 1e-6]
        if self.v.kepala > 0 and t >= self.v.kepala: cand.append(self.v.kepala)
        if t >= self.v.durasi_isi: cand.append(self.v.durasi_isi)
        return max(cand) if cand else None

    def kamera(self, st):
        t = st["T"]; tg, yaw, pitch, dist, fov = self._kam_param(t)
        t0 = self._titik_ganti(t); T = self.v.transisi
        if t0 is not None and t - t0 < T and not (t >= self.v.durasi_isi):   # transisi mulus dari pose sebelumnya
            q = ease(ease((t - t0) / T))
            tg0, yaw0, pitch0, dist0, _ = self._kam_param(t0 - 1e-3)
            tg = tg0 + (tg - tg0) * q; yaw = yaw0 + (yaw - yaw0) * q; pitch = pitch0 + (pitch - pitch0) * q
            dist = dist0 * (dist / dist0) ** q
        y, pr = math.radians(yaw), math.radians(pitch)
        eye = tg + dist * np.array([math.sin(y) * math.cos(pr), math.sin(pr), math.cos(y) * math.cos(pr)])
        f = tg - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
        V = np.eye(4); V[0, :3], V[1, :3], V[2, :3] = r, u, -f; V[:3, 3] = -V[:3, :3] @ eye
        a = LW / LH; tt = math.tan(math.radians(fov) / 2); n, fa = 0.1, 100
        Pm = np.array([[1 / (a * tt), 0, 0, 0], [0, 1 / tt, 0, 0], [0, 0, -(fa + n) / (fa - n), -2 * fa * n / (fa - n)], [0, 0, -1, 0]])
        Tn = np.eye(4); Tn[1, 3] = -GESER_Y          # fyp5: objek turun sedikit, atas untuk caption
        self._cam_pose = (float(yaw), float(pitch), float(tg[0]), float(tg[1]), float(tg[2]))
        return Tn @ Pm @ V, eye

    def proyeksi(self, VP, pts):
        pts = np.atleast_2d(np.asarray(pts, float)); h = np.c_[pts, np.ones(len(pts))] @ VP.T
        w = h[:, 3:4]; ok = w[:, 0] > 0.05; w = np.where(w > 0.05, w, 0.05)
        sx = (h[:, 0:1] / w * 0.5 + 0.5) * LW; sy = (0.5 - h[:, 1:2] / w * 0.5) * LH
        return np.c_[sx, sy], w[:, 0], ok

    def frame(self, t):
        v = self.v; st = v.keadaan(t); VP, eye = self.kamera(st)
        memo = {}; tris = []; tris_b = []; tris_a = []; ids_sorot = set(); pusat = []; self._drawn_names = []; bening = {}; hantu = set(); airp = {}
        for n in st["vis"]:
            b = v.bagian[n]; M = v.dunia(n, st["pose"], st["anim_baru"], memo)
            m = (b.mesh(t) if callable(b.mesh) else b.mesh).tf(M)
            tepi = None
            if n in st["bangun"]:
                m0 = b.mesh(t) if callable(b.mesh) else b.mesh
                m, tepi = saring_bangun(m0, m, *st["bangun"][n])
                if len(m.P) == 0: continue
            k = len(m.P); arr = np.empty((k, 29), np.float32); arr[:, 23:29] = m.UV.reshape(k, 6)
            arr[:, 0:18] = np.concatenate([m.P, m.N], axis=2).reshape(k, 18)
            tb = st['ctx'].tembus_ekstra.get(n, 0.0)
            col = st['ctx'].warna_ekstra.get(n, b.warna)
            if tb > 0: col = np.asarray(col) * 0.35 + np.array([0.62, 0.80, 0.92]) * 0.65   # warna hantu kebiruan
            arr[:, 18:21] = col; arr[:, 21] = b.id; arr[:, 22] = b.kilap
            if tepi is not None and tepi.any():          # tepi yang sedang dibentuk menyala emas
                arr[tepi, 18:21] = (1.0, 0.86, 0.42); arr[tepi, 22] = 0.9
            kb = max(b.bening, tb)
            if b.air is not None:
                arr[:, 22] = -1.0; tris_a.append(arr); airp[b.id] = b.air
                if n in st["sorot"]: ids_sorot.add(b.id)
                continue
            if kb > 0: tris_b.append(arr); bening[b.id] = kb; hantu = hantu | ({b.id} if tb > 0 else set())
            else: tris.append(arr)
            pusat.append(m.P.reshape(-1, 3)); self._drawn_names.append(n)
            if n in st["sorot"]: ids_sorot.add(b.id)
        L = np.array([-0.5, 0.9, 0.6], np.float32)
        def ras(lst):
            T = np.concatenate(lst) if lst else np.zeros((0, 29), np.float32)
            self.proc.stdin.write(struct.pack("i", len(T)) + VP.astype(np.float32).tobytes() + L.tobytes() + eye.astype(np.float32).tobytes() + T.tobytes())
            self.proc.stdin.flush()
            rgb = np.frombuffer(self.proc.stdout.read(LW * LH * 3), np.uint8).reshape(LH, LW, 3)
            ids = np.frombuffer(self.proc.stdout.read(LW * LH * 2), np.uint16).reshape(LH, LW)
            zb = np.frombuffer(self.proc.stdout.read(LW * LH * 4), np.float32).reshape(LH, LW)
            nb = np.frombuffer(self.proc.stdout.read(LW * LH * 3), np.int8).reshape(LH, LW, 3).astype(np.float32) / 127
            return rgb, ids, zb, nb
        rgb, ids, zb, nb = ras(tris); zb_padat = zb
        bn = ras(tris_b) if tris_b else None
        an = ras(tris_a) if tris_a else None
        lay = np.zeros((LH, LW, 4), np.uint8)
        # lantai ruang: panggung orbit modern (default studio) atau grid halus
        tm_cur = self._tema_aktif(st["li"])
        if tm_cur == "grid": self._grid(lay, VP, st)
        elif tm_cur in ("studio", "orbit", "siang", "alam", "bengkel", "kota", "teknologi", "sungai"): self._panggung_orbit(lay, VP, st, tema=tm_cur)
        # Bayangan proyeksi siluet objek asli di ATAS permukaan meja/tanah (searah cahaya kanan-atas-depan: L = (0.55, 1.0, 0.42))
        # TIDAK ada bayangan sama sekali di atas sungai/laut terbuka, ruang teknologi, atau saat objek terbang tinggi!
        floor_names = {"alas_meja", "mat_kerja", "tanah_rata", "landing_pad", "ring_pad", "h_pad_l", "h_pad_r", "h_pad_c"}
        floor_ids = {self.v.bagian[n].id for n in floor_names if n in self.v.bagian}
        shadow_pts = []
        y_utama = None
        for idx_p, (nm, P_obj) in enumerate(zip(self._drawn_names, pusat)):
            if nm in floor_names:
                continue
            shadow_pts.append(P_obj)
        if pusat:
            Pa = np.concatenate(pusat); lo, hi = Pa.min(0), Pa.max(0)
            self._pusat_obj = (lo + hi) / 2; self._ukuran_obj = float(np.linalg.norm(hi - lo))
            for cand in ("drone", "badan", "modul"):
                if cand in self.v.bagian:
                    ov_p = st.get("ctx").over.get(cand, {}).get("pos") if st.get("ctx") is not None else None
                    bp = ov_p if ov_p is not None else self.v.bagian[cand].pos0
                    y_utama = float(bp[1])
                    break
            if y_utama is None:
                y_utama = float(lo[1])
        shadow_mask = None
        shadow_alpha = 0.0
        if shadow_pts and tm_cur not in ("sungai", "teknologi") and y_utama < 1.15:
            Ps = np.concatenate(shadow_pts)
            s_lo, s_hi = Ps.min(0), Ps.max(0)
            fy = 0.045 if any(n in self._drawn_names for n in ("mat_kerja", "tanah_rata", "landing_pad")) else 0.004
            scx, scy, scz = (s_lo + s_hi) / 2.0
            dy_c = max(0.0, float(scy) - fy)
            # Bayangan tunggal halus, utuh & cepat dirender (tidak putus-putus)
            sx = float(scx) - dy_c * 0.36
            sz = float(scz) - dy_c * 0.28
            k_h = max(0.0, min(1.0, (y_utama - 0.68) / 0.47))
            # Semakin dekat lantai: lebih tajam (blur kecil), rapat & pekat; semakin tinggi: makin kabur, lebar & pudar!
            srx = max(0.42, float(s_hi[0] - s_lo[0]) * (0.44 + 0.14 * k_h))
            srz = max(0.42, float(s_hi[2] - s_lo[2]) * (0.44 + 0.14 * k_h))
            th = np.linspace(0, 2 * np.pi, 40)
            ring = np.c_[sx + srx * np.cos(th), np.full(40, fy), sz + srz * np.sin(th)]
            sp, _, ok = self.proyeksi(VP, ring)
            if ok.all():
                m = np.zeros((LH, LW), np.uint8)
                cv2.fillPoly(m, [sp.astype(np.int32)], 255)
                blur_sig = 4.0 + 14.0 * k_h
                shadow_mask = cv2.GaussianBlur(m, (0, 0), blur_sig).astype(np.float32) / 255.0
                shadow_alpha = 0.52 * (1.0 - k_h)
        obj = ids > 0
        rgbf = rgb.astype(np.float32)
        if shadow_mask is not None and shadow_alpha > 0.01:
            is_floor = np.isin(ids, list(floor_ids)) if floor_ids else np.zeros_like(obj)
            # Pada meja/tanah: gelapkan warna permukaan langsung; pada latar kosong: tambah alpha bayangan
            on_fl = is_floor & (shadow_mask > 0.02)
            if on_fl.any():
                k_sh = (shadow_mask[on_fl] * shadow_alpha)[:, None]
                rgbf[on_fl] = rgbf[on_fl] * (1.0 - k_sh) + np.array(DEEP, np.float32) * k_sh
            on_bg = (~obj) & (shadow_mask > 0.02)
            if on_bg.any():
                lay[on_bg, :3] = DEEP
                lay[on_bg, 3] = np.maximum(lay[on_bg, 3], (shadow_mask[on_bg] * shadow_alpha * 255.0).astype(np.uint8))
        # oklusi ambien layar (sela & sudut lebih gelap -> bentuk lebih berisi)
        zf = np.where(obj, zb, 0).astype(np.float32); zb_b = cv2.GaussianBlur(zf, (0, 0), 3 * SC)
        wgt = cv2.GaussianBlur(obj.astype(np.float32), (0, 0), 3 * SC) + 1e-6
        ao = np.clip((zb - zb_b / wgt) * 1.6, 0, 0.45)
        rgbf[obj] *= (1 - 0.6 * ao[obj])[:, None]                           # oklusi ambien halus
        # garis lipatan: normal berubah tajam di dalam satu bagian -> garis tipis gelap senada
        npd = np.pad(nb, ((0, 1), (0, 1), (0, 0)), mode="edge")
        dx = (npd[:-1, 1:] * nb).sum(2); dy = (npd[1:, :-1] * nb).sum(2)
        idr = np.pad(ids, ((0, 1), (0, 1)), mode="edge")
        crease = obj & (((dx < 0.80) & (idr[:-1, 1:] == ids)) | ((dy < 0.80) & (idr[1:, :-1] == ids)))
        rgbf[crease] = rgbf[crease] * 0.38 + np.array(GARIS, np.float32) * 0.35
        rgb = np.clip(rgbf, 0, 255).astype(np.uint8)
        lay[obj, :3] = rgb[obj]; lay[obj, 3] = 255
        # garis tepi: batas objek & batas antar bagian
        idp = np.pad(ids, 1, mode="edge"); e = np.zeros_like(obj)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nb = idp[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            zbp = np.pad(zb, 1, mode="edge")[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            e |= obj & ((nb == 0) | ((nb != ids) & (zbp >= zb)))
        e_core = e
        e_soft = cv2.GaussianBlur(cv2.dilate(e.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), 0.65)
        ea = np.where(e_core, 1.0, np.clip(e_soft * 1.15, 0.0, 1.0))
        em = ea > 0.04
        e = ea > 0.35                                                          # kontur navy ±2 px halus (AA)
        lay[em, :3] = (lay[em, :3].astype(np.float32) * (1 - ea[em, None]) + np.array(GARIS, np.float32) * ea[em, None]).astype(np.uint8)
        lay[em, 3] = np.maximum(lay[em, 3], (ea[em] * 255).astype(np.uint8))
        # air sungguhan: badan bening + garis alir bergerak + tepi terang (lihat _air)
        if an is not None: self._air(lay, an, zb, airp, t)
        # bagian bening (air/kaca): ditumpuk tembus pandang di atas yang ada di belakangnya
        if bn is not None:
            rgb2, ids2, zb2, nb2 = bn; m2 = (ids2 > 0) & (zb2 < zb)
            if m2.any():
                al = np.zeros((LH, LW), np.float32)
                for bid, kb in bening.items(): al[ids2 == bid] = 1 - kb
                al = al[..., None]
                base = lay[:, :, :3].astype(np.float32); hi = rgb2.astype(np.float32) * 1.12 + 40
                mix = base * (1 - al) + hi * al
                lay[m2, :3] = np.clip(mix[m2], 0, 255).astype(np.uint8); lay[m2, 3] = np.maximum(lay[m2, 3], 200)
                ip = np.pad(ids2, 1, mode="edge"); e2 = np.zeros_like(m2)
                for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): e2 |= m2 & (ip[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW] != ids2)
                lay[e2, :3] = (210, 245, 250)
                if hantu:   # garis lipatan bagian x-ray digambar terang (seperti gambar teknik)
                    hm = m2 & np.isin(ids2, list(hantu))
                    npd = np.pad(nb2, ((0, 1), (0, 1), (0, 0)), mode="edge")
                    dx = (npd[:-1, 1:] * nb2).sum(2); dy = (npd[1:, :-1] * nb2).sum(2)
                    cr = hm & ((dx < 0.75) | (dy < 0.75))
                    lay[cr, :3] = (185, 225, 240); lay[hm & e2, :3] = (235, 250, 255)
                ids = np.where(m2 & ~np.isin(ids2, list(hantu)), ids2, ids); zb = np.where(m2 & ~np.isin(ids2, list(hantu)), zb2, zb)
        # sorot emas
        if ids_sorot:
            sm = np.isin(ids, list(ids_sorot)).astype(np.uint8)
            if sm.any():
                dil = cv2.dilate(sm, np.ones((5, 5), np.uint8)); ring_ = (dil > 0) & ~(sm > 0)
                ring_ |= (sm > 0) & e
                lay[ring_] = (*EMAS, 255)
                self._glow_sorot = ring_
        # efek
        fx = np.zeros((LH, LW, 4), np.uint8)
        for ef in st["ctx"].efek: self._efek(fx, ef, VP, zb_padat if hantu else zb, st)
        if st["L"].selamat and not st["kepala"] and self.v.konfeti: self._konfeti(fx, st["tl"], VP, st)
        fa = fx[:, :, 3:4].astype(np.float32) / 255
        if fa.any() and not getattr(v, "tanpa_caption", False):
            fa = fa * RAMP_CAP                                            # efek redup di area caption (tetap terbaca)
        if fa.any():
            lay[:, :, :3] = (lay[:, :, :3] * (1 - fa) + fx[:, :, :3] * fa).astype(np.uint8)
            lay[:, :, 3] = np.maximum(lay[:, :, 3], fx[:, :, 3])
        # tumpuk ke latar malam dengan parallax 2D multi-lapis mengikuti gerak kamera
        yaw, pitch, tgx, tgy, tgz = getattr(self, "_cam_pose", (0.0, 0.0, 0.0, 0.0, 0.0))
        px = -yaw * 0.65 - (tgx + tgz) * 14.0
        py = pitch * 0.45 + tgy * 10.0
        M_bg = np.float32([[1, 0, px * 0.25], [0, 1, py * 0.25]])
        tm_cur = self._tema_aktif(st["li"])
        tm_prev = self._tema_aktif(st["li"] - 1) if st["li"] > 0 else tm_cur
        bg = self._render_bg_tema(tm_cur, M_bg, t, px, py, st)
        if tm_prev != tm_cur and st["tl"] < 0.75:
            k_fade = ease(clamp01(st["tl"] / 0.75))
            bg_p = self._render_bg_tema(tm_prev, M_bg, t, px, py, None)
            bg = cv2.addWeighted(bg_p, 1.0 - k_fade, bg, k_fade, 0)
        a = lay[:, :, 3:4].astype(np.float32) / 255
        img = (bg.astype(np.float32) * (1 - a) + lay[:, :, :3].astype(np.float32) * a)
        # glow (efek cahaya fyp4): efek & sorot berpendar, dihitung di 1/4 ukuran
        gl = np.zeros((LH, LW, 3), np.float32)
        if fa.any(): gl += fx[:, :, :3].astype(np.float32) * fa
        rs = getattr(self, "_glow_sorot", None)
        if rs is not None: gl[rs] += np.array(EMAS, np.float32)
        self._glow_sorot = None
        if gl.any():
            sm_ = cv2.resize(gl, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            sm_ = cv2.GaussianBlur(sm_, (0, 0), 3.5)
            img += cv2.resize(sm_, (W, H), interpolation=cv2.INTER_LINEAR) * 0.65
        img = np.clip(img, 0, 255).astype(np.uint8)
        im = Image.fromarray(img); d = ImageDraw.Draw(im)
        # label
        for nama, val in st["labels"].items():
            if nama not in v.bagian or nama not in memo: continue
            teks, bar, off = (val, EMAS, (0, 0, 0)) if isinstance(val, str) else (tuple(val) + ((0, 0, 0),))[:3]
            M = memo[nama]; anc = M[:3, 3] + np.array(off)
            sp, _, ok = self.proyeksi(VP, anc)
            if ok[0]: self._label(im, sp[0], teks, bar, t - st["label_mulai"].get(nama, t - st["tl"]))
        if not getattr(v, "tanpa_caption", False): self._caption(im, st, t)
        out = np.asarray(im)
        out = cv2.subtract(cv2.add(out, self.grain[0]), self.grain[1])          # grain kertas halus
        return cv2.multiply(out, self.vig, scale=1 / 255)                      # vignette ringan

    # ---------- shader air
    def _air(self, lay, an, zb, airp, t):
        """Air bergaya pixel-art seperti referensi: tubuh biru bening (tengah lebih tembus, tepi lebih terang),
        garis-garis kilau putih dan garis gelap tipis yang mengalir searah arus, tepi putih, kilat acak."""
        rgb_a, ids_a, zb_a, nb_a = an
        m = (ids_a > 0) & (zb_a < zb + 1e-4)
        if not m.any(): return
        U = rgb_a[:, :, 0].astype(np.float32) / 255; V = rgb_a[:, :, 1].astype(np.float32) / 255
        F = rgb_a[:, :, 2].astype(np.float32) / 255                     # 1 = menghadap kamera, 0 = tepi
        rim = (1 - F) ** 1.6
        deep = np.array([46, 138, 182], np.float32); mid = np.array([96, 196, 226], np.float32)
        lite = np.array([175, 236, 250], np.float32); white = np.array([236, 252, 255], np.float32)
        out = lay[:, :, :3].astype(np.float32)
        col = np.zeros((LH, LW, 3), np.float32); al = np.zeros((LH, LW), np.float32)
        dith = BAYER_L
        for bid, prm in airp.items():
            mm = m & (ids_a == bid)
            if not mm.any(): continue
            jenis = prm.get("jenis", "alir"); laju = prm.get("laju", 1.5); pekat = prm.get("pekat", 0.6)
            u, vv, rm = U[mm], V[mm], rim[mm]; dd = dith[mm]
            if jenis == "kolam":      # riak melingkar menjauh dari tengah
                ph = (u * 3 - t * laju * 0.5) % 1.0
                base = deep + (mid - deep) * np.clip(u[:, None] * 0.9, 0, 1)
                c = base.copy(); a = np.full(len(u), 0.55 + 0.25 * pekat)
                ring = np.abs(ph - 0.5) < 0.07; c[ring] = lite; a[ring] = 0.9
                ring2 = np.abs(ph - 0.5) < 0.025; c[ring2] = white
                edge = u > 0.92; c[edge] = lite; a[edge] = 0.95
            else:
                # garis memanjang searah arus yang meliuk + potongan kilau yang bergerak mengikuti arus
                tw = 2 * np.pi
                wob1 = 0.06 * np.sin(tw * (2 * u) - t * laju * 5) + 0.04 * np.sin(tw * (3 * u) + vv * 7)
                Lg = (vv * 6 + wob1) % 1.0
                Lg2 = (vv * 9 - wob1 * 1.5 + 0.3) % 1.0
                D1 = (u - t * laju) % 1.0; D2 = (2 * u - t * laju * 1.3 + 0.37) % 1.0; D3 = (3 * u - t * laju * 1.7 + 0.5 * vv) % 1.0
                base = mid + (deep - mid) * (1 - rm[:, None]) * 0.9
                base = base + (lite - base) * (rm[:, None] ** 1.3) * 0.9
                c = base.copy(); a = 0.55 + 0.35 * pekat + 0.25 * rm
                if jenis == "radial":
                    Lg = (vv * 10 + u * 1.5) % 1.0; D1 = (u * 2 - t * laju) % 1.0
                dark = (np.abs(Lg - 0.5) < 0.035) | ((np.abs(Lg2 - 0.5) < 0.025) & (D2 < 0.6))
                streak = ((Lg < 0.09) & (D1 < 0.55)) | ((Lg2 < 0.06) & (D2 < 0.35))
                hl = (D3 < 0.06) & (((vv * 7) % 1.0) < 0.45) & (dd < 0.75)
                c[dark] = deep * 0.72; a[dark] = 0.95
                c[streak] = lite; a[streak] = 0.95
                c[hl] = white; a[hl] = 1.0
                edge = rm > 0.62; c[edge] = c[edge] * 0.4 + lite * 0.6; a[edge] = np.maximum(a[edge], 0.9)
            col[mm] = c; al[mm] = np.clip(a, 0, 1)
        # kilat kecil acak berkedip
        rng = np.random.default_rng(int(t * 12))
        spark = m & (rng.random((LH, LW)) < 0.0015); col[spark] = white; al[spark] = 1.0
        # dither alfa agar tetap gaya pixel
        aq = np.where(al + (dith - 0.5) * 0.25 > 0.5, np.maximum(al, 0.55), al * 0.7)
        out[m] = out[m] * (1 - aq[m, None]) + col[m] * aq[m, None]
        lay[m, :3] = np.clip(out[m], 0, 255).astype(np.uint8); lay[m, 3] = np.maximum(lay[m, 3], (aq[m] * 255).astype(np.uint8))
        # garis tepi siluet air: terang di dalam, gelap tipis di luar
        ip = np.pad(ids_a * m, 1, mode="constant"); e = np.zeros_like(m); o = np.zeros_like(m)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nbr = ip[1 + dy:1 + dy + LH, 1 + dx:1 + dx + LW]
            e |= m & (nbr == 0); o |= (~m) & (nbr > 0)
        lay[e, :3] = (215, 247, 255)
        o &= lay[:, :, 3] > 0
        lay[o, :3] = (lay[o, :3].astype(np.float32) * 0.55 + np.array([20, 60, 90]) * 0.45).astype(np.uint8)

    # ---------- efek gambar
    def _panggung_orbit(self, lay, VP, st, tema=None):
        """Panggung 3D luas & membumi: cincin konsentris lebar + garis radial tipis sesuai tema."""
        pal_tema = {
            "alam": (152, 214, 168),
            "bengkel": (214, 178, 126),
            "kota": (146, 172, 224),
            "teknologi": (98, 212, 228),
            "sungai": (236, 198, 138),
            "siang": (220, 238, 255),
        }
        col = EMAS if st["L"].lantai_emas else pal_tema.get(tema or self.v.tema, (105, 138, 195))
        tm_eff = tema or self.v.tema
        # Di atas sungai/laut terbuka, jangan gambar cincin lantai agar terasa terbang bebas di langit!
        if tm_eff == "sungai":
            return
        # Cincin konsentris lebar (r sampai 9.5 agar ruang terasa luas)
        for r, al_base, lw in ((1.6, 0.30, 2), (3.0, 0.22, 2), (4.8, 0.16, 2), (7.0, 0.11, 1), (9.5, 0.07, 1)):
            pts = np.array([[r * math.cos(a), 0.0, r * math.sin(a)] for a in np.linspace(0, 2 * np.pi, 73)])
            sp, _, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if not (ok[k] and ok[k + 1]): continue
                p0 = tuple(sp[k].astype(int)); p1 = tuple(sp[k + 1].astype(int))
                cv2.line(lay, p0, p1, (*col, int(255 * al_base)), lw, cv2.LINE_AA)
        # 8 garis radial tipis memanjang agar perspektif ruang luas terbaca jelas
        for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
            pts = np.array([[r * math.cos(a), 0.0, r * math.sin(a)] for r in np.linspace(1.6, 9.5, 16)])
            sp, _, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if not (ok[k] and ok[k + 1]): continue
                al = 0.11 * (1.0 - k / len(pts))
                cv2.line(lay, tuple(sp[k].astype(int)), tuple(sp[k + 1].astype(int)), (*col, int(255 * al)), 1, cv2.LINE_AA)

    def _grid(self, lay, VP, st):
        col = EMAS if st["L"].lantai_emas else (90, 120, 170)
        R = 10
        for i in range(-R, R + 1):
            for a, b in (((i, 0, -R), (i, 0, R)), ((-R, 0, i), (R, 0, i))):
                pts = np.array([lerp(a, b, s) for s in np.linspace(0, 1, 24)])
                sp, w, ok = self.proyeksi(VP, pts)
                for k in range(len(pts) - 1):
                    if not (ok[k] and ok[k + 1]): continue
                    dist = np.linalg.norm(pts[k][[0, 2]]); al = max(0, 1 - dist / R) * (0.85 if st["L"].lantai_emas else 0.55)
                    if al <= 0.02: continue
                    p0 = tuple(sp[k].astype(int)); p1 = tuple(sp[k + 1].astype(int))
                    cv2.line(lay, p0, p1, (*col, int(255 * al)), 2, cv2.LINE_AA)

    def _efek(self, lay, ef, VP, zb, st):
        kind = ef[0]
        if kind == "semprot":
            _, asal, arah, warna, n, laju, sebar, umur, uk, grav, seed = ef
            col = PAL.get(warna, warna) if isinstance(warna, str) else warna
            T = st["tl"]; rng = np.random.default_rng(seed); dirs = rng.normal(size=(n, 3)) * sebar + np.array(arah)
            sp_ = rng.uniform(0.6, 1.2, n); ph = rng.uniform(0, umur, n); pts = []; age_ = []
            for i in range(n):
                age = (T + ph[i]) % umur
                if T + ph[i] < umur and T < ph[i] * 0: continue
                p = np.array(asal) + dirs[i] * laju * sp_[i] * age + np.array([0, 0.5 * grav * age * age, 0])
                pts.append(p); age_.append(age / umur)
            if not pts: return
            sp, w, ok = self.proyeksi(VP, np.array(pts))
            for i, (x, y) in enumerate(sp):
                if not ok[i]: continue
                xi, yi = int(x), int(y)
                if not (0 <= xi < LW and 0 <= yi < LH): continue
                if zb[yi, xi] < w[i] - 0.05: continue
                s = max(1.2, uk * SC * 0.42 * (1.2 - 0.5 * age_[i]))
                vr = 0.75 + 0.5 * ((i * 37) % 11) / 10          # variasi terang tiap titik
                c = tuple(min(255, int((cc * (1 - 0.25 * age_[i]) + 255 * 0.25 * (1 - age_[i])) * vr)) for cc in col)
                cv2.circle(lay, (int(x * 4), int(y * 4)), int(s * 4), (*c, 255), -1, cv2.LINE_AA, 2)
        elif kind == "angin":
            _, asal, arah, n, laju, sebar, umur, pj, warna, seed = ef
            rng = np.random.default_rng(seed); dirs = np.array(arah, float) + rng.normal(size=(n, 3)) * sebar
            dirs /= np.linalg.norm(dirs, axis=1, keepdims=True) + 1e-9; ph = rng.uniform(0, umur, n); off = rng.normal(size=(n, 3)) * 0.05
            T = st["T"]; p0 = []; p1 = []
            for i in range(n):
                age = (T + ph[i]) % umur; d_ = laju * age
                p0.append(np.array(asal) + off[i] + dirs[i] * d_); p1.append(np.array(asal) + off[i] + dirs[i] * max(0, d_ - pj))
            s0, w0, o0 = self.proyeksi(VP, np.array(p0)); s1, _, o1 = self.proyeksi(VP, np.array(p1))
            for i in range(n):
                if not (o0[i] and o1[i]): continue
                cv2.line(lay, tuple((s1[i] * 4).astype(int)), tuple((s0[i] * 4).astype(int)), (*warna, 255), 2, cv2.LINE_AA, 2)
        elif kind == "alir":
            _, jalur, warna, n, laju, uk, seed = ef
            col = PAL.get(warna, warna) if isinstance(warna, str) else warna
            seg = np.linalg.norm(np.diff(jalur, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]; Ltot = cum[-1]
            rng = np.random.default_rng(seed); ph = rng.uniform(0, 1, n); jit = rng.normal(size=(n, 3)) * 0.035
            u = (ph + st["T"] * laju / max(Ltot, 1e-6)) % 1.0
            d = u * Ltot; idx = np.clip(np.searchsorted(cum, d) - 1, 0, len(seg) - 1)
            f = ((d - cum[idx]) / np.maximum(seg[idx], 1e-9))[:, None]
            pts = jalur[idx] + (jalur[idx + 1] - jalur[idx]) * f + jit
            sp, w, ok = self.proyeksi(VP, pts)
            for i, (x, y) in enumerate(sp):
                xi, yi = int(x), int(y)
                if not ok[i] or not (0 <= xi < LW and 0 <= yi < LH) or zb[yi, xi] < w[i] - 0.05: continue
                c2 = tuple(min(255, int(cc + 60 * (i % 3 == 0))) for cc in col)
                cv2.circle(lay, (int(x * 4), int(y * 4)), int(uk * SC * 0.38 * 4), (*c2, 255), -1, cv2.LINE_AA, 2)
        elif kind == "busur":
            _, pusat, r, sumbu, a0, a1, warna, putus, tebal, putar = ef
            ax = np.array(sumbu, float); ax /= np.linalg.norm(ax)
            u = np.cross(ax, [0, 0, 1] if abs(ax[2]) < 0.9 else [1, 0, 0]); u /= np.linalg.norm(u); wv = np.cross(ax, u)
            ang = np.radians(np.linspace(a0, a1, 96) + putar)
            pts = np.array(pusat) + r * (np.cos(ang)[:, None] * u + np.sin(ang)[:, None] * wv)
            sp, w, ok = self.proyeksi(VP, pts)
            for k in range(len(pts) - 1):
                if putus and (k // 4) % 2: continue
                if not (ok[k] and ok[k + 1]): continue
                x, y = int(sp[k][0]), int(sp[k][1])
                if 0 <= x < LW and 0 <= y < LH and zb[y, x] < w[k] - 0.05: continue
                cv2.line(lay, tuple((sp[k] * 4).astype(int)), tuple((sp[k + 1] * 4).astype(int)), (*warna, 255), max(2, int(tebal * 1.5)), cv2.LINE_AA, 2)
        elif kind == "kilau":
            _, pos, uk, fase = ef
            sp, w, ok = self.proyeksi(VP, pos)
            if not ok[0]: return
            k = 0.55 + 0.45 * math.sin(st["tl"] * 5 + fase); s = max(3.0, uk * SC * 1.6 * k); x, y = sp[0]
            pts = []
            for j in range(8):                                   # bintang kilau 4 sudut (star_glare fyp4)
                ang = j * math.pi / 4 + st["tl"] * 0.8; rr = s if j % 2 == 0 else s * 0.22
                pts.append((int((x + rr * math.cos(ang)) * 4), int((y + rr * math.sin(ang)) * 4)))
            cv2.fillPoly(lay, [np.array(pts, np.int32)], (255, 246, 220, 255), cv2.LINE_AA, 2)
            cv2.circle(lay, (int(x * 4), int(y * 4)), int(s * 0.18 * 4), (255, 255, 245, 255), -1, cv2.LINE_AA, 2)
        elif kind == "garis":
            _, p0, p1, warna, tebal = ef
            sp, _, ok = self.proyeksi(VP, np.array([p0, p1]))
            if ok.all(): cv2.line(lay, tuple((sp[0] * 4).astype(int)), tuple((sp[1] * 4).astype(int)), (*warna, 255), max(2, int(tebal * SC)), cv2.LINE_AA, 2)
        elif kind == "panas":
            _, pos, n, lebar = ef
            sp, _, ok = self.proyeksi(VP, pos)
            if not ok[0]: return
            x0, y0 = sp[0]
            for i in range(n):
                xs = x0 + (i - (n - 1) / 2) * 12 * SC; pts = []
                for k in range(14):
                    yy = y0 - k * 2.2 * SC; xx = xs + 3 * SC * math.sin(k * 0.8 + st["tl"] * 8 + i)
                    pts.append((int(xx * 4), int(yy * 4)))
                cv2.polylines(lay, [np.array(pts)], False, (*RED, 255), 4, cv2.LINE_AA, 2)

    def _konfeti(self, lay, tl, VP, st):
        rng = np.random.default_rng(7); n = 70
        cols = [(242, 177, 52), (60, 125, 217), (224, 54, 93), (255, 255, 255), (127, 182, 255)]
        for i in range(n):
            x0 = rng.uniform(0, LW); v_ = rng.uniform(40, 90); ph = rng.uniform(0, 1.2); s = int(rng.integers(2, 6))
            age = tl - ph
            if age < 0: continue
            y = -10 + v_ * age; x = x0 + 8 * math.sin(age * 3 + i)
            if y > LH: continue
            c = cols[i % len(cols)]; cv2.rectangle(lay, (int(x), int(y)), (int(x) + s, int(y) + s), (*c, 255), -1)
        # dua busur emas berputar mengelilingi objek
        tg = getattr(self, "_pusat_obj", np.array([0, 0.6, 0.0])); R = max(1.0, getattr(self, "_ukuran_obj", 3.0) * 0.55)
        for r, sp_ in ((R, 40), (R * 1.2, -30)):
            self._efek(lay, ("busur", tuple(tg), r, (0, 1, 0), 0, 300, EMAS, True, 2, tl * sp_), VP,
                       np.full((LH, LW), 1e9, np.float32), st)

    # ---------- label chip gaya fyp4 (pil krem, teks navy Poppins, titik kuning/merah, garis siku krem)
    def _chip_sprite(self, teks, bar):
        key = (teks, tuple(bar))
        if key in self._chip: return self._chip[key]
        S = 3; f = _font("Poppins-Bold.ttf", 22 * S)
        tw = f.getlength(teks); bw, bh = int(tw + 50 * S), 40 * S
        sp = Image.new("RGBA", (bw + 8 * S, bh + 10 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(sp)
        d.rounded_rectangle([3 * S, 6 * S, bw + 3 * S, bh + 6 * S], radius=14 * S, fill=(0, 0, 0, 90))           # bayangan
        sp = sp.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(3 * S)); d = ImageDraw.Draw(sp)
        d.rounded_rectangle([0, 0, bw, bh], radius=14 * S, fill=(*CREAM, 255), outline=(*DEEP, 255), width=2 * S)
        col = RED if tuple(bar)[:3] != tuple(EMAS) and tuple(bar)[0] > 150 and tuple(bar)[1] < 120 else (tuple(bar) if tuple(bar) != tuple(EMAS) else YEL)
        d.ellipse([12 * S, bh / 2 - 7 * S, 26 * S, bh / 2 + 7 * S], fill=(*col, 255), outline=(*DEEP, 255), width=2 * S)
        d.text((34 * S, bh / 2), teks, font=f, fill=(*NAVY_BTN, 255), anchor="lm")
        out = sp.resize((sp.size[0] // S, sp.size[1] // S), Image.LANCZOS)
        self._chip[key] = (out, bw // S, bh // S); return self._chip[key]

    def _label(self, im, anc, teks, bar, tl):
        q = clamp01((tl - 0.06) / 0.22)
        if q <= 0: return
        sp, bw, bh = self._chip_sprite(teks, bar)
        ax, ay = float(anc[0]), float(anc[1])
        kiri = ax > W * 0.5
        tx = ax - 150 - bw if kiri else ax + 150
        tx = min(max(tx, 30), W - 30 - bw); ty = max(LABEL_Y[0], min(LABEL_Y[1], ay - 90))
        ex = tx + bw if tx + bw < ax else tx; ey = ty + bh / 2
        L1 = abs(ax - ex); L2 = abs(ay - ey); tot = (L1 + L2) * ease_out(q)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        mx = ex + (ax - ex) * min(1, tot / max(1, L1))
        d.line([(ex, ey), (mx, ey)], fill=(*CREAM, 235), width=3)
        if tot > L1:
            my = ey + (ay - ey) * min(1, (tot - L1) / max(1, L2)); d.line([(ax, ey), (ax, my)], fill=(*CREAM, 235), width=3)
        if q >= 0.95: d.ellipse([ax - 7, ay - 7, ax + 7, ay + 7], fill=(*MINT, 255), outline=(*DEEP, 255), width=3)
        k = 0.6 + 0.4 * ease_back(clamp01(tl / 0.30), 2.2)           # pop ease-out-back
        s2 = sp.resize((max(1, int(sp.size[0] * k)), max(1, int(sp.size[1] * k))), Image.BILINEAR)
        lay.alpha_composite(s2, (int(tx + bw / 2 - s2.size[0] / 2 + 3 * k), int(ty + bh / 2 - s2.size[1] / 2 + 3 * k)))
        g = clamp01((tl - 0.15) / 0.7)                                # glare sweep sekali
        if 0 < g < 1:
            gx = tx - 40 + (bw + 80) * g; gl = Image.new("L", im.size, 0)
            ImageDraw.Draw(gl).polygon([(gx, ty), (gx + 26, ty), (gx + 10, ty + bh), (gx - 16, ty + bh)], fill=110)
            m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([tx, ty, tx + bw, ty + bh], radius=14, fill=255)
            from PIL import ImageChops
            gl = ImageChops.multiply(gl, m); wl = Image.new("RGBA", im.size, (255, 255, 255, 0)); wl.putalpha(gl); lay.alpha_composite(wl)
        im.paste(lay, (0, 0), lay)

    # ---------- caption fyp4: kiri-atas, Poppins Bold, satu kata kunci kotak kuning, diketik
    def _tata_caption(self, L):
        if getattr(L, "_tata", None): return L._tata
        polos, ks, ke = teks_kunci(" ".join(L.frasa_asli))
        for size, maks in ((46, 3), (42, 3), (40, 4), (36, 4)):
            f = _font("Poppins-Bold.ttf", size); lines = bungkus(polos, f, 624)
            if len(lines) <= maks: break
        L._tata = (polos, ks, ke, f, lines); return L._tata

    def _caption(self, im, st, t):
        v = self.v
        if st["kepala"] or st["ekor"] or getattr(st["L"], "outro", False): return
        L = st["L"]; li = st["li"]
        if not L.frasa: return
        polos, ks, ke, f, lines = self._tata_caption(L)
        fs = [m for m, l, _ in v.frasa if l == li]
        fi = st["fi"]
        # jumlah huruf tampil: frasa sebelumnya penuh, frasa sekarang diketik
        pj = [len(teks_kunci(x)[0]) for x in L.frasa_asli]
        selesai = sum(pj[:fi]) + fi                       # + spasi antarfrasa
        cps = v.cps_frasa(li, fi)
        n = int(selesai + min(pj[fi], (t - fs[fi]) * cps + 1))
        if v.t_outro is not None and t > v.t_outro: return
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        pitch = line_pitch(f); y = CAP_Y; idx = 0
        # bayangan lembut di belakang teks agar terbaca di atas objek
        for ln in lines:
            m_ = max(0, min(len(ln), n - idx))
            a_, b_ = ks - idx, ke - idx
            if a_ >= len(ln) or b_ <= 0: a_, b_ = -1, -1
            else: a_, b_ = max(0, a_), min(len(ln), b_)
            draw_highlight_line(lay, CAP_X, y, ln, a_, b_, f, n=m_)
            idx += len(ln) + 1; y += pitch
        sh = lay.getchannel("A").filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(6))
        shl = Image.new("RGBA", im.size, (*DEEP, 0)); shl.putalpha(sh.point(lambda q_: int(q_ * 0.55)))
        im.paste(shl, (0, 0), shl); im.paste(lay, (0, 0), lay)

    # ---------- bintang latar (gerak idle + parallax 2D multi-kedalaman)
    def _gambar_cahaya_parallax(self, bg, t, px=0.0, py=0.0):
        """Sinar diagonal halus (pudar ke bawah) + orb bokeh multi-kedalaman mengikuti gerak kamera."""
        cfg = self._cahaya_px
        col_ray = cfg["ray_col"]
        col_orb = cfg["orb_col"]
        ov = np.zeros_like(bg)
        # Berkas sinar cahaya miring yang lebar, lembut & pudar halus ke bawah
        for (x0, w_ray, tilt, depth, ph, alpha) in cfg["rays"]:
            cx = (x0 + px * depth + math.sin(t * 0.22 + ph) * 26) % (W + 380) - 190
            dx_bot = int(tilt)
            pts = np.array([
                [cx - w_ray // 2, -20],
                [cx + w_ray // 2, -20],
                [cx + w_ray // 2 + dx_bot, H + 20],
                [cx - w_ray // 2 + dx_bot, H + 20],
            ], np.int32)
            c = tuple(int(cc * alpha) for cc in col_ray)
            cv2.fillPoly(ov, [pts], c, cv2.LINE_AA)
        # Orb bokeh lembut multi-lapis parallax
        for (x, y, rad, depth, ph, sp, al) in cfg["orbs"]:
            ox = int((x + px * depth + math.sin(t * sp + ph) * 18) % (W + 120) - 60)
            oy = int((y + py * depth * 0.55 + math.cos(t * sp * 0.8 + ph) * 14) % (H + 100) - 50)
            c = tuple(int(cc * al) for cc in col_orb)
            cv2.circle(ov, (ox, oy), int(rad), c, -1, cv2.LINE_AA)
        # Blur lembut di 1/4 resolusi + gradasi pudar dari atas ke bawah
        sm = cv2.resize(ov, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), 9.5)
        glow = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
        fade_y = np.clip(1.0 - (np.arange(H, dtype=np.float32) / H) * 0.78, 0.15, 1.0)[:, None, None]
        bg[:] = np.clip(bg.astype(np.float32) + glow * fade_y * cfg["gain"], 0, 255).astype(np.uint8)

    def _gambar_bintang(self, bg, t, px=0.0, py=0.0):
        for (x, y, r, ph, sp, depth) in self.bintang:
            bx = (x + px * depth) % W
            by = (y + py * depth * 0.7) % (H * 0.78)
            k = 0.45 + 0.55 * math.sin(2 * math.pi * sp * t + ph) ** 2      # < 3 Hz, bukan strobo
            c = tuple(int(cc * k + 40 * (1 - k)) for cc in (247, 236, 210))
            cv2.circle(bg, (int(bx * 4), int(by * 4)), int(r * 4), c, -1, cv2.LINE_AA, 2)

    def _gambar_awan(self, bg, t, px=0.0, py=0.0):
        """Awan siang multi-lapis dengan parallax 2D dan gerak hanyut halus (tanpa kedip)."""
        for (x, y, sk, drift, depth, lobes) in self.awan:
            cx = (x + drift * t + px * depth) % (W + 240) - 120
            cy = y + py * depth * 0.45
            for (dx, dy, rx, ry) in lobes:
                ox, oy = int(cx + dx * sk), int(cy + dy * sk)
                arx, ary = max(4, int(rx * sk)), max(3, int(ry * sk))
                cv2.ellipse(bg, (ox, oy + max(2, int(4 * sk))), (arx, ary), 0, 0, 360, (214, 229, 246), -1, cv2.LINE_AA)
            for (dx, dy, rx, ry) in lobes:
                ox, oy = int(cx + dx * sk), int(cy + dy * sk)
                arx, ary = max(4, int(rx * sk)), max(3, int(ry * sk))
                cv2.ellipse(bg, (ox, oy), (arx, ary), 0, 0, 360, (248, 251, 255), -1, cv2.LINE_AA)

    def _render_bg_tema(self, tema, M_bg, t, px, py, st=None):
        tc = self._ambil_tema(tema)
        bg = cv2.warpAffine(tc["bg"], M_bg, (W, H), borderMode=cv2.BORDER_REFLECT)
        self._gambar_latar_interaktif(bg, t, px, py, st, tema=tema, prop=tc["prop"], cahaya=tc["cahaya"])
        return bg

    def _gambar_latar_interaktif(self, bg, t, px=0.0, py=0.0, st=None, tema=None, prop=None, cahaya=None):
        """Latar interaktif sesuai tema objek + reaksi halus terhadap tahap cerita (tanpa kedip)."""
        tema = tema or self.v.tema
        prop_lama = self._prop_latar
        cahaya_lama = self._cahaya_px
        if prop is not None: self._prop_latar = prop
        if cahaya is not None: self._cahaya_px = cahaya
        if tema == "siang":
            self._gambar_awan(bg, t, px, py)
        elif tema == "alam":
            self._gambar_awan(bg, t, px, py)
            # bukit hijau berlapis parallax
            for amp, ybase, col, depth, freq in (
                (26, H * 0.72, (74, 118, 92), 0.35, 0.008),
                (34, H * 0.80, (52, 92, 70), 0.60, 0.011),
                (22, H * 0.88, (36, 68, 52), 0.90, 0.014),
            ):
                xs = np.arange(0, W + 24, 24)
                ys = ybase + amp * np.sin((xs - px * depth) * freq + depth * 2.0)
                pts = np.vstack([np.column_stack([xs, ys]), [[W + 24, H], [0, H]]]).astype(np.int32)
                cv2.fillPoly(bg, [pts], col, cv2.LINE_AA)
            # serbuk/daun hangat melayang + burung jauh
            for (x, y, r, sp, ph, dpt) in self._prop_latar.get("partikel", []):
                bx = (x + px * dpt + math.sin(t * 0.55 + ph) * 20 + t * sp * 0.6) % W
                by = (y + py * dpt * 0.5 - t * sp * 0.35) % (H * 0.82)
                cv2.circle(bg, (int(bx), int(by)), int(r), (255, 244, 196), -1, cv2.LINE_AA)
            for (x, y, sp, ph) in self._prop_latar.get("burung", []):
                bx = (x + t * sp + px * 0.5) % (W + 80) - 40
                by = y + math.sin(t * 1.4 + ph) * 8 + py * 0.3
                fl = math.sin(t * 4.5 + ph) * 4.5
                pts = np.array([[bx - 10, by - fl], [bx, by], [bx + 10, by - fl]], np.int32)
                cv2.polylines(bg, [pts], False, (245, 248, 240), 2, cv2.LINE_AA)
        elif tema == "bengkel":
            self._gambar_bintang(bg, t, px, py)
            # sorot lampu meja kerja lembut
            ov = bg.copy()
            beam_x = int(W * 0.5 + px * 0.25)
            pts = np.array([[beam_x - 140, 0], [beam_x + 140, 0], [beam_x + 300, H], [beam_x - 300, H]], np.int32)
            cv2.fillPoly(ov, [pts], (92, 80, 62), cv2.LINE_AA)
            cv2.addWeighted(ov, 0.22, bg, 0.78, 0, bg)
            # garis blueprint halus + debu melayang
            off_y = int(py * 0.35) % 80
            for gy in range(off_y, H, 80):
                cv2.line(bg, (0, gy), (W, gy), (62, 68, 86), 1, cv2.LINE_AA)
            for (x, y, r, sp, ph, dpt) in self._prop_latar.get("partikel", []):
                bx = (x + px * dpt + math.sin(t * 0.4 + ph) * 14) % W
                by = (y + py * dpt * 0.4 - t * sp * 0.3) % H
                cv2.circle(bg, (int(bx), int(by)), int(r), (235, 212, 162), -1, cv2.LINE_AA)
        elif tema == "kota":
            self._gambar_bintang(bg, t, px, py)
            self._gambar_awan(bg, t, px, py)
            # siluet gedung kota multi-lapis parallax + jendela hangat
            for layer_i, (col, depth, bldgs) in enumerate(self._prop_latar.get("gedung", [])):
                ox = px * depth
                for (bx, bw, bh, wins) in bldgs:
                    x0 = int((bx + ox) % (W + 180) - 90)
                    y0 = int(H - bh + py * depth * 0.3)
                    cv2.rectangle(bg, (x0, y0), (x0 + bw, H), col, -1)
                    if layer_i == 1:
                        for (wx, wy) in wins:
                            cv2.rectangle(bg, (x0 + wx, y0 + wy), (x0 + wx + 6, y0 + wy + 8), (242, 206, 128), -1)
        elif tema == "teknologi":
            self._gambar_bintang(bg, t, px, py)
            # grid halus + cincin radar berdenyut pelan + node telemetri
            cx, cy = int(W * 0.5 + px * 0.3), int(H * 0.54 + py * 0.3)
            for i in range(4):
                rad = int(((t * 36 + i * 95) % 380) + 40)
                fade = max(0.0, 1.0 - rad / 420.0)
                c = (int(42 + 45 * fade), int(128 + 80 * fade), int(152 + 65 * fade))
                cv2.circle(bg, (cx, cy), rad, c, 2, cv2.LINE_AA)
            nodes = []
            for (x, y, sp, ph, dpt) in self._prop_latar.get("node", []):
                bx = int((x + px * dpt + math.sin(t * sp + ph) * 16) % W)
                by = int((y + py * dpt * 0.6 + math.cos(t * sp * 0.8 + ph) * 12) % H)
                nodes.append((bx, by))
                cv2.circle(bg, (bx, by), 3, (118, 224, 232), -1, cv2.LINE_AA)
            for i in range(len(nodes) - 1):
                if abs(nodes[i][0] - nodes[i + 1][0]) < 190 and abs(nodes[i][1] - nodes[i + 1][1]) < 190:
                    cv2.line(bg, nodes[i], nodes[i + 1], (52, 118, 138), 1, cv2.LINE_AA)
        elif tema == "sungai":
            self._gambar_awan(bg, t, px, py)
            # horizon air + riak berkilau pelan + burung jauh
            hy = int(H * 0.68 + py * 0.25)
            cv2.rectangle(bg, (0, hy), (W, H), (36, 74, 108), -1)
            for i in range(12):
                ry = hy + 18 + i * 28
                rw = int(120 + 60 * math.sin(t * 0.9 + i * 0.8))
                rx = int(W * 0.5 + math.sin(t * 0.6 + i * 1.1) * 40 + px * (0.2 + i * 0.05))
                cv2.line(bg, (rx - rw // 2, ry), (rx + rw // 2, ry), (242, 198, 128), 2, cv2.LINE_AA)
            for (x, y, sp, ph) in self._prop_latar.get("burung", []):
                bx = (x + t * sp + px * 0.5) % (W + 80) - 40
                by = y + math.sin(t * 1.3 + ph) * 7 + py * 0.25
                fl = math.sin(t * 4.2 + ph) * 4.0
                pts = np.array([[bx - 10, by - fl], [bx, by], [bx + 10, by - fl]], np.int32)
                cv2.polylines(bg, [pts], False, (255, 240, 212), 2, cv2.LINE_AA)
        else:
            self._gambar_bintang(bg, t, px, py)

        # efek cahaya parallax lembut multi-lapis (sinar diagonal + bokeh mengikuti gerak kamera)
        self._gambar_cahaya_parallax(bg, t, px, py)

        # reaksi halus berdasarkan tahap cerita ("Tapi" -> hangat, "Selamat!" -> pendar emas)
        if st is not None:
            li = st.get("li", 0)
            L = self.v.langkah[li] if li < len(self.v.langkah) else None
            if L is not None:
                txt = " ".join(L.frasa).lower()
                tint = None
                if L.selamat:
                    tint = (np.array([255, 218, 118], np.float32), 0.14)
                elif re.match(r"^(tapi|but|namun|sayangnya)\b", txt):
                    tint = (np.array([196, 86, 58], np.float32), 0.12)
                if tint is not None:
                    col, w = tint
                    fade_in = min(1.0, max(0.0, st.get("tl", 1.0) / 0.8))
                    bg[:] = np.clip(bg.astype(np.float32) * (1 - w * fade_in) + col * (w * fade_in), 0, 255).astype(np.uint8)
        self._prop_latar = prop_lama
        self._cahaya_px = cahaya_lama

CAP_X, CAP_Y = 48, 150               # caption kiri-atas fyp4
LABEL_Y = (430, 940)
RAMP_CAP = np.clip((np.arange(H, dtype=np.float32) - 330) / 160, 0.25, 1.0)[:, None, None]                 # area label chip (di bawah caption, di atas zona UI)

def teks_kunci(s):
    """'kamu sudah membuat *stator*' -> ('kamu sudah membuat stator', ks, ke) — satu kata kunci kuning."""
    m = re.search(r"\*([^*]+)\*", s)
    if not m: return s.replace("*", ""), -1, -1
    polos = s[:m.start()] + m.group(1) + s[m.end():]
    ks = m.start(); ke = ks + len(m.group(1)); return polos.replace("*", ""), ks, ke

def bungkus(teks, f, maxw=624):
    """Bungkus kata ke beberapa baris (indeks huruf tetap: baris dipisah satu spasi)."""
    lines = []; cur = ""
    for w_ in teks.split(" "):
        c_ = (cur + " " + w_) if cur else w_
        if f.getlength(c_) <= maxw or not cur: cur = c_
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def line_pitch(font, extra=10):
    a, d = font.getmetrics(); return a + d + extra

def draw_highlight_line(L, x, y, line, ks, ke, font, color=CREAM, kcol=DEEP, box=YEL, n=None, padx=7, pady=5):
    """Satu baris caption fyp4: kotak kuning menutup sampai bawah ekor huruf (g y p j q)."""
    d = ImageDraw.Draw(L); n = len(line) if n is None else n
    asc, desc = font.getmetrics()
    cap_top = y + font.getbbox("H", anchor="la")[1]
    top, bot = cap_top - pady - 2, y + asc + desc + pady
    if ks >= 0 and n > ks:
        vis = min(ke, n); xa = x + font.getlength(line[:ks]); xb = x + font.getlength(line[:vis])
        d.rounded_rectangle([xa - padx, top, xb + padx, bot], radius=10, fill=(*box, 255))
    for i in range(min(n, len(line))):
        inkey = ks >= 0 and ks <= i < ke
        d.text((x + font.getlength(line[:i]), y), line[i], font=font, fill=(*(kcol if inkey else color), 255), anchor="la")

def buat_awan(n=8, seed=17):
    rng = np.random.default_rng(seed); out = []
    for i in range(n):
        x = rng.uniform(0, W + 180)
        y = rng.uniform(75, H * 0.56)
        sk = rng.uniform(0.75, 1.35)
        drift = rng.uniform(3.5, 9.0)
        depth = 0.25 + 0.60 * ((sk - 0.75) / 0.60)
        lobes = [
            (-26, 5, 24, 15),
            (0, -4, 32, 20),
            (28, 6, 22, 14),
            (10, 10, 28, 13),
        ]
        out.append((x, y, sk, drift, depth, lobes))
    return out

def buat_prop_latar(tema, seed=23):
    rng = np.random.default_rng(seed)
    out = {}
    if tema in ("alam", "bengkel"):
        out["partikel"] = [
            (rng.uniform(0, W), rng.uniform(40, H * 0.82), rng.uniform(1.8, 3.6), rng.uniform(8, 22),
             rng.uniform(0, 6.28), rng.uniform(0.3, 0.9))
            for _ in range(26)
        ]
    if tema in ("alam", "sungai"):
        out["burung"] = [
            (rng.uniform(0, W), rng.uniform(120, H * 0.45), rng.uniform(18, 34), rng.uniform(0, 6.28))
            for _ in range(6)
        ]
    if tema == "kota":
        layers = []
        for depth, col, n_b, hmin, hmax in (
            (0.28, (34, 44, 72), 9, 220, 420),
            (0.55, (22, 30, 52), 8, 170, 360),
        ):
            bldgs = []
            bx = 0
            for _ in range(n_b):
                bw = int(rng.integers(58, 118))
                bh = int(rng.integers(hmin, hmax))
                wins = [(int(wx), int(wy)) for wx in range(10, bw - 12, 16) for wy in range(18, bh - 24, 24)
                        if rng.random() < 0.35]
                bldgs.append((bx, bw, bh, wins))
                bx += bw + int(rng.integers(6, 26))
            layers.append((col, depth, bldgs))
        out["gedung"] = layers
    if tema == "teknologi":
        out["node"] = [
            (rng.uniform(40, W - 40), rng.uniform(80, H - 80), rng.uniform(0.25, 0.55),
             rng.uniform(0, 6.28), rng.uniform(0.3, 0.8))
            for _ in range(18)
        ]
    return out

def buat_cahaya_parallax(tema, seed=31):
    """Parameter berkas sinar & bokeh parallax sesuai tema objek."""
    rng = np.random.default_rng(seed)
    skema = {
        "siang": ((255, 246, 210), (255, 250, 224), 0.65),
        "alam": ((255, 238, 178), (242, 252, 204), 0.68),
        "bengkel": ((255, 208, 138), (255, 222, 160), 0.72),
        "kota": ((214, 174, 255), (255, 214, 152), 0.62),
        "teknologi": ((86, 228, 248), (120, 242, 255), 0.68),
        "sungai": ((255, 210, 132), (255, 232, 176), 0.70),
        "studio": ((142, 186, 255), (210, 228, 255), 0.58),
        "grid": ((128, 178, 245), (190, 220, 255), 0.55),
    }
    ray_col, orb_col, gain = skema.get(tema, skema["studio"])
    rays = [
        (W * 0.20, 150, 220, 0.35, 0.0, 0.24),
        (W * 0.56, 120, 190, 0.55, 2.1, 0.18),
        (W * 0.84, 160, 240, 0.78, 4.2, 0.16),
    ]
    orbs = [
        (rng.uniform(0, W), rng.uniform(60, H * 0.82), rng.uniform(16, 38),
         rng.uniform(0.4, 1.15), rng.uniform(0, 6.28), rng.uniform(0.18, 0.42), rng.uniform(0.18, 0.38))
        for _ in range(9)
    ]
    return {"ray_col": ray_col, "orb_col": orb_col, "gain": gain, "rays": rays, "orbs": orbs}

def buat_bintang(n=85, seed=11):
    rng = np.random.default_rng(seed); out = []
    for _ in range(n):
        x = rng.uniform(10, W - 10); y = rng.uniform(20, H * 0.74)
        r = rng.choice([1.1, 1.5, 2.1, 2.7], p=[0.45, 0.3, 0.17, 0.08])
        depth = 0.25 + 0.75 * (r / 2.7)
        out.append((x, y, r, rng.uniform(0, 6.28), rng.uniform(0.15, 0.6), depth))
    return out

def tekstur_kertas(seed=4):
    rng = np.random.default_rng(seed)
    g = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 5.0
    pos = np.clip(g, 0, 255).astype(np.uint8); neg = np.clip(-g, 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    vig = (np.clip(1 - 0.30 * np.clip(r - 0.55, 0, 1) ** 1.4, 0, 1) * 255).astype(np.uint8)
    return (cv2.merge([pos] * 3), cv2.merge([neg] * 3)), cv2.merge([vig] * 3)

def latar(tema, warna=None):
    """Latar malam navy fyp4 atau tema interaktif sesuai objek cerita."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if tema == "siang":
        top = np.array(hexc(warna or "1F5CA8"), np.float32)
        bot = np.array(hexc("8BC3EE"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 0.92
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.84) / (W * 0.36)) ** 2 + ((yy - H * 0.17) / (H * 0.20)) ** 2))[..., None]
        img = img + (np.array([255, 242, 206], np.float32) - img) * 0.32 * sun
        pg = np.exp(-(((xx - W / 2) / (W * 0.45)) ** 2 + ((yy - H * 0.80) / (H * 0.05)) ** 2))[..., None]
        img = img + (np.array(hexc("CBE4F9"), np.float32) - img) * 0.45 * pg
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "alam":
        top = np.array(hexc(warna or "3A6F8E"), np.float32)
        bot = np.array(hexc("CFE4C8"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 0.9
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.78) / (W * 0.38)) ** 2 + ((yy - H * 0.18) / (H * 0.22)) ** 2))[..., None]
        img = img + (np.array([255, 236, 182], np.float32) - img) * 0.42 * sun
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "bengkel":
        top = np.array(hexc(warna or "262A34"), np.float32)
        mid = np.array(hexc("4A4238"), np.float32)
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2 * 1.25)
        k = np.clip(1 - r / 0.9, 0, 1)[..., None] ** 1.2
        img = top + (mid - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "kota":
        top = np.array(hexc(warna or "192447"), np.float32)
        bot = np.array(hexc("6E5872"), np.float32)
        k = np.clip(yy / H, 0, 1)[..., None] ** 1.1
        img = top + (bot - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "teknologi":
        top = np.array(hexc(warna or "091C2A"), np.float32)
        mid = np.array(hexc("164A5E"), np.float32)
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.54) / H) ** 2 * 1.2)
        k = np.clip(1 - r / 0.85, 0, 1)[..., None] ** 1.35
        img = top + (mid - top) * k
        return np.clip(img, 0, 255).astype(np.uint8)
    if tema == "sungai":
        top = np.array(hexc(warna or "2A4770"), np.float32)
        bot = np.array(hexc("E8A878"), np.float32)
        k = np.clip(yy / (H * 0.7), 0, 1)[..., None] ** 1.05
        img = top + (bot - top) * k
        sun = np.exp(-(((xx - W * 0.5) / (W * 0.34)) ** 2 + ((yy - H * 0.62) / (H * 0.14)) ** 2))[..., None]
        img = img + (np.array([255, 224, 152], np.float32) - img) * 0.50 * sun
        return np.clip(img, 0, 255).astype(np.uint8)
    top = np.array(hexc(warna or "0D1430"), np.float32); mid = np.array(hexc("39446E"), np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.56) / H) ** 2 * 1.3)
    k = np.clip(1 - r / 0.85, 0, 1)[..., None] ** 1.4
    img = top + (mid - top) * k
    # nebula atmosferik lembut agar latar tidak polos
    neb = np.exp(-(((xx - W * 0.72) / (W * 0.45)) ** 2 + ((yy - H * 0.28) / (H * 0.24)) ** 2))[..., None]
    img = img + np.array([26, 44, 92], np.float32) * 0.42 * neb
    # panggung: elips terang samar di bawah benda
    pg = np.exp(-(((xx - W / 2) / (W * 0.45)) ** 2 + ((yy - H * 0.80) / (H * 0.05)) ** 2))[..., None]
    img = img + (np.array(hexc("4A5688"), np.float32) - img) * 0.45 * pg
    return np.clip(img, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- keluaran (desain fyp4)
class Bingkai:
    """Frame waktu FILE: intro thumbnail (0..INTRO) -> isi video -> outro follow di atas frame blur."""
    def __init__(self, vid, kerja=".", buat_thumb=True):
        import gaya_fyp4 as G
        self.G = G; self.v = vid; self.r = Perender(vid)
        self.off = G.INTRO if vid.intro else 0.0
        self.total = self.off + vid.total
        from outro_wandrone import OutroWanDrone
        self.outro = OutroWanDrone(vid.profil, W=W, H=H) if (vid.outro and vid.t_outro is not None) else None
        self.intro = None
        if vid.intro:
            png = os.path.join(kerja, "thumbnail.png"); meta = os.path.join(kerja, "thumb_meta.json")
            judul = vid.judul_thumb or f"Rakit *{vid.judul.upper()}*|dari nol!"
            li = next((i for i, L in enumerate(vid.langkah) if L.selamat), len(vid.langkah) - 1)
            t_s = vid.l_mulai[li] + 0.9
            vid.tanpa_caption = True; fr = self.r.frame(t_s); vid.tanpa_caption = False
            chip = vid.chip_thumb or (f"Cara kerja {vid.judul}", "simpel!")
            stp = vid.stempel_thumb or ("", "")
            if buat_thumb or not os.path.exists(png): G.buat_thumbnail(fr, judul, png, meta, chip[0], chip[1], stp[0], stp[1], tema=vid.tema)
            self.intro = G.Intro(png, meta, W, H); self._f0 = None

    def frame(self, tf):
        v = self.v
        if self.intro is not None and tf < self.off:
            if self._f0 is None: self._f0 = self.r.frame(0.0)
            return np.asarray(self.intro.frame(tf, self._f0).convert("RGB"))
        t = min(tf - self.off, v.total - 1e-3)
        fr = self.r.frame(t)
        if self.outro is not None and t >= v.t_outro:
            fr = self.outro.frame(fr, t - v.t_outro)
        return fr

def kontak(vid, waktu, keluar="sheet.jpg", kolom=4, waktu_file=False):
    """Contact sheet. waktu = detik isi video (tanpa intro) kecuali waktu_file=True."""
    b = Bingkai(vid) if (waktu_file or vid.outro) else None
    fr = []
    for t in waktu:
        img = b.frame(t if waktu_file else t + b.off) if b else Perender(vid).frame(t)
        fr.append(cv2.resize(img, (240, 427)))
    while len(fr) % kolom: fr.append(np.zeros_like(fr[0]))
    rows = [np.hstack(fr[i:i + kolom]) for i in range(0, len(fr), kolom)]
    Image.fromarray(np.vstack(rows)).save(keluar, quality=90); return keluar

def _pilih_encoder_video():
    """Pilih encoder GPU NVIDIA (h264_nvenc) bila berfungsi di ffmpeg; fallback ke libx264."""
    cpu = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p"]
    if os.environ.get("WANVID_ENCODER", "").lower() == "cpu":
        return cpu
    kandidat = (
        ["-c:v", "h264_nvenc", "-preset", "p4", "-rc", "vbr", "-cq", "19", "-b:v", "0", "-pix_fmt", "yuv420p"],
        ["-c:v", "h264_nvenc", "-preset", "fast", "-cq", "19", "-pix_fmt", "yuv420p"],
    )
    frame_uji = b"\x00" * (256 * 256 * 3)
    for enc in kandidat:
        try:
            r = subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "256x256", "-r", "30",
                 "-i", "-", "-frames:v", "1", *enc, "-f", "null", "-"],
                input=frame_uji, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10,
            )
            if r.returncode == 0:
                return enc
        except (OSError, subprocess.TimeoutExpired):
            break
    return cpu

def _render_potong(vid, a, b_, keluar, enc=None):
    b = Bingkai(vid, buat_thumb=False)
    enc = enc or _pilih_encoder_video()
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", *enc, keluar], stdin=subprocess.PIPE)
    for i in range(a, b_):
        ff.stdin.write(np.ascontiguousarray(b.frame(i / FPS)).tobytes())
        if (i - a) % 150 == 0: print(f"frame {i}/{b_}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError(f"ffmpeg gagal saat encode dengan {enc[1]}")

def render(vid, keluar, backsound=None, proses=None):
    """Render gambar dibagi ke beberapa proses (default = jumlah CPU, maks 4), lalu disambung & diberi audio."""
    b = Bingkai(vid); n = int(round(b.total * FPS)); tmp = keluar + ".video.mp4"
    enc = _pilih_encoder_video()
    print(f"Encoder video: {enc[1]} ({'GPU' if 'nvenc' in enc[1] else 'CPU'})", flush=True)
    k = proses or max(1, min(4, os.cpu_count() or 1))
    import multiprocessing as mp
    if "fork" not in mp.get_all_start_methods(): k = 1
    batas = [round(n * i / k) for i in range(k + 1)]; bagian = [f"{keluar}.p{i}.mp4" for i in range(k)]
    if k == 1:
        _render_potong(vid, 0, n, tmp, enc)
    else:
        ctx = mp.get_context("fork"); ps = [ctx.Process(target=_render_potong, args=(vid, batas[i], batas[i + 1], bagian[i], enc)) for i in range(k)]
        for p_ in ps: p_.start()
        for p_ in ps: p_.join()
        daftar = keluar + ".list.txt"; open(daftar, "w").write("".join(f"file '{os.path.abspath(x).replace(chr(92), '/')}'\n" for x in bagian))
        subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", daftar, "-c", "copy", tmp])
        for x in bagian + [daftar]: os.remove(x)
    log = campur_audio(vid, b, tmp, keluar, backsound)
    os.remove(tmp)
    print("SFX:", ", ".join(f"{nm}@{t:.2f}" for t, nm in log))
    return keluar

def campur_audio(vid, b, video, keluar, backsound=None):
    """Audio fyp4: bus SFX 30% + ketikan 0,30 + VO (mulai di INTRO) + backsound 28% fade out 3 dtk -> -15 LUFS."""
    G = b.G; D = b.total
    sfx_w, ket_w = keluar + ".sfx.wav", keluar + ".ketik.wav"
    log = G.buat_audio(vid, D, b.off, sfx_w, ket_w)
    bs = backsound or os.path.join(ASSET, "backsound_edukasi.mp3")
    ins = ["-i", video, "-i", sfx_w, "-i", ket_w]; parts = ["[1:a]aresample=48000[s]", "[2:a]aresample=48000[k]"]; lab = ["[s]", "[k]"]; k = 3
    if vid.vo:
        ms = int(b.off * 1000)
        ins += ["-i", vid.vo]; parts.append(f"[{k}:a]aresample=48000,adelay={ms}|{ms},apad=whole_dur={D}[vo]"); lab.append("[vo]"); k += 1
    if bs and os.path.exists(bs) and not getattr(vid, "tanpa_musik", False):
        ins += ["-stream_loop", "-1", "-i", bs]
        parts.append(f"[{k}:a]aresample=48000,atrim=0:{D},asetpts=PTS-STARTPTS,volume={G.VOL_MUSIK},afade=t=out:st={max(0, D - 3)}:d=3[bg]"); lab.append("[bg]"); k += 1
    mix = f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-15:TP=-1.5:LRA=7,alimiter=limit=0.79:level=disabled[a]"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", ";".join(parts + [mix]), "-map", "0:v", "-map", "[a]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{D}", keluar])
    for f_ in (sfx_w, ket_w): os.remove(f_)
    return log

def naskah_vo(vid):
    """Naskah untuk ElevenLabs: satu kalimat per baris (frasa digabung, tanda * dibuang).
    Kalimat terakhir otomatis "Follow WanDrone Palembang!"."""
    return "\n".join(" ".join(L.frasa) for L in vid.langkah)

def percepat_vo(vo, tempo, keluar=None):
    """Percepat VO tanpa mengubah nada (atempo). Nama keluaran mengikuti nama VO supaya tidak tertukar."""
    if abs(tempo - 1.0) < 1e-3: return vo
    keluar = keluar or os.path.splitext(os.path.basename(vo))[0] + f"_x{tempo:g}.wav"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", vo, "-af", f"atempo={tempo}", "-ar", "48000", keluar])
    return keluar

def utama(vid, argv=None):
    """CLI: python adegan.py naskah | waktu | stills [t1,t2,..] | render hasil.mp4
       [--vo vo.mp3] [--tempo 1.15] [--musik file] [--judul "Rakit *POMPA AIR*|dari nol!"]
       [--profil foto.jpg] [--username nama_akun] [--nama "Nama"] [--platform Instagram] [--tanpa-intro] [--tanpa-outro]"""
    a = argv or sys.argv[1:]; vo = None; mus = None
    def arg(k):
        return a[a.index(k) + 1] if k in a else None
    vo = arg("--vo"); mus = arg("--musik")
    if arg("--judul"): vid.judul_thumb = arg("--judul")
    for k, kk in (("--profil", "foto"), ("--username", "username"), ("--nama", "nama"), ("--platform", "platform")):
        if arg(k): vid.profil[kk] = arg(k)
    if "--tanpa-intro" in a: vid.intro = False
    if "--tanpa-outro" in a and vid.langkah and vid.langkah[-1].outro: vid.outro = False; vid.langkah.pop()
    tempo = float(arg("--tempo")) if "--tempo" in a else (1.0 if vid.waktu_manual else 1.15)
    if "--tanpa-sfx" in a: vid.tanpa_sfx = True
    if vo: vo = percepat_vo(vo, tempo)
    if not a or a[0] == "naskah": print(naskah_vo(vid)); return
    vid.susun_waktu(vo)
    off = 2.65 if vid.intro else 0.0
    if a[0] == "waktu":
        for m, l, f in vid.frasa: print(f"{m + off:6.2f}  L{l:02d}  {f}")
        if vid.t_outro is not None: print(f"{vid.t_outro + off:6.2f}  outro follow")
        print("total", round(vid.total + off, 2), "(termasuk intro thumbnail)" if off else "")
        if vid.total < 40: print("PERINGATAN: isi < 40 dtk — tambah langkah/kalimat")
        return
    if a[0] == "stills":
        ts = [float(x) for x in a[1].split(",")] if len(a) > 1 and not a[1].startswith("--") else \
             [vid.l_mulai[i] + 0.7 for i in range(len(vid.langkah))]
        print(kontak(vid, ts)); return
    if a[0] == "render":
        if vid.total < 40: print(f"PERINGATAN: isi {vid.total:.1f} dtk < 40 dtk")
        print(render(vid, a[1], backsound=mus)); return
```


---

## FILE: `scripts/contoh_lokomotif.py`

```python
"""fyp5: contoh utama — alur build (rakit dari nol) dengan desain fyp4.
Jalankan dari folder kerja:  python3 <skill>/scripts/contoh_lokomotif.py naskah | waktu | stills | render lokomotif.mp4 [--vo vo.mp3]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rakit import *

v = Video("lokomotif diesel", tema="studio", bahasa="id")
v.judul_thumb = "Rakit *LOKOMOTIF*|dari nol!"   # judul intro thumbnail (| = baris baru, *kata kunci* kuning)
Zx = lambda m: m.putar(rz=90)     # sumbu Y -> sumbu X
Zz = lambda m: m.putar(rx=90)     # sumbu Y -> sumbu Z (gandar)

AXLES = [1.97, 1.55, 1.13, -1.13, -1.55, -1.97]
AY = 0.32           # tinggi pusat gandar

# ---------------- 1 silinder + piston (pembuka)
v.tambah("silinder1", bubut([(0.15, -0.25), (0.15, 0.25)], 32, tutup=False) + cincin(0.19, 0.15, 0.05, 32).geser(0, 0.25, 0)
         + cincin(0.19, 0.15, 0.05, 32).geser(0, -0.25, 0), "baja", pos=(0.1, 1.05, 0), kilap=0.8, bening=0.55)
v.tambah("piston1", gabung(silinder(0.135, 0.14, 28), cincin(0.138, 0.12, 0.015, 28).geser(0, 0.03, 0),
                           cincin(0.138, 0.12, 0.015, 28).geser(0, -0.01, 0),
                           sapuan([(0, -0.05, 0), (0, -0.40, 0)], 0.03, 8)), "besi", pos=(0.1, 1.05, 0), kilap=0.8)

# ---------------- rangka (platform) + mesin diesel V16
rk = kotak(5.0, 0.12, 0.95).geser(0, 0.62, 0)
for sx in (-2.5, 2.5): rk = rk + kotak(0.10, 0.22, 1.0).geser(sx, 0.55, 0) + kotak(0.14, 0.08, 0.14).geser(sx + (0.1 if sx > 0 else -0.1), 0.50, 0)
for x in np.arange(-2.3, 2.31, 0.46): rk = rk + kotak(0.05, 0.08, 0.98).geser(x, 0.54, 0)
v.tambah("rangka", rk, "hitam", kilap=0.3)

eng = kotak(1.75, 0.30, 0.55).geser(0, 0.83, 0)                                 # bak engkol
for i in range(8):
    x = -0.70 + i * 0.20
    for sz, rx in ((0.17, -35), (-0.17, 35)):
        eng = eng + kotak(0.17, 0.20, 0.20).putar(rx=rx).geser(x, 1.06, sz)      # blok silinder
        eng = eng + kotak(0.15, 0.06, 0.16).putar(rx=rx).geser(x, 1.16, sz * 1.35) # tutup katup
        eng = eng + baut(0.022, 0.02).putar(rx=rx).geser(x + 0.05, 1.20, sz * 1.38)
eng = eng + sapuan([(-0.85, 1.28, 0), (0.85, 1.28, 0)], 0.05, 12)               # pipa buang
eng = eng + bola(0.13).geser(0.98, 1.20, 0) + Zx(silinder(0.06, 0.25)).geser(0.98, 1.40, 0).putar() # turbo
eng = eng + Zx(roda_gigi(0.22, 24, 0.08, 0.05)).geser(-0.92, 0.88, 0)            # roda gila
v.tambah("mesin", eng, (120, 132, 148), kilap=0.6)

# ---------------- alternator utama
alt = Zx(silinder(0.30, 0.50, 40)) + Zx(sirip_aksial(0.30, 0.40, n=20, tinggi=0.04, tebal=0.03))
alt = alt + Zx(flens(0.34, 0.08, 0.05, n_baut=8)).geser(-0.26, 0, 0) + Zx(flens(0.34, 0.08, 0.05, n_baut=8)).geser(0.26, 0, 0)
alt = alt + kotak(0.25, 0.10, 0.20).geser(0, 0.34, 0)
v.tambah("alternator", alt, "biru_mesin", pos=(-1.30, 0.98, 0), kilap=0.45)

# ---------------- gandar: 2 roda berflens + poros + roda gigi (berputar di pusatnya)
def gandar():
    roda = bubut([(0.05, -0.05), (0.20, -0.05), (0.20, 0.02), (0.235, 0.03), (0.235, 0.05), (0.06, 0.05)], 36)
    roda = roda + cincin(0.12, 0.05, 0.11, 24)
    for k in range(6): roda = roda + kotak(0.035, 0.008, 0.10).geser(0, 0.052, 0.13).putar(ry=k * 60)
    m = Zz(roda).geser(0, 0, 0.30) + Zz(roda.putar(rx=180)).geser(0, 0, -0.30)
    m = m + Zz(silinder(0.035, 0.72, 16)) + Zz(roda_gigi(0.15, 22, 0.05, 0.03)).geser(0, 0, 0.17)
    return m
G = gandar()
for i, x in enumerate(AXLES): v.tambah(f"gandar{i}", G, "baja", pos=(x, AY, 0), kilap=0.8)

# ---------------- motor traksi (satu per gandar) + kabel
mt = None
for x in AXLES:
    s = 1 if x > 0 else -1
    one = Zz(silinder(0.12, 0.34, 28)) + Zz(sirip_aksial(0.12, 0.26, n=12, tinggi=0.025, tebal=0.02))
    one = one + Zz(flens(0.14, 0.04, 0.03, n_baut=6)).geser(0, 0, 0.17) + Zz(roda_gigi(0.06, 12, 0.05, 0.02)).geser(-0.13, -0.02, 0.17)
    one = one.geser(x - 0.21 * s * (1 if abs(x) != 1.55 else 1), AY + 0.07, -0.02)
    mt = one if mt is None else mt + one
v.tambah("motor_traksi", mt, "biru_mesin", kilap=0.5)
kb = None
for x in AXLES:
    s = 1 if x > 0 else -1
    path = bezier((-1.30, 0.70, 0.20), (-1.30, 0.58, 0.40), (x * 0.6, 0.60, 0.40), (x - 0.21 * s, AY + 0.19, 0.12), 30)
    c_ = sapuan(path, 0.022, 6, rapat=1.0)
    kb = c_ if kb is None else kb + c_
v.tambah("kabel", kb, "oranye", kilap=0.5)

# ---------------- bogie (rangka roda + pegas)
bg = None
for cx in (1.55, -1.55):
    b_ = kotak(1.25, 0.10, 0.06).geser(cx, AY + 0.02, 0.40) + kotak(1.25, 0.10, 0.06).geser(cx, AY + 0.02, -0.40)
    b_ = b_ + kotak(0.10, 0.08, 0.86).geser(cx + 0.21, AY + 0.14, 0) + kotak(0.10, 0.08, 0.86).geser(cx - 0.21, AY + 0.14, 0)
    for dx in (-0.42, 0.0, 0.42):
        for sz in (0.40, -0.40):
            b_ = b_ + sapuan(heliks(0.045, 0.12, 4, 16), 0.012, 5).geser(cx + dx, AY + 0.08, sz)
            b_ = b_ + kotak(0.14, 0.05, 0.10).geser(cx + dx, AY, sz)
    bg = b_ if bg is None else bg + b_
v.tambah("bogie", bg, "hitam", kilap=0.35)

# ---------------- rel + bantalan (bantalan bisa bergeser = kereta melaju)
bant = None
for x in np.arange(-4.2, 4.21, 0.35):
    b_ = kotak(0.16, 0.05, 1.0).geser(x, 0.025, 0)
    bant = b_ if bant is None else bant + b_
v.tambah("bantalan", bant, "kayu", kilap=0.1)
rel = None
for z in (0.30, -0.30):
    r_ = kotak(8.4, 0.03, 0.10).geser(0, 0.065, z) + kotak(8.4, 0.03, 0.035).geser(0, 0.08, z) + kotak(8.4, 0.02, 0.06).geser(0, 0.098, z)
    rel = r_ if rel is None else rel + r_
v.tambah("rel", rel, "baja", kilap=0.9)

# ---------------- radiator + kipas atap
rad = kotak(1.0, 0.16, 0.85).geser(0, 0, 0)
for k in range(14): rad = rad + kotak(0.012, 0.14, 0.80).geser(-0.45 + k * 0.07, 0.01, 0)
v.tambah("radiator", rad, (95, 105, 118), pos=(-1.75, 1.70, 0), kilap=0.6)
def kipas_atap():
    m = cincin(0.27, 0.24, 0.06, 40) + silinder(0.05, 0.05, 16)
    for k in range(5): m = m + kotak(0.20, 0.012, 0.07).putar(rx=20).geser(0.13, 0.0, 0).putar(ry=k * 72)
    return m
v.tambah("kipas1", kipas_atap(), "baja", pos=(-2.0, 1.82, 0), kilap=0.6)
v.tambah("kipas2", kipas_atap(), "baja", pos=(-1.45, 1.82, 0), kilap=0.6)

# ---------------- tangki bahan bakar
tk = kotak(1.6, 0.34, 0.78).geser(0, 0, 0)
for sx in (-0.8, 0.8): tk = tk + Zx(bubut([(0.0, 0), (0.17, 0.0), (0.17, 0.04)], 24)).geser(sx, 0, 0).skala(1, 1, 2.2)
tk = tk + kotak(1.62, 0.03, 0.80).geser(0, 0.10, 0) + kotak(1.62, 0.03, 0.80).geser(0, -0.10, 0)
tk = tk + silinder(0.05, 0.06).putar(rx=90).geser(-0.5, 0.05, 0.42)
v.tambah("tangki", tk, (70, 80, 92), pos=(0, 0.38, 0), kilap=0.4)

# ---------------- badan + kabin
bd = kotak(3.9, 0.92, 0.82).geser(-0.55, 1.15, 0)
for x in np.arange(-2.3, 1.3, 0.55): bd = bd + kotak(0.02, 0.80, 0.84).geser(x, 1.15, 0)          # garis pintu panel
for x in np.arange(-2.2, 1.3, 0.55): bd = bd + kotak(0.30, 0.18, 0.84).geser(x, 1.42, 0)         # kisi panel
bd = bd + sapuan([(-2.45, 0.95, 0.46), (1.35, 0.95, 0.46)], 0.015, 6) + sapuan([(-2.45, 0.95, -0.46), (1.35, 0.95, -0.46)], 0.015, 6)
bd = bd + silinder(0.07, 0.20, 16).geser(0.25, 1.71, 0)                                       # cerobong
kab = kotak(0.95, 1.12, 0.92).geser(1.95, 1.25, 0) + kotak(1.0, 0.06, 0.96).geser(1.95, 1.83, 0)
kab = kab + kotak(0.32, 0.46, 0.82).geser(2.48, 0.98, 0)                                      # hidung depan
for k in range(4): kab = kab + kotak(0.012, 0.40, 0.84).geser(2.40 + k * 0.05, 0.98, 0)
v.tambah("badan", bd, "oranye", kilap=0.35)
v.tambah("kabin", kab, "oranye", kilap=0.35)
jen = kotak(0.02, 0.30, 0.36).geser(2.43, 1.50, 0.22) + kotak(0.02, 0.30, 0.36).geser(2.43, 1.50, -0.22)
jen = jen + kotak(0.50, 0.28, 0.02).geser(1.95, 1.50, 0.465) + kotak(0.50, 0.28, 0.02).geser(1.95, 1.50, -0.465)
v.tambah("jendela", jen, "kaca", kilap=1.0, bening=0.3)
v.tambah("lampu", silinder(0.06, 0.03, 16).putar(rz=90).geser(2.65, 1.08, 0.25) + silinder(0.06, 0.03, 16).putar(rz=90).geser(2.65, 1.08, -0.25),
         (255, 240, 180), kilap=1.0)

# ---------------- poros engkol (terlihat lewat x-ray mesin)
ek = Zx(silinder(0.05, 1.75, 16))
for i in range(8):
    x = -0.70 + i * 0.20; a_ = i * 90
    ek = ek + kotak(0.04, 0.16, 0.10).geser(0, 0.07, 0).putar(rx=a_).geser(x - 0.04, 0, 0) + kotak(0.04, 0.16, 0.10).geser(0, 0.07, 0).putar(rx=a_).geser(x + 0.04, 0, 0)
    ek = ek + Zx(silinder(0.035, 0.10, 12)).geser(0, 0.12, 0).putar(rx=a_).geser(x, 0, 0)
v.tambah("engkol", ek, "baja", pos=(0, 0.83, 0), kilap=0.9)
# ---------------- girboks raksasa (masalah: kalau mesin disambung langsung ke roda)
gb = kotak(1.1, 0.9, 0.7).geser(0, 0, 0)
for k in range(6): gb = gb + baut(0.04, 0.03).putar(rx=90).geser(-0.45 + k * 0.18, 0.40, 0.36)
gb = gb + Zz(roda_gigi(0.38, 30, 0.08, 0.06)).geser(-0.2, 0.05, 0.40) + Zz(roda_gigi(0.22, 18, 0.08, 0.05)).geser(0.33, -0.15, 0.40)
gb = gb + Zz(silinder(0.04, 1.2, 12)).geser(0.33, -0.15, 0)
v.tambah("girboks", gb, (150, 80, 75), pos=(1.0, 0.55, 0), kilap=0.5)
# ---------------- gerbong di belakang ("menarik seluruh kereta")
gr = None
for k in range(2):
    x0 = -5.2 - k * 5.3
    g_ = kotak(5.0, 0.95, 0.9).geser(x0, 1.15, 0) + kotak(5.0, 0.08, 0.95).geser(x0, 0.64, 0)
    for j in range(6): g_ = g_ + kotak(0.45, 0.30, 0.92).geser(x0 - 1.9 + j * 0.76, 1.30, 0)
    for bx in (-1.7, 1.7):
        for ax in (-0.35, 0.35): g_ = g_ + Zz(cincin(0.20, 0.0, 0.06, 20)).geser(x0 + bx + ax, AY, 0.30) + Zz(cincin(0.20, 0.0, 0.06, 20)).geser(x0 + bx + ax, AY, -0.30)
    gr = g_ if gr is None else gr + g_
v.tambah("gerbong", gr, (70, 110, 150), kilap=0.3)
bant2 = None
for x in np.arange(-15.5, -4.2, 0.35):
    b_ = kotak(0.16, 0.05, 1.0).geser(x, 0.025, 0); bant2 = b_ if bant2 is None else bant2 + b_
for z in (0.30, -0.30): bant2 = bant2 + kotak(11.4, 0.06, 0.08).geser(-9.9, 0.075, z)
v.tambah("rel2", bant2, "baja", kilap=0.6)

GANDAR = [f"gandar{i}" for i in range(6)]
BADAN = ("badan", "kabin")

def roda(c, rps=1.0):
    for n in GANDAR: c.pose(n, rot=(0, 0, -360 * rps * c.T))


def piston(c):
    y = 1.05 + 0.10 * math.sin(c.T * 9)
    c.pose("piston1", pos=(0.1, y, 0))
    if math.sin(c.T * 9) > 0.6:
        c.semprot((0.1, 1.26, 0), (0, -0.2, 0), (255, 170, 60), n=40, laju=0.8, sebar=0.35, umur=0.25, ukuran=2, grav=0)

def listrik(c, kuat=1.0):
    for x in AXLES:
        s = 1 if x > 0 else -1
        path = bezier((-1.30, 0.70, 0.20), (-1.30, 0.58, 0.40), (x * 0.6, 0.60, 0.40), (x - 0.21 * s, AY + 0.19, 0.12), 30)
        c.alir(path, (255, 225, 110), n=int(10 * kuat), laju=1.6, ukuran=2, seed=int(abs(x) * 10))
    c.kilau((-1.30, 1.35, 0.2), 5)

def asap(c, n=50):
    c.semprot((0.25, 1.85, 0), (-0.6, 1.0, 0), (175, 182, 195), n=n, laju=0.9, sebar=0.25, umur=1.8, ukuran=5, grav=0.3, seed=21)
    c.semprot((0.25, 1.85, 0), (-0.7, 1.0, 0), (120, 128, 142), n=n, laju=0.8, sebar=0.30, umur=2.0, ukuran=4, grav=0.3, seed=22)
    c.semprot((0.25, 1.85, 0), (-0.5, 1.0, 0), (225, 230, 238), n=n // 2, laju=1.0, sebar=0.20, umur=1.4, ukuran=3, grav=0.3, seed=23)


def engkol_putar(c, rps=1.5):
    c.pose("engkol", rot=(c.T * 360 * rps, 0, 0))

def mesin_hidup(c):
    engkol_putar(c)

def girboks_masalah(c):
    c.warna("girboks", (205, 70, 60))
    if c.p > 0.3: c.label("girboks", "TERLALU BESAR", (216, 69, 63), (0, 0.5, 0))

def melaju(c, kec=2.2):
    roda(c, kec / (2 * math.pi * 0.235))
    c.pose("bantalan", pos=(-((c.T * kec) % 0.35), 0, 0)); c.pose("rel2", pos=(-((c.T * kec) % 0.35), 0, 0))
    for n in ("kipas1", "kipas2"): c.pose(n, rot=(0, c.T * 720, 0))
    engkol_putar(c, 3)
    asap(c)

MOTOR1 = ("titik", (1.40, AY + 0.07, 0), 0.75)
GIGI1 = ("titik", (1.55, AY, 0.17), 0.45)
FLENS = ("titik", (1.97, 0.12, 0.33), 0.40)
LOKO = ["badan", "kabin", "rangka", "bogie"]

v.cerita(
    Langkah("Kalau kamu bakar *solar* | di dalam silinder baja, | ledakannya | mendorong piston ke bawah.",
            Kam((0.1, 1.05, 0), (20, 40), 12, 4.2), baru=["silinder1", "piston1"], tampil=["silinder1", "piston1"],
            fokus=["silinder1", "silinder1", ("titik", (0.1, 1.22, 0), 0.35), "piston1"],
            label={"silinder1": ("SILINDER", EMAS, (0.15, 0.20, 0)), "piston1": ("PISTON", EMAS, (0.14, -0.05, 0))},
            gerak=piston),
    Langkah("Jejerkan enam belas | silinder itu | pada satu poros engkol, | dan jadilah | *mesin diesel*.",
            Kam((0.1, 0.95, 0), (35, 55), 22, 9.0), baru=["engkol", "mesin", "rangka"], muncul={"rangka": 3},
            bangun={"engkol": "susun", "mesin": "susun", "rangka": "sapu"}, lama_bangun=1.8,
            sembunyi=["silinder1", "piston1"], fokus=["mesin", "mesin", "engkol", ["mesin", "rangka"], "mesin"],
            label={"engkol": ("POROS ENGKOL", EMAS, (0.6, 0, 0)), "mesin": ("MESIN V16", EMAS, (0.3, 0.45, 0.2))},
            gerak=lambda c: (engkol_putar(c), c.tembus("mesin", kadar=0.8) if c.v.frasa and 2 <= _fi(c) <= 2 else None),
            dengung=True),
    Langkah("Tapi kalau langsung | disambung ke roda, | butuh *girboks* | raksasa.",
            Kam((0.5, 0.8, 0), (55, 70), 14, 9.0), baru=["girboks"], muncul={"girboks": 1}, bangun="sapu",
            fokus=["mesin", "girboks", "girboks", ["mesin", "girboks"]], zoom=1.1,
            gerak=lambda c: (engkol_putar(c), girboks_masalah(c)), dengung=True),
    Langkah("Jadi biarkan mesin | memutar generator. | Itulah | *alternator* utama.",
            Kam((-0.7, 1.0, 0), (60, 40), 18, 7.5), baru=["alternator"], muncul={"alternator": 1}, bangun="susun",
            sembunyi=["girboks"], fokus=["mesin", "alternator", "alternator", "alternator"],
            label={"alternator": ("ALTERNATOR", EMAS, (0, 0.35, 0.1))},
            gerak=lambda c: (engkol_putar(c), c.tanda_putar((-1.30, 0.98, 0), 0.45, (1, 0, 0), 1.2), c.kilau((-1.30, 1.35, 0.2), 5)), dengung=True),
    Langkah("Listriknya mengalir | lewat *kabel* tebal | ke motor | di setiap gandar.",
            Kam((0, 0.7, 0), (30, 15), 24, 18.0), baru=["kabel", "motor_traksi"] + GANDAR, muncul={"motor_traksi": 2, **{g: 3 for g in GANDAR}},
            bangun={"kabel": "tumbuh", "motor_traksi": "susun", **{g: "sapu" for g in GANDAR}}, lama_bangun=1.2,
            fokus=["alternator", "kabel", "motor_traksi", GANDAR],
            label={"kabel": ("KABEL DAYA", EMAS, (0.2, 0.6, 0.4)), "motor_traksi": ("MOTOR TRAKSI", EMAS, (1.34, AY + 0.20, 0))},
            gerak=lambda c: (engkol_putar(c), listrik(c)), dengung=True),
    Langkah("Tiap *motor traksi* | memutar rodanya | lewat roda gigi kecil.",
            Kam((1.55, 0.45, 0.2), (40, 60), 14, 6.0), baru=["bogie"], muncul={"bogie": 1}, bangun="sapu",
            fokus=[MOTOR1, "gandar1", GIGI1], label={"bogie": ("BOGIE", EMAS, (1.55, AY + 0.1, 0.40))},
            gerak=lambda c: (roda(c, 0.6), listrik(c, 0.6), c.sorot("gandar1"),
                             c.tembus("gandar0", "gandar1", "gandar2", "bogie", kadar=0.75) if _fi(c) == 0 else None,
                             c.tanda_putar((1.55, AY, 0.32), 0.32, (0, 0, 1), 1.0), c.label("gandar1", "RODA GIGI", EMAS, (0, 0.05, 0.17))), dengung=True),
    Langkah("Roda baja | berpinggiran *flens* | tetap terkunci | di atas rel.",
            Kam((1.4, 0.35, 0.3), (60, 80), 10, 6.8), baru=["bantalan", "rel"], muncul={"bantalan": 2, "rel": 2}, bangun="susun", lama_bangun=1.0,
            fokus=["gandar0", FLENS, ["gandar0", "gandar1", "gandar2"], ("titik", (1.5, 0.08, 0.3), 1.0)],
            label={"rel": ("REL", EMAS, (1.0, 0.10, 0.30))}, zoom=1.0,
            gerak=lambda c: (roda(c, 0.4), c.label("gandar0", "FLENS", EMAS, (0, -0.18, 0.33)))),
    Langkah("Mesinnya panas, | jadi pasang *radiator* | dan kipas besar | di atap.",
            Kam((-1.6, 1.4, 0), (-35, -15), 30, 8.2), baru=["radiator", "kipas1", "kipas2"], muncul={"radiator": 1, "kipas1": 2, "kipas2": 2},
            bangun="susun", fokus=["mesin", "radiator", ["kipas1", "kipas2"], ["radiator", "mesin"]],
            label={"radiator": ("RADIATOR", EMAS, (0, 0.1, 0.4)), "kipas1": ("KIPAS", EMAS, (0, 0.05, 0))},
            gerak=lambda c: (engkol_putar(c), [c.pose(n, rot=(0, c.T * 720, 0)) for n in ("kipas1", "kipas2")],
                             c.warna("mesin", (215, 105, 70)), [c.gelombang_panas((x, 1.42, 0)) for x in (-0.4, 0.1, 0.6)],
                             c.angin((-2.0, 1.86, 0), (0, 1, 0), n=20, laju=1.6, sebar=0.2), c.angin((-1.45, 1.86, 0), (0, 1, 0), n=20, laju=1.6, sebar=0.2, seed=7)),
            dengung=True),
    Langkah("Gantung *tangki solar* | di bawahnya,", Kam((0, 0.6, 0), (20, 5), 10, 9.6), baru=["tangki"], bangun="sapu",
            fokus=["tangki", ["tangki", "rangka"]], label={"tangki": ("TANGKI SOLAR", EMAS, (0.3, 0.15, 0.4))}),
    Langkah("bungkus semuanya | dengan *badan baja*, | lalu pasang kabin | di depan.",
            Kam((0.1, 0.95, 0), (55, 35), 16, 19.0), baru=["badan", "kabin", "jendela", "lampu"], muncul={"kabin": 2, "jendela": 2, "lampu": 3},
            bangun={"badan": "sapu", "kabin": "sapu", "jendela": "susun", "lampu": "susun"}, lama_bangun=1.4,
            fokus=[["rangka", "mesin"], "badan", "kabin", ["kabin", "lampu"]], label={"badan": ("BADAN BAJA", EMAS, (-0.5, 0.95, 0.42)), "kabin": ("KABIN", EMAS, (1.95, 1.85, 0))}),
    Langkah("Buka gasnya, | dan ribuan | *tenaga kuda* | menarik seluruh kereta.",
            Kam((0.2, 0.9, 0), (25, 10), 12, 17.5), baru=["gerbong", "rel2"], muncul={"gerbong": 3, "rel2": 3}, bangun="sapu", lama_bangun=0.9,
            fokus=[("titik", (2.0, 1.3, 0), 1.6), "mesin", ["gandar0", "gandar1", "gandar2"], None], dengung=True,
            gerak=lambda c: (melaju(c), c.tembus("badan", "kabin", "tangki", kadar=0.8) if _fi(c) in (1, 2) else None,
                             listrik(c), c.warna("lampu", (255, 255, 220)),
                             c.label("mesin", "3.000+ HP", (216, 69, 63), (0.3, 0.5, 0)) if _fi(c) >= 1 else None)),
    Langkah("Selamat! | Kamu baru saja membuat | *lokomotif diesel-elektrik*!",
            Kam((-2.0, 0.9, 0), (40, 25), (14, 18), 24.0), selamat=True, dengung=True,
            gerak=lambda c: (melaju(c), c.kilau((2.66, 1.08, 0.25), 7), c.kilau((-0.8, 1.9, 0.3), 5, 2.0), c.kilau((1.2, 1.7, -0.3), 5, 4.0))),
)

def _fi(c):
    """indeks frasa yang sedang diucapkan di langkah ini"""
    fs = [m for m, l, _ in c.v.frasa if l == c.li]
    return max([0] + [k for k, m in enumerate(fs) if m <= c.T + 1e-6])

if __name__ == "__main__":
    utama(v)
```


---

## FILE: `assets/retention_check.py`

```python
#!/usr/bin/env python3
"""fyp - audit retensi MP4 hasil render: cari 'detik mati' tempat penonton cenderung swipe.

Pemakaian:
  python3 retention_check.py hasil.mp4 [--edl edl.json] [--intro 1.0] [--max-dur 120] [--json laporan.json]
  --intro: durasi intro thumbnail di awal (dtk). Frame akhir dibandingkan dengan frame pertama SETELAH intro.

Yang diperiksa (exit code 1 bila ada yang melanggar):
  1. Frame pertama (t=0) tidak kosong/hitam dan sudah ada suara dalam 0,5 dtk pertama.
  2. Tidak ada jendela visual statis > MAX_STATIC dtk (selisih antar frame ~0).
  3. Tidak ada hening audio > MAX_SILENCE dtk (di mana pun, termasuk akhir video).
  4. Akhir video tidak fade ke hitam dan frame akhir mirip frame awal (loop mulus).
  5. Durasi total <= --max-dur dtk (default 120; video panjang di atas 1 menit diperbolehkan, tapi tiap detik tetap harus berisi).
  6. (opsional, dengan --edl) jarak antar event overlay <= MAX_EVENT_GAP dtk.
"""
import argparse, json, subprocess, sys
import numpy as np

MAX_STATIC, MAX_SILENCE, MAX_DUR, MAX_EVENT_GAP = 1.2, 0.45, 120.0, 2.2
FPS, SR = 8, 8000
STATIC_THR = 0.9      # rata-rata |selisih| piksel (0-255) di bawah ini dianggap diam
SILENCE_DB = -48.0

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, check=True).stdout

def duration(path):
    out = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.decode().strip())

def load_frames(path):
    w, h = 72, 128
    raw = sh(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={w}:{h}:flags=area",
              "-pix_fmt", "gray", "-f", "rawvideo", "-"])
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    return a

def load_audio(path):
    raw = sh(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

def runs(flags, step, min_len):
    """Kembalikan [(mulai, akhir)] untuk deretan True yang lebih panjang dari min_len dtk."""
    out, s = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and s is None: s = i
        if not f and s is not None:
            if (i - s) * step >= min_len: out.append((round(s * step, 2), round(i * step, 2)))
            s = None
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--edl"); ap.add_argument("--json")
    ap.add_argument("--intro", type=float, default=0.0); ap.add_argument("--max-dur", type=float, default=MAX_DUR)
    a = ap.parse_args()
    rep, bad = {}, []
    dur = duration(a.video); rep["durasi"] = round(dur, 2)
    fr = load_frames(a.video); au = load_audio(a.video)

    # 5. durasi
    if a.intro > 3.05: bad.append(f"Intro thumbnail {a.intro:.2f} dtk > 3 dtk: pendekkan.")
    if dur > a.max_dur: bad.append(f"Durasi {dur:.1f} dtk > {a.max_dur:.0f} dtk: potong naskah/adegan.")

    # 1. detik 0
    f0 = fr[0]
    if f0.std() < 12 or f0.mean() < 18:
        bad.append("Frame pertama kosong/gelap: taruh hook + ilustrasi penuh sejak t=0.")
    n05 = int(0.5 * SR); rms0 = float(np.sqrt(np.mean(au[:n05] ** 2) + 1e-12))
    if 20 * np.log10(rms0 + 1e-9) < SILENCE_DB:
        bad.append("Tidak ada suara di 0,5 dtk pertama: mulai VO/SFX pada t=0.")

    # 2. visual statis
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    st = runs(d < STATIC_THR, 1 / FPS, MAX_STATIC); rep["visual_statis"] = st
    for s, e in st: bad.append(f"Visual nyaris diam {s}-{e} dtk: tambah event/gerak (zoom punch, coretan, kartu, transisi).")

    # 3. hening audio
    blk = int(0.1 * SR); n = len(au) // blk
    db = 20 * np.log10(np.sqrt((au[: n * blk].reshape(n, blk) ** 2).mean(axis=1)) + 1e-9)
    si = runs(db < SILENCE_DB, 0.1, MAX_SILENCE); rep["hening_audio"] = si
    for s, e in si: bad.append(f"Hening audio {s}-{e} dtk: isi VO/SFX/ambient (jangan ada dead air).")

    # 4. akhir video
    last = fr[-1]; mid = fr[len(fr) // 2]
    if last.mean() < 0.5 * max(mid.mean(), 1):
        bad.append("Akhir video fade ke gelap: set fade_out 0 supaya loop mulus.")
    ref = fr[min(len(fr) - 1, int(a.intro * FPS) + 1)]; loop = float(np.abs(fr[-1] - ref).mean()); rep["selisih_frame_akhir_awal"] = round(loop, 1)
    if loop > 35: bad.append(f"Frame akhir beda jauh dari frame awal ({loop:.0f}): rancang penutup yang nyambung ke hook (loop).")

    # 6. celah event dari EDL
    if a.edl:
        edl = json.load(open(a.edl)); ts = sorted(float(o["t"]) for o in edl.get("overlays", []) if "t" in o)
        ts = [0.0] + ts + [dur]; gaps = [(round(x, 2), round(y, 2)) for x, y in zip(ts, ts[1:]) if y - x > MAX_EVENT_GAP]
        rep["celah_event"] = gaps
        for s, e in gaps: bad.append(f"Tidak ada event overlay {s}-{e} dtk (> {MAX_EVENT_GAP} dtk).")

    rep["masalah"] = bad
    print(f"Durasi {dur:.1f} dtk | selisih frame akhir-awal {loop:.1f}")
    print("LOLOS: tidak ada detik mati." if not bad else "PERLU DIPERBAIKI:")
    for b in bad: print(" -", b)
    if a.json: json.dump(rep, open(a.json, "w"), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
```
