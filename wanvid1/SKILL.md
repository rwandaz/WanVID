---
name: wanvid1
description: "wanvid1 = alur skill build (benda dirakit dari nol: Kalau kamu… → Tapi… → Jadi… → Selamat! Kamu baru saja membuat …!) dengan desain fyp4 (malam navy, caption kuning diketik, intro thumbnail, outro follow, backsound 28%). Video 9:16. Pakai saat pengguna menyebut wanvid1."
---

# wanvid1 — alur build, desain fyp4

Video Reels/TikTok 9:16 yang menjelaskan cara kerja sebuah benda dengan **merakitnya dari nol** (alur skill build), tetapi **tampil dan terdengar seperti fyp4**: latar malam navy berbintang dengan grain kertas, objek kartun berkontur navy, caption kiri-atas Poppins dengan satu kata kunci berkotak kuning yang diketik, label chip krem, glow kuning, intro thumbnail 2,65 dtk, outro follow, backsound 28%, SFX fyp4 30%.

Skill ini **berdiri sendiri**: mesin render, font Poppins, backsound, SFX, foto profil bawaan, dan skrip intro/outro semuanya ada di folder ini. Tidak perlu memanggil skill build, fyp4, atau skill lain. Cari folder skill: `find ~/.gemini/config/skills -name gaya_fyp4.py -path "*wanvid1*"` → folder induk `scripts/` = mesin, `assets/` = aset.

## Input
| Dari pengguna | Default bila tidak diberi |
|---|---|
| Topik benda/alat ("pompa air", "kulkas", "rem cakram") | wajib |
| Durasi | isi **minimal 40 dtk** (+2,65 dtk intro): pendek 40–55 dtk (±110–140 kata, 10–13 langkah). "Panjang" = 90–106 dtk (20+ langkah) |
| Bahasa | **Indonesia**. Inggris hanya bila diminta (`Video(..., bahasa="en")`) |
| VO | **Render penuh hanya SEKALI, setelah VO dikirim** (ElevenLabs atau rekaman sendiri) supaya tidak kerja dua kali. Sebelum VO datang cukup naskah + adegan + pratinjau still. Render tanpa VO (waktu dari jumlah suku kata) hanya bila pengguna sendiri bilang tidak pakai VO / minta dirender duluan |
| Screenshot profil | Dipakai untuk outro (`--profil foto.jpg --username … --nama … --platform …`). Tanpa screenshot: profil bawaan @wan.drone.plg / WanDrone Palembang, dan sebut satu baris "Outro memakai profil bawaan; kirim screenshot profilmu bila ingin diganti." |

## Rumus cerita (WAJIB, dari build)
Sudut pandang orang kedua ("kamu"), seolah penonton sendiri yang merakit. Kalimat pendek dan santai, dipotong jadi frasa 2–4 kata dengan `|` (satu frasa = satu shot kamera + potongan caption yang diketik).

| Fungsi | Pola Indonesia | Pola Inggris |
|---|---|---|
| Pembuka (bahan sederhana) | `Kalau kamu [lilit/bakar/rebus/gulung] [bahan] [di mana],` → `kamu sudah membuat [BAGIAN].` / `jadilah [benda].` | `If you …, you've made a [PART].` |
| Masalah | `Tapi [begitu dilepas / sebagian besar bocor / kumparannya panas] …` | `But …` |
| Solusi | `Jadi [pasang / tambahkan / baut / tutup / sambungkan] [komponen] …` / `Yuk [buat / beri / gandakan] …` | `So add …` / `Let's …` |
| Pemberian nama | `Itulah [BAGIAN].` | `That's your [PART].` |
| Uji/aksi | `Dorong roda gilanya.` / `Nyalakan.` / `Sekarang ia jalan sendiri!` | `Give it a push.` |
| Penutup tetap | `Selamat! \| Kamu baru saja membuat \| *[BENDA]*!` | `Congratulations! \| You've just built \| *a [THING]*!` |
| CTA (otomatis) | `Follow WanDrone Palembang!` — ditambahkan mesin sebagai kalimat terakhir, jangan ditulis di `cerita()` | |

Alur: bahan → masalah "Tapi" → solusi "Jadi" diulang 4–8× (versi panjang 10+), tiap solusi menambah satu komponen berlabel; pakai angka konkret bila ada ("dua puluh gigi", label merah "3.000+ HP"). Lalu benda dijalankan penuh, "Selamat! …", dan outro follow.

