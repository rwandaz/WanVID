---
name: wanvid2
description: "wanvid2 = versi hemat token dari wanvid1: video animasi rakit 3D vertikal 9:16 (alur Kalau kamu… → Tapi… → Jadi… → Selamat!), desain malam navy fyp4, SSAA 2×2, encoding GPU h264_nvenc, kamera lega, parallax 2D, outro WanDrone Palembang. Pakai saat pengguna menyebut wanvid2."
---

# wanvid2 — animasi rakit 3D, desain fyp4 (hemat token)

Versi ramping dari `wanvid1`: alur, mesin, kualitas render, intro thumbnail 2,65 dtk, dan outro **`@wan.drone.plg` / `WanDrone Palembang`** identik, tetapi instruksi dipadatkan + template & validator 1-perintah agar jauh lebih hemat token.

Folder skill: `~/.gemini/config/skills/wanvid2/` (`scripts/` = mesin, `assets/` = aset, `references/` = detail opsional — **baca `references/detail_desain.md` hanya bila perlu ubah visual/audio**).

## Input & Aturan VO
| Input | Default |
|---|---|
| Topik | wajib |
| Durasi isi | ≥40 dtk (+2,65 dtk intro). Pendek 40–55 dtk (±110–140 kata, 10–13 langkah); panjang 90–106 dtk |
| Bahasa | Indonesia (`bahasa="en"` hanya bila diminta) |
| VO | **Render MP4 hanya SEKALI setelah VO masuk.** Sebelum VO cukup naskah + `stills`. Tanpa VO hanya bila pengguna memintanya |
| Profil outro | Bawaan `@wan.drone.plg` / `WanDrone Palembang` |

## Rumus Naskah (orang kedua "kamu", frasa 2–4 kata dipisah `|`)
- Pembuka: `Kalau kamu ... | kamu sudah membuat ...` / `jadilah ...`
- Masalah: `Tapi ...` (wajib ada visual masalah)
- Solusi: `Jadi ...` / `Yuk ...` → `Itulah ...` (ulangi 4–8×)
- Penutup wajib: `Selamat! | Kamu baru saja membuat | *[BENDA]*!` (`selamat=True`)
- CTA otomatis (jangan tulis di `cerita()`): `Follow WanDrone Palembang!`
- Tandai **satu** `*kata kunci*` per kalimat (kotak kuning di caption; otomatis dibuang dari `naskah`).

## Alur Kerja Ringkas (Hemat Token)
1. **Riset fakta singkat** (komponen & angka sungguhan).
2. **Buat folder proyek** & salin `scripts/adegan_template.py` → `adegan.py` (tidak perlu baca `rakit.py` atau semua `contoh_*.py`).
3. **Bangun objek detail dengan helper ringkas** (hindari `kotak()` polos): `kotak_halus(sx,sy,sz)`, `kapsul(r,h)`, `rumah_silinder(r,h,sirip=,baut=)`, `bubut([(r,y),...], halus=True)`, `flens`, `lingkar_baut`, `baut`, `sirip_aksial`, `pelat_nama`, `sudu_lembar`, `roda_gigi`, `sapuan(jalur, r)`.
4. **Cek naskah & waktu**: `python3 adegan.py naskah` dan `python3 adegan.py waktu` (pastikan isi ≥40 dtk).
5. **Pratinjau 1× saja**: `python3 adegan.py stills` → baca `sheet.jpg` & `thumbnail_zona_aman.png` sekali (default kamera lega & `tema="studio"` sudah aktif). Perbaiki hanya bila ada cacat nyata. **Jangan render MP4 dulu.**
6. **Kirim Tahap 1 ke pengguna**: naskah ElevenLabs dalam **1 blok kode** + setelan (`Multilingual v2, stability ±0,45, speed 1,05–1,10`), tanya sumber VO, dan tautkan `sheet.jpg`.
7. **Render sekali setelah VO masuk**:
   `python3 adegan.py render hasil.mp4 --vo vo.mp3 [--tempo 1.15]`
   *(Otomatis memakai `h264_nvenc` GPU bila didukung `ffmpeg`, fallback `libx264`; paksa CPU dengan `WANVID_ENCODER=cpu`.)*
