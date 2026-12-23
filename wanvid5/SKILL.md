---
name: wanvid5
description: "wanvid5 = 100% berbasis wanvid4 (adegan.py, rakit.py, aset_drone.py, komponen_halus.py, buat_orang_roblox + KONTEKS_PAKAIAN, caption kiri-atas Poppins fyp4 diketik, intro thumbnail 2,65 dtk, sheet 4-kolom kontak(), audio fyp4, outro asli WanDrone Palembang, & CTA wajib), diperluas dengan skala dunia lanskap luas ala wanvid-story1 dan mesin 3D PBR (three-point lighting, shadow 2048x2048, PMREMGenerator, tekstur map+bumpMap+roughnessMap, terrainHeight tunggal, InstancedMesh rumput, & shader radial motion-blur)."
---

# wanvid5

Folder skill: `~/.gemini/config/skills/wanvid5/` (berbasis penuh `~/.gemini/config/skills/wanvid4/`).

> **Prinsip Wajib `wanvid5`:**
> 1. **100% aturan, alur, naskah, karakter, caption, sheet, intro/outro, & audio mengikuti `wanvid4`.** JANGAN mengambil alur 6 babak, gaya caption, watermark bergerak, maupun audio `docu_drone` dari `wanvid-story1`.
> 2. **DILARANG menurunkan detail objek dengan primitive kasar di JS** (`BoxGeometry` perahu/rumah, `Cylinder+Dodecahedron` pohon, atau kapsul karakter). Semua objek (perahu, pohon, rumah, properti, & `buat_orang_roblox`) **WAJIB memakai detail `wanvid4`** (`komponen_halus.py`, `aset_drone.py`, `rakit.py`). Jika merender dengan Three.js PBR, **ekspor mesh `wanvid4` ke `.obj`/`.glb`** lalu beri material PBR — bukan menggambar ulang versi sederhana.
> 3. **Skala dunia luas ala `wanvid-story1`:** untuk topik wilayah/alam/budaya, **jangan buat 1 kotak diorama kecil**. Bangun lanskap berlapis sampai horizon (multi-petak sawah/lahan, sungai berkelok, perkampungan/Rumah Limas, deretan `pohon_halus` berjarak celah cakrawala terbuka, bukit jauh berkabut, perahu lebih dari satu, burung terbang).

---

## Alur (3 Langkah — 100% Persis `wanvid4`, Langsung Eksekusi)

1. **Buat naskah** → ikuti rumus `wanvid4`, cek `naskah` & `waktu`, kirim persis naskah dalam **1 blok kode** (`Multilingual v2, stability ±0,45, speed 1,05–1,10`) — **baris terakhir WAJIB `Follow WanDrone Palembang!`**. Tunggu `OK`.
2. **Buat sheet** → tampilkan **seluruh langkah + intro + outro** dalam **`sheet.jpg` 4 kolom edge-to-edge persis `kontak()` `wanvid4`** (`scripts/make_sheet.py`) & `thumbnail_zona_aman.png` (`wanvid4/scripts/thumb_fyp4.py`). Periksa visual, kirim tautan & minta VO.
3. **Upload voice → render** → sinkronkan ke `vo.mp3`, render MP4 `9:16` (`1080×1920`, `30 fps`, H.264/AAC, opsional `--draft` 15fps) dengan **audio khas `wanvid4`** (`backsound_edukasi.mp3` 28%, SFX 30%, ketikan terpisah puncak 0,30, riser pembuka), cek dengan `cek_hasil.py` → buat `hasil_sheet_final.jpg`. Langsung kirim:
   - tautan MP4 + `hasil_sheet_final.jpg`
   - **caption singkat + 4–6 tagar** (1 blok kode, panah ➡️, tanpa emoticon ekspresi, CTA persis `Follow WanDrone Palembang!`)
   - **komentar tersemat** (1 blok kode, ≤140 karakter, *"Mau bahas apa lagi?"* + 3 pilihan)
   - ringkasan teknis 1 paragraf.

---

## Standar Visual & Pipeline `wanvid5`

- **Rumus naskah (`wanvid4`):** orang kedua (`kamu`), frasa 2–4 kata dipisah `|`, **1** `*kata kunci*` per kalimat, `Kalau kamu... → Tapi... → Jadi.../Yuk... → Itulah... → Selamat! Kamu baru saja...`, durasi isi **≥40 dtk** (+`2,65 dtk` intro + `3,40 dtk` outro), CTA wajib **`Follow WanDrone Palembang!`**.
- **Gaya tulisan (`fyp4`/`wanvid4`):** rata kiri atas, **Poppins Bold**, teks krem `#F3ECDD` + bayangan navy `#0D1430`, 1 kotak kata kunci `#FCD563` teks navy `#0D1430`, label/chip pil krem `#F3ECDD` ber-outline `#0D1430` + titik kuning `#FCD563`.
- **Gaya karakter (`buat_orang_roblox` `wanvid4`):** kepala bulat halus, mata gelap berkilau (`kilau` putih), alis miring sesuai ekspresi (`senang`/`fokus`/`kaget`/`bangga`/`serius`), mulut koral lembut, lengan satu-kesatuan mulus dengan tangan bulat, 11 preset **`KONTEKS_PAKAIAN`**. **WAJIB** selalu sesuaikan `gaya_baju`, `gaya_topi`, bawahan, **dan palet warna pakaian** karakter dengan **suasana lingkungan, judul, dan latar budaya naskah**:
  - **Sawah / kebun / rawa / desa:** **DILARANG** terlihat seperti pakaian kantor/jas/kemeja formal atau sepatu hitam mengilap. Wajib pakaian kerja lapangan santai (mis. `gaya_baju="kaos"` atau `"petani"` warna bumi/khaki/biru pudar/hijau daun, celana kerja cokelat tanah atau `sarung`, `caping` anyaman bambu, alas kaki kerja netral).
  - **Sungai / pesisir:** `nelayan` santai (`kaos`/`kemeja` lengan santai biru laut + celana gelap/sarung + `caping`).
  - **Adat / sejarah:** `baju_adat` + `tanjak` / `hijab`.
  - **Bengkel / teknis / kota:** barulah `teknisi`/`pilot`/`resmi` sesuai cerita.
  Saat drone ada dan `spinRad > 0`, orang **wajib berada jauh** dari drone.