**Kata kunci kuning (desain fyp4):** tiap kalimat (`Langkah`) boleh punya **satu** kata kunci yang dibungkus bintang, mis. `"Itulah | *alternator* utama."`. Kata itu tampil di caption dengan kotak kuning dan teks navy. Biasanya nama komponen yang baru dikenalkan. Bintang otomatis dibuang dari naskah VO.

## Storyboard & kamera variatif (WAJIB)
**Setiap frasa menampilkan benda yang sedang diucapkan**, dengan komposisi bervariasi (bukan terus-terusan zoom 1 benda terisolasi):
1. **Variasikan `fokus=[...]`**: campur close-up 1 komponen, **two-shot** `["kompA", "kompB"]` (saat dua bagian terhubung/berinteraksi), `("titik", (x,y,z), ukuran)` untuk detail, dan `None` (wide shot melihat rakitan utuh).
2. **Muncul tepat saat disebut**: `muncul={nama: indeks_frasa}`.
3. **Hemat `sendiri`**: pakai `sendiri=1` hanya untuk 1–2 komponen pembuka/inti; selebihnya tampilkan bersama rakitan yang sudah ada agar konteks tetap terlihat.
4. **Masalah & interaksi harus terlihat**: tiap "Tapi…" punya visual masalah (merah + `c.gelombang_panas`, bocor `c.semprot`/`c.angin`, ngebut `c.tanda_putar` + label merah). Gunakan `c.antar`, `c.alir`, `c.tembus` (x-ray bagian dalam), dan gerak komponen yang saling merespons.
5. Sebelum render, buat `stills` → cek gambar = kata.

## Desain fyp4 (sudah otomatis di mesin — jangan diganti gaya lain)
| Unsur | Spesifikasi |
|---|---|
| Kanvas | 720×1280, 30 fps, H.264 yuv420p (`h264_nvenc` GPU otomatis bila didukung `ffmpeg`, fallback `libx264`), AAC 44,1 kHz. Raster 3D memakai 2×2 SSAA internal di C + kontur AA halus |
| Objek | Kartun bersih: 4 pita bayangan, sisi gelap condong biru, kilap logam, oklusi ambien halus, **kontur navy #0D1430 ±2 px**, garis lipatan tipis. Tanpa tepi/stiker putih |
| Latar | Malam navy `#0D1430 → #39446E` dengan nebula lembut, panggung elips samar, ±85 bintang **parallax 2D multi-lapis** mengikuti gerak kamera, grain kertas halus + vignette ringan. Bawaan `tema="studio"` menampilkan cincin orbit tipis di bawah objek (tanpa kotak-kotak grid monoton); `tema="grid"` menambah lantai grid biru halus |
| Caption | Kiri-atas x=48, y=150, **Poppins Bold 46** (turun ke 42/40/36 bila kalimat panjang), krem `#F3ECDD`, lebar maks 624 px, maks 3–4 baris. Seluruh kalimat langkah tampil bertahap: frasa diketik saat diucapkan (≥24 huruf/dtk, selesai ±60% waktu frasa). **Satu kata kunci** (`*kata*`) berkotak kuning `#FCD563` teks navy, kotak menutup sampai bawah huruf berekor. Bayangan lembut di belakang teks. Tanpa emoji |
| Label | Chip krem membulat, teks Poppins Bold 22 navy, titik kuning (merah untuk peringatan/angka bila warna bar merah), garis siku krem 3 px ke titik jangkar mint. Pop ease-out-back + glare sweep sekali. Area y 430–940 (di bawah caption) |
| Sorot | Garis kuning tebal + pendar (glow) pada bagian baru (±0,9 dtk) atau yang dibahas |
| Efek | Partikel bulat halus, garis angin, busur kuning, bintang kilau 4 sudut, gelombang panas merah-oranye. Semua efek berpendar (glow) dan meredup di area caption supaya caption terbaca |
| Objek turun | Proyeksi digeser ±64 px ke bawah (`GESER_Y`) supaya atas layar untuk caption |
| Intro | **Thumbnail gaya fyp4 2,65 dtk** di awal file (otomatis, `scripts/thumb_fyp4.py`, sama dengan `make_thumbnail.py` skill fyp4): PNG 1080×1920 langit malam + bulan kanan atas + bintang, **chip krem** y≈340 (`Cara kerja <benda>` navy + `simpel!` merah), **judul besar Poppins Bold 104** kiri mulai y≈440, 2–3 baris maks ±14 huruf (`v.judul_thumb`, mis. `"Rakit *POMPA AIR*\|dari nol!"` → Rakit / POMPA AIR / dari nol!), satu kata kunci kotak kuning, **benda jadi dari video** (frame "Selamat!" tanpa caption, dipotong otomatis, tepi lembut) di y≈900–1590, stempel opsional, vignette + grain. Lalu kursor menyeret menyeleksi judul jadi kotak biru, jeda 1 dtk, whoosh, video mulai. Timeline isi bergeser +2,65 dtk. Pratinjau zona aman otomatis: `thumbnail_zona_aman.png` (merah 3:4, hijau 4:5, biru 1:1) |
| Outro | **Follow ±3,4 dtk** (otomatis): frame terakhir di-blur + zoom 1,00→1,10 + dim navy, baris akun (foto bercincin gradien, @username diketik, sub-label `Instagram · WanDrone Palembang`), tombol Follow → kursor klik → Following, lalu `WanDrone Palembang!` diketik (kata `Palembang!` kuning + coretan merah). Klik jatuh tepat di kata "Follow" pada VO. Tanpa kartu komentar ANIMASI |
| Audio | **Backsound `backsound_edukasi.mp3` 28%** mulai t=0, fade out 3 dtk terakhir. **Semua SFX 30%**: riser pembuka di t=0, klik + pop + whoosh intro, `sfx_salah` di kalimat "Tapi" (maks 2, lalu `sfx_slip` maks 4), `sfx_correct` di "Itulah/jadilah/sudah membuat" (maks 2, lalu `sfx_ding` maks 2), `sfx_pop` saat komponen muncul, whoosh tipis tiap pindah langkah, riser sintesis + `sfx_wow` di "Selamat!", dengung mesin halus di langkah `dengung=True`, klik/pop/ding di outro. SFX bawaan berjarak ≥1,5 dtk (prioritas: wow > salah/correct > ding > slip > pop). **Ketikan** jalur terpisah, puncak 0,30, mengikuti caption & teks outro. VO mulai di 2,65 dtk. Akhir: loudnorm −15 LUFS, puncak ≤ −1,5 dB |

