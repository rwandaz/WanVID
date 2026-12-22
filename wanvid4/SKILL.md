---
name: wanvid4
description: "wanvid4 = generasi terbaru WanVID (evolusi wanvid3): animasi rakit 3D vertikal 9:16 dengan multi-lokasi + cahaya parallax, kamera kontinu Hann-window + preset kamera (kamera_presets.py), pustaka drone & properti siap pakai (aset_drone.py) lengkap cakram motion-blur baling-baling cepat, mode preview cepat --draft (15fps), intro thumbnail 2,65 dtk, dan outro bersih WanDrone Palembang (logo + IG @wan.drone.plg + TikTok @wan.drone). Pakai saat pengguna menyebut wanvid4."
---

# wanvid4 — animasi rakit 3D lengkap (preset kamera, rotor blur, `--draft`, aset siap pakai)

Folder skill: `~/.gemini/config/skills/wanvid4/` (otomatis terdeteksi juga di `~/.claude/skills/wanvid4/` atau lewat `WANVID4_DIR`).

## Peningkatan Baru di `wanvid4`
1. **Temporal *motion blur* + cakram putar baling-baling (`blur_*` + `blur_rim_*`):** *motion blur* ringan (`v.motion_blur = 0.28`, nonaktifkan dengan `--no-blur`) otomatis menghaluskan scene 3D & latar **tanpa membuat caption/label buram**; cakram *motion-blur* rotor otomatis aktif di `aset_drone.py` saat `spin_rad >= 10 rad/dtk`.
2. **Preset kamera siap pakai (`scripts/kamera_presets.py`):** `orbit_halus()`, `dolly_in()`, `drone_follow()`, `wide_reveal()`, `focus_detail()` — hemat token & bebas sudut buruk.
3. **Mode uji cepat `--draft`:** `python3 adegan.py render hasil.mp4 --vo vo.mp3 --draft` (`15fps`, 2× lebih cepat) untuk cek *timing* gerak & VO sebelum render final `30fps`.
4. **Mewarisi seluruh fitur terbaik `wanvid3`:** multi-lokasi `tema` per `Langkah`, cahaya parallax, kamera kontinu *Hann-window* + *shortest-arc yaw*, bayangan elips logis, `komponen_halus.py`, `aset_drone.py`, dan outro bersih **WanDrone Palembang**.

## Rumus Naskah (persis `wanvid2` — orang kedua "kamu", frasa 2–4 kata dipisah `|`)
- Pembuka: `Kalau kamu ... | kamu sudah membuat ...` / `jadilah ...` (untuk topik panduan/rute, pakai kata kerja logis seperti *tandai tepi sungai*, *tentukan titik*, *susun rute* — **jangan** menyuruh membuat objek alam yang sudah ada seperti *"buat sungai"*).
- Masalah: `Tapi ...` (wajib ada visual masalah)
- Solusi: `Jadi ...` / `Yuk ...` → `Itulah ...` (ulangi 4–8×)
- Penutup wajib: `Selamat! | Kamu baru saja membuat | *[BENDA]*!` untuk benda rakitan, atau `Selamat! | Kamu baru saja | *melakukan [AKSI]*!` untuk topik panduan/prosedur (`selamat=True`).
- CTA otomatis (jangan tulis di `cerita()`): `Follow WanDrone Palembang!`
- Tandai **satu** `*kata kunci*` per kalimat (kotak kuning di caption; otomatis dibuang dari `naskah`).
- **Keluwesan TTS**: tulis tanda baca koma/titik yang jelas sebelum `|`, dan hindari nomor regulasi atau singkatan kaku yang janggal dibaca TTS (mis. pakai *"aturan terbang resmi"* / *"batas seratus dua puluh meter"*).