- **Relevansi properti & logika air/perahu (WAJIB):**
  - **Jangan** menambahkan drone, `landing_pad`, atau tas drone bila naskah tidak membahas drone.
  - Perahu tradisional wajib memakai **1 lambung *loft* parametrik mulus** (`mesh_lambung_perahu`, sisi cekung melebar, haluan/buritan melengkung naik halus — **bukan** kotak sambungan atau ujung `bubut` bulat), lengkap gading/bangku, dayung berdaun *bubut*, `bubu`, lentera haluan, dan atap `kajang` melengkung (`mesh_atap_kajang`).
  - Perahu **hanya tampil di atas air** (sembunyikan saat kemarau/air surut; sembunyikan petak kering saat adegan banjir/danau agar air biru solid + riak buih + teratai tampil utuh).
- **Anti-mengambang / Wajib Bertumpu pada Medium (WAJIB):**
  - **Setiap objek wajib menempel/tenggelam tipis di mediumnya** (nol celah, tidak pernah tampak terbang):
    - **Rumah panggung / tiang / dermaga:** tiang diperpanjang menembus ke dalam tanah/air (`y_bawah <= -0.25`) agar kokoh saat kering maupun banjir.
    - **Pohon & bukit:** pangkal batang `pohon_halus` dan alas `bukit_kecil` ditanam sedikit di bawah permukaan tanah (`y <= -0.04`).
    - **Orang / karakter:** di sawah berdiri tepat di atas pematang (`y = puncak_pematang`), di perahu berdiri di lantai perahu (`y_kaki = dasar_perahu`), di `grid` berdiri di `y = 0.0`.
    - **Perahu:** lunas/lambung bawah tercelup tipis di dalam permukaan air (`y_perahu = y_permukaan_air - 0.05`) — **selalu memiliki medium air nyata di bawahnya**.
    - **Tanaman / padi:** pangkal rumpun tertanam masuk ke lumpur sawah.
    - **Anti-clipping & tanpa garis grid di tanah/air (`raster.c`):** bangun bidang tanah & air luas sebagai **1 `Mesh` ter-subdivisi mulus** (mis. `12×12` quad dengan normal seragam `(0,1,0)`), **jangan** 1 kotak raksasa (ter-clip sehingga langit/awan tembus) dan **jangan** banyak `kotak_halus` terpisah (memunculkan garis outline/grid di atas tanah & air).
- **Outro asli (`outro_wandrone.py` `wanvid4`):** `avatar.jpg` WanDrone di dalam cincin gradien kuning–magenta–cyan, judul `WanDrone Palembang`, badge vektor **IG `@wan.drone.plg`** & **TikTok `@wan.drone`**, tombol **Follow mint `#52F2C6` → Following** + kursor klik (pastikan tanda centang tidak menumpuk huruf `F`).
- **Sheet (`kontak()` `wanvid4`):** grid **4 kolom edge-to-edge** bersih tanpa header/border/bar label bawah, mencakup **semua langkah + intro + outro**.
- **Mesin 3D PBR (`scripts/scene_core.js`, `textures_pbr.js`, `kamera_presets.js`):** `ACESFilmicToneMapping`, *three-point lighting* + shadow `2048×2048` (`bias: -0.00055`, `normalBias: 0.06`), `PMREMGenerator`, tekstur PBR prosedural (`map + bumpMap + roughnessMap`: `carbonFiber`, `brushedMetal`, `woodPlank`, `fabric`, `rubber`, `ground`, `waterRipple`, `wovenBamboo`, `roofTile`, `mudSawah`, plus *contact shadow*), 8 `tema` `wanvid4` (wajib 1–2 adegan `tema="grid"`), `terrainHeight(x, z)` tunggal, `InstancedMesh` rumput, kabut radial `THREE.Sprite`, dan shader radial *motion-blur* baling-baling (`spinRad=22.0`).
- **Kamera & anti-glitch (`wanvid4`):** preset `orbit_halus`, `dolly_in`, `drone_follow`, `wide_reveal`, `focus_detail` + filter **Hann-window (`N=13`, `0.85 dtk`)**, deterministik murni terhadap `t` (dilarang `Math.random()` / `Date.now()`), tanpa merek asli, tanpa konfeti/karakter pemandu.