## Tingkat detail (WAJIB & hemat token)
Utamakan helper bawaan `rakit.py` agar kode ringkas namun tidak mengotak/polos:
- **Hindari `kotak()` polos**: pakai `kotak_halus(sx, sy, sz)` (bevel), `kapsul(r, h)`, `bubut([(r,y),...], halus=True)`, atau `rumah_silinder(r, h)` (sudah termasuk flens, baut, & sirip dalam 1 panggilan).
- **Detail siap pakai**: `sirip_aksial`, `lingkar_baut`, `baut`, `flens`, `pelat_nama`, `sudu_lembar`, `roda_gigi`, `sapuan` (pipa/kabel).
- **Air (shader air)**: `v.tambah(nama, mesh, "air", air=dict(jenis="alir|kolam|radial", laju=..., pekat=...))`.
- **Kaca / X-ray**: `bening=0.3–0.4`; `c.tembus("rumah", kadar=0.8)` saat membahas bagian dalam.
- Patokan: ±12–15 komponen utama; tiap bagian baru minimal 2–3 detail kecil atau gunakan helper gabungan.

## Animasi pembentukan komponen (WAJIB — jangan muncul tiba-tiba)
`Langkah(..., bangun=..., lama_bangun=detik)`; bawaan `"auto"`.
| Cara | Efek | Pakai untuk |
|---|---|---|
| `"tumbuh"` | terbentuk mengikuti jalurnya, ujung menyala kuning | kawat, kumparan, pegas, kabel, pipa, aliran air |
| `"susun"` | potongan muncul satu per satu | kumparan per gigi, sirip, sudu, baut, pelat |
| `"sapu"` | lapis demi lapis dari bawah ke atas | badan besar: rumah motor, casing, ring, kaki |
| `"masuk"` | meluncur dari arah `masuk` | hanya bila naskah bilang "masukkan / dorong masuk" |
`lama_bangun` 0,8–1,5 dtk (lilitan penting 2–2,5 dtk), maks 80% panjang langkah. Boleh campur per bagian: `bangun={"stator": "sapu", "kumparan": "susun"}`.