## Alur Kerja (3 Langkah Simpel)
1. **Buat naskah** → riset singkat, susun `cerita()` mengikuti **Rumus Naskah** di atas (**total video WAJIB ≤ 1 menit 19 detik / 79 dtk** — artinya isi maks. **72 dtk**, ideal **45–70 dtk**, 10–16 langkah, karena intro `2,65 dtk` + outro `3,40 dtk`). Jalankan `python3 adegan.py naskah` & `waktu`, lalu kirim naskah ElevenLabs dalam **1 blok kode** (`Multilingual v2, stability ±0,45, speed 1,05–1,10`). **Tunggu koreksi/OK.**
2. **Buat sheet** → rakit objek dengan `aset_drone.py`, `komponen_halus.py`, dan `kamera_presets.py`, jalankan `python3 adegan.py stills`, cek `sheet.jpg` & `thumbnail_zona_aman.png` sekali, lalu kirim ke pengguna dan minta file VO.
3. **Upload voice → langsung render final** → jalankan `python3 adegan.py render hasil.mp4 --vo vo.mp3` *(otomatis GPU `h264_nvenc`)* + `cek_hasil.py hasil.mp4 --vo vo.mp3`. *(Opsional bila diminta preview cepat: tambahkan `--draft`.)*
   - **Wajib langsung sertakan di pesan akhir (masing-masing dalam 1 blok kode siap *copy–paste*):**
     1. **Caption posting singkat** (hook santai + poin ringkas + panah ➡️ + **tanpa emoticon ekspresi** + CTA persis `Follow WanDrone Palembang!` + 4–6 tagar relevan).
     2. **Komentar tersemat** (≤140 karakter, gunakan *"Mau bahas apa lagi?"* + 3 pilihan topik berikutnya).
     3. **Ringkasan teknis 1 paragraf** (durasi, retensi, encoder, LUFS/peak, korelasi VO).

## Pilihan `tema` Latar Interaktif (bisa diganti per `Langkah`)
`studio` · `siang` · `alam` · `bengkel` · `kota` · `teknologi` · `sungai` · `grid`

## Aturan Wajib (Ringkas)
- **Durasi wajib ≤ 79 dtk (1 mnt 19 dtk):** total video (intro `2,65 dtk` + isi + outro `3,40 dtk`) **tidak boleh lebih dari 1 menit 19 detik** (isi maks. `72 dtk`, ideal `45–70 dtk`).
- **Multi-lokasi & siluet bersih:** ganti `tema` per `Langkah`, minim tumpukan kotak, utamakan `komponen_halus.py` & `aset_drone.py`.
- **Framing & 2 objek:** selang-seling *close-up* (`focus_detail`), *medium* (`orbit_halus`), dan *wide shot* utuh (`drone_follow`, `wide_reveal`) agar seluruh ujung baling-baling masuk frame; pisahkan ruang bila ada 2 objek sekaligus.
- **Standar drone lipat:** 2 sensor depan bulat penuh, `perut_drone` pelindung gimbal, gimbal 1 kamera 3-axis, 4 lampu navigasi denyut lembut (`≤1,5 Hz`), buka depan→belakang, masuk tas sudah terlipat penuh (*twist-fold* `rx=±180°` + bilah & tip rapat), tutup gimbal kubah halus + pengait *snap-latch* luar, remote Smart Controller layar bawah + 2 antena pipih ke atas, `landing_pad` di atas `tanah_rata`, tas menutup penuh.
- **Anti-glitch & bayangan:** pisahkan permukaan bertumpuk ≥`0,015–0,03`, dilarang `bening` pada bidang luas, dilarang `sin(c.T * f)` dengan `f > 3`; bayangan elips tunggal otomatis makin tegas dekat lantai & hilang di `sungai`/`teknologi`/`y >= 1,15`.
- **Karakter orang bergaya Roblox:** setiap kali ada tokoh/pilot/orang di adegan, **wajib gunakan gaya Roblox klasik** lewat helper `buat_orang_roblox(v)` & `pose_orang_roblox(c)` di `aset_drone.py` (kepala silinder membulat, wajah simpel, badan/lengan/kaki kotak membulat bersendi rapi).
- **Baling-baling cepat & gerakan anti-ngeframe:** gunakan `spin_rad=22.0` saat terbang (otomatis mengaktifkan cakram motion-blur dominan & meredam *strobing* bilah padat di `30fps`); latar awan/partikel memakai *subpixel AA* (`shift=4`) dan kamera *Hann-window smoothing* sudah aktif bawaan.
- **Outro bersih WanDrone Palembang:** menyatu ke latar video terakhir yang di-blur, tanpa kotak besar & tanpa teks berulang (`WanDrone Palembang`, IG `@wan.drone.plg`, TikTok `@wan.drone`, tombol `Follow → ✓ Following`).
- Tanpa merek/logo asli; tanpa konfeti/karakter pemandu.
