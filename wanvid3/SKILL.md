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
   - Bangun objek detail dengan helper siap pakai (`scripts/komponen_halus.py` + `scripts/aset_drone.py`: `buat_drone_lipat`, `pose_drone_lipat`, `buat_tutup_gimbal`, `buat_smart_controller`, `buat_landing_pad`, `buat_tas_drone`, `buat_meja_bengkel`, `buat_alam_outdoor` — **jauh lebih hemat token** dan 100% konsisten).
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
- **Kamera kontinu tanpa lompat/zigzag:** `rakit.py` kini memakai filter *smoothing window* kausal (`v.transisi = 1.35`, `v.potong = False`) + *shortest-arc yaw unwrapping* — sudut kamera **tidak lagi lompat** antar-frasa atau bolak-balik hadap kanan↔kiri saat frasa pendek.
- **Anti-glitch & anti-kedip pada objek:**
  - Pisahkan tiap permukaan bertumpuk minimal `0,015–0,03` unit agar tidak terjadi *z-fighting* / kedip.
  - **Dilarang** memakai `bening` pada bidang luas (air/sungai/lantai/meja) karena pola dithering Bayer berkedip saat kamera bergerak.
  - **Dilarang** kedip/getar frekuensi tinggi (`sin(c.T * f)` dengan `f > 3` untuk `c.warna`, `c.pose`, `c.sorot`, atau `skala`) dan hindari ganti `fokus` bolak-balik di tiap frasa pendek.
  - Lampu navigasi cukup **denyut lembut** (`≤1,5 Hz`, bukan kedip biner kasar/strobo).
- **Baling-baling drone wajib berputar cepat saat terbang:** pisahkan tiap baling-baling sebagai child terpisah (`induk="piv_*"` / poros motor) dan pastikan berputar **cepat & aktif di semua langkah saat drone terbang/hover** (`18–28 rad/dtk`, opsional ditambah efek cakram putar tipis agar terasa kencang & mulus). Untuk komponen mekanik non-baling-baling, jaga gerak tetap tenang (`v.transisi = 1.35`, `lama_bangun ≥ 1.4`, selisih yaw ≤ ±25°, rotasi ≤ 2,1 rad/dtk). Tanpa merek/logo asli; tanpa konfeti/karakter pemandu.
- **Outro bersih:** langsung menyatu ke latar video terakhir yang di-blur (**tanpa shape kartu besar & tanpa teks berulang**), menampilkan logo `assets/avatar.jpg`, `WanDrone Palembang`, IG `@wan.drone.plg`, TikTok `@wan.drone`, dan tombol `Follow → ✓ Following`.