## Alur kerja
1. **Riset & cek fakta** cara kerja benda (urutan komponen sungguhan, istilah, angka). Susun urutan rakit yang logis: tiap komponen baru menjawab satu masalah.
2. **Tulis naskah (Indonesia)** dengan rumus di atas, frasa dipisah `|`, satu `*kata kunci*` per kalimat, ±120–150 kata (isi ≥40 dtk). Sekaligus tulis **storyboard per frasa**. Kirim ke pengguna: naskah ElevenLabs dalam **satu blok kode** (cetak dengan `python3 adegan.py naskah`, sudah berakhir "Follow WanDrone Palembang!") + satu baris setelan (Multilingual v2, stability ±0,45, speed 1,05–1,10), lalu **tanya sumber VO**: ElevenLabs atau rekaman suara sendiri (dan minta screenshot profil untuk outro bila belum ada). Jangan menunggu persetujuan naskah — sambil menunggu VO, kerjakan langkah 3–5.
3. **Bangun benda (hemat token)** di `adegan.py` baru di folder kerja. Impor mesin: `sys.path.insert(0, "<folder skill>/scripts")`. Pakai API ringkas di bawah (`kotak_halus`, `kapsul`, `rumah_silinder`, `bubut`, `flens`) — **tidak perlu membaca semua file `contoh_*.py`** kecuali butuh referensi khusus. Sumbu y ke atas, lantai y=0, benda ±2–3 satuan. Isi `v.judul_thumb`.
4. **Tulis langkah** (`Langkah`) per kalimat: kamera, bagian baru, label, fokus per frasa, gerak/efek.
5. **Pratinjau (murah, beberapa detik)**: `python3 adegan.py waktu` lalu `python3 adegan.py stills` → `sheet.jpg`. Periksa: gambar = kata, label tidak menutupi caption, benda tidak terpotong, kata kunci kuning tepat. Perbaiki lalu ulangi. Kirim `sheet.jpg` ke pengguna sebagai pratinjau adegan sambil menunggu VO. **Jangan render MP4 di tahap ini.**
6. **Render SEKALI setelah VO masuk**: `python3 adegan.py render hasil.mp4 --vo vo.mp3 [--tempo 1.15] [--profil foto.jpg --username akun --nama "Nama"]`. Cek ulang `waktu --vo vo.mp3` dan `stills --vo vo.mp3` bila perlu (cepat) sebelum render. Render dibagi ke semua CPU (±4–5 mnt untuk video 55 dtk di 2 CPU). Jalankan di latar bila lama: `(setsid nohup python3 adegan.py render hasil.mp4 --vo vo.mp3 > log 2>&1 < /dev/null &)`. Tanpa `--vo` hanya bila pengguna memang tidak memakai VO.
7. **Cek hasil**: 12 frame jadi contact sheet dan dilihat; `python3 <skill>/assets/retention_check.py hasil.mp4 --intro 2.65` (harus LOLOS); loudness `ffmpeg -i hasil.mp4 -af ebur128=peak=true -f null -` (≈ −15 LUFS, puncak ≤ −1,5 dB). Bila ada VO: pastikan VO terdengar (korelasi envelope audio hasil vs VO ≥ 0,4).
8. Kirim paket (lihat "Yang dikirim").

**VO pengguna:** VO otomatis dipercepat 1,15× (`--tempo`, nada tetap; pakai `--tempo 1.0` bila VO sudah cepat atau rekaman sendiri yang pas). Frasa diselaraskan ke jeda suara (`silencedetect`). Pilih file VO secara eksplisit (nama file yang pengguna sebut / durasi terpanjang berisi ucapan) — jangan ambil mp3 pertama di folder unggahan. Beri tahu pengguna bahwa batas kalimat berasal dari jeda napas.

## Teknis — mesin `scripts/rakit.py` (API sama dengan build)
**Primitif** (`Mesh`, bisa `.geser`, `.putar`, `.skala`, `gabung(a,b,...)`/`a + b`): `kotak_halus(sx,sy,sz)` (utama), `kotak`, `kapsul(r,h)`, `silinder`, `kerucut`, `bola`, `bubut([(r,y),...])`, `cincin`, `roda_gigi`, `torus`, `sapuan(jalur, r)` dengan `bezier`, `heliks`, `busur_jalur`; detail: `rumah_silinder(r,h)`, `baut`, `lingkar_baut`, `flens`, `sirip_aksial`, `pelat_nama`, `sudu_lembar`.