8. **Validasi 1 perintah**:
   `python3 ~/.gemini/config/skills/wanvid2/scripts/cek_hasil.py hasil.mp4 --vo <vo_x1.15.wav>`
   Lalu baca `hasil_sheet_final.jpg` sekali untuk memastikan frame akhir bersih.
9. **Kirim Tahap 2 (urut)**: tautan MP4 + `hasil_sheet_final.jpg`, **caption posting** santai (emoji, "haha"/"hihihi", panah ➡️, CTA persis `Follow WanDrone Palembang!`, 4–6 tagar), **komentar tersemat** (≤140 karakter, 3 pilihan benda berikutnya), dan **1 paragraf ringkasan** (durasi, retensi, backsound 28% fade 3 dtk, SFX 30% + detik, ketikan 0,30, LUFS/peak, korelasi VO, outro).

## Cheat-Sheet API `rakit.py`
- `Video(judul, tema="studio", bahasa="id", warna_latar=None)` — bawaan `tema="studio"` (cincin orbit tipis + nebula + parallax 2D multi-lapis); pakai `tema="grid"` hanya bila perlu lantai kotak. Set `v.judul_thumb`, `v.chip_thumb`, opsional `v.stempel_thumb`.
- `v.tambah(nama, mesh_atau_fn(T), warna, pos=, rot=, skala=, induk=, kilap=0..1, bening=0..1, air=dict(jenis="alir|kolam|radial", laju=, pekat=))`
- Warna `PAL`: `tembaga, emas, kuningan, baja, besi, biru_mesin, biru, merah, hijau, hijau_tua, krem, hitam, putih, air, kayu, oranye, kaca, ungu`.
- `Langkah(teks, kam=Kam(target, yaw, pitch, jarak), baru=[], fokus=[per frasa], zoom=1.0, sendiri=0, muncul={nama:i}, bangun="auto|tumbuh|susun|sapu|masuk", lama_bangun=1.0, label={nama:"TEKS"|("TEKS",warna,(dx,dy,dz))}, sorot=[], tampil=[], sembunyi=[], gerak=fn, selamat=False, dengung=False)`.
- `def g(c):` — `c.p`, `c.t`, `c.T`, `c.pose(nama, pos=, rot=, skala=)`, `c.warna(nama, rgb)`, `c.tembus(nama, kadar=0.8)`, `c.label(...)`, `c.sorot(...)`, `c.alir(jalur, warna, n, laju, ukuran)`, `c.angin(...)`, `c.semprot(...)`, `c.tanda_putar(...)`, `c.gelombang_panas(pos)`, `c.kilau(pos)`.

## Aturan Wajib
- Fakta teknis harus benar; jangan mengarang fungsi komponen.
- Variasikan `fokus`: campur two-shot `["a","b"]`, `None` (wide shot), dan `c.tembus` (x-ray); pakai `sendiri=1` hanya di 1–2 komponen pembuka.
- Setiap komponen baru wajib berlabel chip saat muncul dan teranimasi (`bangun`).
- Label di y=430–940, caption di y=150–380; satu kata kunci kuning per kalimat.
- Jangan ada gerakan terlalu cepat: gunakan transisi bawaan yang tenang (`v.transisi = 1.15`, `lama_bangun ≥ 1.4`), hindari lompatan sudut `Kam` ekstrem antar langkah (selisih yaw ≤ ±25°), dan jaga rotasi/efek tetap halus (≤120°/dtk kecuali momen penegasan singkat).
- Jangan menaikkan volume musik/SFX diam-diam; tanpa merek/logo asli; tanpa konfeti/karakter pemandu.