**Bagian**: `v.tambah(nama, mesh_atau_fungsi(T), warna, pos=, rot=, skala=, induk=, kilap=0..1, bening=0..1, air=dict(...))`. Warna `PAL`: tembaga, emas, kuningan, baja, besi, biru_mesin, biru, merah, hijau, hijau_tua, krem, hitam, putih, air, kayu, oranye, kaca, ungu, atau RGB.

**Langkah**: `Langkah(teks, kam=Kam(target, yaw, pitch, jarak), baru=[...], fokus=[per frasa], zoom=1.0, sendiri=0, muncul={nama: i}, bangun=..., lama_bangun=1.0, label={nama: "TEKS" | ("TEKS", warna_bar, (dx,dy,dz))}, sorot=[...], tampil=[...], sembunyi=[...], gerak=fungsi, masuk="atas|kiri|kanan|depan|skala", selamat=False, lantai_emas=False, dengung=False)`. Langkah penutup "Selamat!" wajib `selamat=True` (memicu riser + wow dan dipakai untuk thumbnail). Label merah: `("TERLALU BESAR", (216, 69, 63))`.

**Fungsi gerak** `def g(c):` — `c.p` progres 0–1, `c.t` detik dalam langkah, `c.T` detik isi: `c.pose(nama, pos=, rot=, skala=, tetap=False)`, `c.antar(a, b, p0, p1)`, `c.warna(nama, rgb)`, `c.sorot`, `c.label`, `c.tembus(..., kadar=0.8)`, `c.alir(jalur, warna, n, laju, ukuran)`, `c.tanda_putar(pusat, r, sumbu, cepat)`, `c.angin(...)`, `c.semprot(...)`, `c.busur(...)`, `c.kilau(pos)`, `c.garis(p0,p1)`, `c.gelombang_panas(pos)`.

**Pengaturan video** (setelah `v = Video(...)`): `v.judul_thumb`, `v.chip_thumb = ("Cara kerja pompa air", "simpel!")` (bawaan dari judul video), `v.stempel_thumb = ("95%", "fakta singkat")` (opsional, stempel1 maks ±7 huruf, angka wajib ada di video; tanpa angka di video → jangan pakai stempel), `v.profil = dict(username=, nama=, platform=, foto=)`, `v.intro=False` / `--tanpa-intro`, `--tanpa-outro`, `--musik file` (ganti backsound), `--tanpa-sfx`.

**Lapisan desain** `scripts/gaya_fyp4.py` (thumbnail, `Outro`, audio) dan `scripts/intro_thumbnail.py` dipanggil otomatis oleh `render`/`stills`; ubah konstanta di sana hanya bila pengguna meminta (mis. `VOL_MUSIK`, `VOL_SFX`).

## Aturan & larangan
- **Fakta harus benar** — urutan rakit boleh disederhanakan, fungsi komponen jangan dikarang.
- Setiap komponen baru **wajib** diberi label chip saat pertama muncul, dan dibentuk dengan animasi.
- Satu langkah = satu ide; satu kata kunci kuning per kalimat; jangan dua komponen baru + dua label di satu frasa.
- Frame pertama video isi langsung menampilkan benda (setelah intro).
- Label di y 430–940; caption di y 150–±380. Benda tidak terpotong tepi kecuali close-up sengaja (atur `jarak`).
- Jangan meniru merek/logo asli; desain generik.
- Tanpa karakter pemandu/stiker bertepi putih (gaya fyp4 terbaru), tanpa kartu komentar ANIMASI, tanpa konfeti/lingkaran emas di penutup.
- Jangan menaikkan volume musik/SFX diam-diam. Bila VO tenggelam di bawah musik, laporkan satu baris dan tawarkan musik 15–20%.

## Checklist sebelum dikirim
- [ ] Naskah: "Kalau kamu…" → "Tapi…" → "Jadi…" (berulang, ada "Itulah …") → "Selamat! Kamu baru saja membuat *…*!" → (otomatis) "Follow WanDrone Palembang!"
- [ ] Satu `*kata kunci*` per kalimat, muncul kuning di caption
- [ ] Storyboard per frasa: `fokus` tiap frasa, gambar = kata, komponen muncul saat disebut, masalah terlihat
- [ ] `waktu`: isi ≥40 dtk, awal outro tepat 1,70 dtk sebelum "Follow"
- [ ] Label chip + sorot kuning tiap komponen baru, dibentuk dengan animasi
- [ ] Thumbnail gaya fyp4: cek `thumbnail_zona_aman.png` — chip, judul, kotak kuning, benda di dalam bingkai hijau 4:5; judul dan benda di dalam bingkai biru 1:1; teks tidak menimpa benda
- [ ] Intro thumbnail terbaca (judul tidak terpotong), outro lengkap (Follow → Following → WanDrone Palembang!)
- [ ] `retention_check` LOLOS; loudness ≈ −15 LUFS, puncak ≤ −1,5 dB; backsound terdengar di bawah VO
- [ ] Contact sheet dari MP4 akhir sudah dilihat

## Yang dikirim (urutan tetap)
1. **Tahap 1 (sebelum VO):** naskah ElevenLabs dalam satu blok kode + setelan, pertanyaan sumber VO, lalu pratinjau `sheet.jpg`.
2. **Tahap 2 (setelah VO, render sekali):** **MP4 720×1280** (SendUserFile) — sudah berisi intro thumbnail, tidak perlu PNG terpisah.
3. **Caption posting** dalam satu blok kode, gaya bahasa pengguna sendiri: santai, ada emoji, kata "haha"/"hihihi" supaya hidup dan tidak terdengar seperti AI. Susunan: hook pertanyaan rasa penasaran + emoji → ringkasan proses rakit dengan panah ➡️ dari bahan awal sampai benda jadi + "haha" → ajak perhatikan satu momen keren (mis. bagian x-ray) + "hihihi" → CTA persis `Follow WanDrone Palembang!` → 4–6 tagar (`#carakerja` + nama benda + 2–3 tagar sains + `#tahukahkamu`).
4. **Komentar tersemat** (blok kode, ≤140 karakter): satu pertanyaan ringan dengan 3 pilihan benda berikutnya, mis. `Habis ini enaknya aku rakit apa lagi? Kulkas, AC, atau mesin cuci? 👀🔧`. Sarankan membalas komentar dalam 60 menit pertama.
5. Satu paragraf ringkasan: durasi, hasil audit retensi, backsound 28% fade 3 dtk, SFX 30% (daftar + detik dari log render), ketikan 0,30, loudness/puncak, profil outro yang dipakai, catatan jujur (mis. video tanpa VO bila VO belum dikirim).

Contoh caption:
```
Pernah kepikiran nggak, lokomotif sebesar itu sebenernya kerjanya gimana? 🤔🚂

Semua dimulai dari bakar solar di satu silinder 😳 ➡️ jejerkan jadi mesin diesel ➡️ mesinnya muter generator ➡️ listriknya lari ke motor di tiap roda… dan ribuan tenaga kuda langsung narik kereta! haha

Perhatiin pas badan keretanya jadi tembus pandang, mesinnya kelihatan kerja di dalam hihihi 🤩

Follow WanDrone Palembang!

#carakerja #lokomotif #kereta #sains #teknik #tahukahkamu
```

## File
- `scripts/rakit.py` — mesin (primitif, kamera, latar malam, caption & label fyp4, efek + glow, render paralel, audio, CLI).
- `scripts/raster.c` — perender 3D kartun (4 pita, tanpa dither; dikompilasi otomatis dengan gcc di folder kerja).
- `scripts/thumb_fyp4.py` — thumbnail intro gaya fyp4 (dari `make_thumbnail.py` skill fyp4; `buat()` memotong benda jadi dari frame video, `pratinjau()` zona aman).
- `scripts/gaya_fyp4.py` — thumbnail (memanggil `thumb_fyp4`), outro follow, jadwal & campuran audio fyp4. `scripts/intro_thumbnail.py` — animasi intro kursor.
- `scripts/contoh_lokomotif.py` — **contoh utama** (Indonesia, 12 langkah + outro, ±56 dtk, kata kunci kuning, x-ray, masalah girboks merah, tanda putar, angin).
- `scripts/contoh_pompa.py`, `contoh_kipas.py`, `contoh_senter.py` — contoh tambahan (naskah Inggris dari build; ubah teks ke Indonesia + `*kata kunci*` bila dipakai).
- `assets/` — Poppins Bold/Medium, `avatar.jpg` (foto profil bawaan), `backsound_edukasi.mp3`, `typing-noises.mp3`, `riser_pembuka.mp3`, `sfx_pop/correct/slip/wow/ding/salah.mp3`, `sfx_whoosh.mp3`, `sfx_hum.mp3`, `retention_check.py`.
