# Referensi API `wanvid3` (Dokumentasi Teks Murni)

> Dokumen referensi API untuk menulis naskah dan teks kode `adegan.py` yang dijalankan lokal. Tidak ada skrip yang dieksekusi di Gemini Web.

## Pustaka Drone & Properti Siap Pakai (`aset_drone`)

- `buat_meja_bengkel(v)` — Alas meja bengkel luas & mat kerja anti-z-fighting.
- `buat_alam_outdoor(v)` — Tanah rata y=0 + bukit & pohon di latar belakang.
- `buat_landing_pad(v)` — Landing pad oktagonal rata di atas tanah_rata tanpa z-fighting.
- `buat_drone_lipat(v, pos=(0, 0.72, 0))` — Drone lipat 1-kamera 3-axis (2 sensor bulat penuh, perut pelindung gimbal, 4 lampu navigasi).
- `buat_tutup_gimbal(v)` — Tutup gimbal kubah melengkung halus (bukan kotak!) + 4 pengait snap-latch luar.
- `buat_smart_controller(v, pos=(0, 0.3, 1.72), rot=(58, 0, 0))` — Remote RC layar menyatu (tanpa merek) + 2 antena pipih mengarah ke atas.
- `buat_tas_drone(v)` — Tas drone penuh yang menutupi 100% seluruh badan drone terlipat.
- `nav_denyut(c, freq=1.2)` — Denyut lembut lampu navigasi (anti-strobo, <=1.5 Hz).
- `pose_drone_lipat(c, k_total=1.0, mode='buka', spin_rad=22.0)` — Urutan mekanisme asli: buka depan->belakang, lipat belakang->depan; baling-baling cepat saat terbang!

## Bentuk Lengkung Halus & Easing (`komponen_halus`)

- `ease_halus(p: float)` — Smoothstep kubik 0..1 (tenang di awal & akhir, tanpa hentakan).
- `ease_out_kubik(p: float)`
- `ease_back_halus(p: float, s: float=1.25)`
- `bodi_aerodinamis(sx=0.95, sy=0.38, sz=1.55, seg=28)` — Badan drone/kendaraan aerodinamis halus (bukan balok) dari profil bubut elipsoidal.
- `lengan_taper(panjang=1.25, r_pangkal=0.095, r_ujung=0.062, seg=20)` — Lengan silinder meruncing halus (sepanjang sumbu X).
- `blower_pir(skala=1.0, seg=28)` — Bola air blower karet berbentuk pir organik (lebih realistis dari kapsul).
- `kain_lembut(sx=0.62, sz=0.5, tinggi_lipat=0.045, nx=14, nz=12)` — Kain microfiber tipis dengan lipatan gelombang lembut.
- `tas_empuk(sx=2.3, sy=0.72, sz=1.65)` — Casing tas drone dengan sudut membulat lembut (bukan balok tajam).
- `bukit_kecil(r=1.8, h=0.55, seg=24)` — Gundukan tanah/rumput halus untuk adegan outdoor alam.
- `pohon_halus(tinggi=2.2, r_tajuk=0.68, seg=20)` — Pohon outdoor sederhana (batang silinder + tajuk bertingkat lembut).
- `gedung_kota(w=1.2, d=1.2, h=3.2)` — Siluet gedung bertingkat ringan untuk latar kota/pemetaan.

## Mesin Utama (`rakit`)

- `hexc(h)`
- `rot_m(rx=0, ry=0, rz=0)`
- `mat4(pos=(0, 0, 0), rot=(0, 0, 0), scale=1.0)`
- `ease(p)`
- `ease_out(p)`
- `ease_back(p, s=1.7)`
- `lerp(a, b, p)`
- `clamp01(x)`
- **class `Mesh`** — Segitiga terpisah: P (m,3,3) posisi, N (m,3,3) normal, UV (m,3,2) koordinat tekstur (dipakai shader air).
  - `__init__(self, P, N, UV=None)`
  - `.tf(self, M)`
  - `.geser(self, x=0, y=0, z=0)`
  - `.putar(self, rx=0, ry=0, rz=0)`
  - `.skala(self, sx, sy=None, sz=None)`
- `gabung(*ms)`
- `_quad(P, N, a, b, c, d, na, nb, nc, nd)`
- `kotak(sx, sy, sz)` — Balok berpusat di titik asal.
- `kotak_halus(sx, sy, sz, r=None)` — Balok bersudut bevel halus (mengurangi kesan mengotak & menangkap kilap tepi).
- `kapsul(r, h, seg=24)` — Silinder berujung membulat (kapsul) sepanjang sumbu Y.
- `bubut(profil, seg=32, halus=False, tutup=True)` — Benda putar (lathe) mengelilingi sumbu Y. profil = [(r, y), ...] dari bawah ke atas.
- `silinder(r, h, seg=32)`
- `kerucut(r, h, seg=32)`
- `bola(r, seg=28)`
- `cincin(r_luar_fn, r_dalam, h, seg=96)` — Pelat/ring diekstrusi sepanjang Y (berpusat). r_luar_fn: angka atau fungsi(theta)->r. Untuk roda gigi, ring, cakram.
- `roda_gigi(r, gigi=16, h=0.15, lubang=0.1, tinggi=None)`
- `sapuan(jalur, r=0.05, seg=14, tutup=True, rapat=1.0)` — Tabung mengikuti jalur 3D (kabel, pipa bengkok, benang, kawat, aliran air).
- `heliks(r, tinggi, putaran, n_per=24)`
- `busur_jalur(r, a0, a1, n=40, y=0)`
- `torus(R, r, seg=48, seg2=12)`
- `bezier(p0, p1, p2, p3, n=30)`
- `baut(r=0.045, h=0.04)` — Kepala baut segi enam + ring, menghadap +Y.
- `lingkar_baut(R, n, r=0.045, h=0.04, sudut0=0)` — n baut melingkar berjari-jari R di bidang XZ, menghadap +Y (putar mesh sesuai bidang tujuan).
- `flens(r_luar, r_dalam, tebal, n_baut=6, r_baut=None)` — Flens (piringan sambungan) sumbu Y dengan baut di permukaan atas.
- `sirip_aksial(R, panjang, n=24, tinggi=0.06, tebal=0.035, lewati=())` — Sirip pendingin memanjang di sekeliling silinder bersumbu Y.
- `pelat_nama(w, h, baris=3)` — Pelat nama logam tipis dengan garis-garis 'tulisan' timbul (menghadap +Z).
- `rumah_silinder(r, h, flens_a=True, flens_b=True, sirip=8, baut=6)` — Rumah silinder detail siap pakai (flens, baut, & sirip pendingin) dalam 1 panggilan.
- `sudu_lembar(r0, r1, lengkung, tinggi, n=14, tebal=0.02)` — Satu sudu melengkung berupa lembaran (bukan pipa), sumbu putar Y.
- `saring_bangun(m0, m, cara, q)` — Ambil sebagian segitiga sesuai progres pembentukan q (0..1). m0 = mesh lokal (untuk urutan), m = mesh dunia.
- **class `Bagian`**
  - `__init__(self, nama, mesh, warna, pos=(0, 0, 0), rot=(0, 0, 0), skala=1.0, induk=None, kilap=0.0, bening=0.0, air=None)`
- **class `Kam`** — Kamera orbit. Tiap nilai boleh tuple (awal, akhir) untuk gerak dalam satu langkah.
  - `__init__(self, target=(0, 0.6, 0), yaw=-30, pitch=18, jarak=6.0, fov=30)`
  - `.at(self, p)`
- **class `Langkah`** — Satu langkah cerita. teks: frasa dipisah '|'  (tiap frasa = satu caption).
  - `__init__(self, teks, kam=None, baru=(), label=None, sorot=(), tampil=None, sembunyi=(), gerak=None, masuk='atas', selamat=False, lantai_emas=False, sfx=None, dengung=False, bangun='auto', lama_bangun=1.4, fokus=None, zoom=1.0, sendiri=0, muncul=None, outro=False, tema=None)`
- **class `Ctx`**
  - `__init__(self, vid, li, p, t, T, dur)`
  - `.pose(self, nama, pos=None, rot=None, skala=None, tetap=False)` — Ubah pose bagian di frame ini. tetap=True: pose akhir langkah dibawa ke langkah berikutnya.
  - `.antar(self, a, b, p0=0.0, p1=1.0, fn=ease)` — Nilai a->b antara progres p0..p1 langkah ini.
  - `.sorot(self, *nama)`
  - `.warna(self, nama, warna)` — Ganti warna bagian di frame ini (mis. bohlam menyala, kumparan panas).
  - `.label(self, nama, teks, bar=EMAS, off=(0, 0, 0))`
  - `.tembus(self, *nama, kadar=0.8)` — Mode x-ray: bagian jadi tembus pandang (kaca/hantu) dengan garis tepi terang, isinya terlihat.
  - `.alir(self, jalur, warna='air', n=40, laju=0.55, ukuran=3, seed=2)` — Partikel yang mengalir di sepanjang jalur 3D (air di dalam pipa/casing, arus listrik di kabel).
  - `.angin(self, asal, arah, n=30, laju=1.3, sebar=0.25, umur=0.9, panjang=0.18, warna=(200, 235, 250), seed=5)` — Garis-garis angin/aliran udara yang melesat (seperti udara keluar dari kipas di referensi).
  - `.tanda_putar(self, pusat, r, sumbu=(0, 1, 0), cepat=1.0)` — Dua busur emas putus-putus mengitari benda yang berputar (penanda gerak seperti di referensi).
  - `.semprot(self, asal, arah, warna='air', n=40, laju=1.3, sebar=0.3, umur=1.2, ukuran=2, grav=-3.0, seed=1)`
  - `.busur(self, pusat, r, sumbu=(0, 1, 0), a0=0, a1=360, warna=EMAS, putus=True, tebal=2, putar=0.0)`
  - `.kilau(self, pos, ukuran=7, fase=0.0)`
  - `.garis(self, p0, p1, warna=(255, 255, 255), tebal=1)`
  - `.gelombang_panas(self, pos, n=3, lebar=0.5)`
- **class `Video`**
  - `__init__(self, judul, tema='studio', bahasa='id', warna_latar=None)`
  - `.tambah(self, nama, mesh, warna, **kw)`
  - `.cerita(self, *langkah)`
  - `.cps_frasa(self, li, fi)` — Kecepatan ketik caption frasa ini: selesai diketik dalam ±60% waktu frasa (min 24 huruf/dtk).
  - `.suku_kata(s)`
  - `.susun_waktu(self, vo=None, laju=None)` — Hitung waktu mulai tiap frasa. Dengan VO: diselaraskan ke jeda suara; tanpa VO: dari jumlah suku kata.
  - `._langkah_di(self, t)`
  - `._caption_di(self, t)`
  - `.keadaan(self, t)`
  - `.dunia(self, nama, pose, anim_baru, _memo=None)`
- `durasi(f)`
- `deteksi_ucapan(f, db=-35, jeda=0.22)`
- `_font(nama, size)`
- **class `Perender`**
  - `__init__(self, vid)`
  - `._ambil_tema(self, nama)` — Cache latar statis, properti & cahaya parallax untuk tiap tema (hemat CPU).
  - `._tema_aktif(self, li)` — Cari tema aktif di langkah `li` (mewarisi tema langkah sebelumnya bila None).
  - `._kam_param(self, t)` — Parameter kamera mentah (target, yaw, pitch, jarak, fov) pada waktu t, tanpa transisi.
  - `._kotak_fokus(self, fk, st)` — Pusat & ukuran benda yang difokus (gabungan kotak batas di dunia).
  - `._titik_ganti(self, t)` — Waktu ganti frasa/langkah terakhir sebelum t (awal transisi).
  - `.kamera(self, st)` — Kamera kontinu & bebas lompat (pure-function smoothing window + shortest-arc yaw).
  - `.proyeksi(self, VP, pts)`
  - `.frame(self, t)`
  - `._air(self, lay, an, zb, airp, t)` — Air bergaya pixel-art seperti referensi: tubuh biru bening (tengah lebih tembus, tepi lebih terang),
  - `._panggung_orbit(self, lay, VP, st, tema=None)` — Panggung 3D luas & membumi: cincin konsentris lebar + garis radial tipis sesuai tema.
  - `._grid(self, lay, VP, st)`
  - `._efek(self, lay, ef, VP, zb, st)`
  - `._konfeti(self, lay, tl, VP, st)`
  - `._chip_sprite(self, teks, bar)`
  - `._label(self, im, anc, teks, bar, tl)`
  - `._tata_caption(self, L)`
  - `._caption(self, im, st, t)`
  - `._gambar_cahaya_parallax(self, bg, t, px=0.0, py=0.0)` — Sinar diagonal halus (pudar ke bawah) + orb bokeh multi-kedalaman mengikuti gerak kamera.
  - `._gambar_bintang(self, bg, t, px=0.0, py=0.0)`
  - `._gambar_awan(self, bg, t, px=0.0, py=0.0)` — Awan siang multi-lapis dengan parallax 2D dan gerak hanyut halus (tanpa kedip).
  - `._render_bg_tema(self, tema, M_bg, t, px, py, st=None)`
  - `._gambar_latar_interaktif(self, bg, t, px=0.0, py=0.0, st=None, tema=None, prop=None, cahaya=None)` — Latar interaktif sesuai tema objek + reaksi halus terhadap tahap cerita (tanpa kedip).
- `teks_kunci(s)` — 'kamu sudah membuat *stator*' -> ('kamu sudah membuat stator', ks, ke) — satu kata kunci kuning.
- `bungkus(teks, f, maxw=624)` — Bungkus kata ke beberapa baris (indeks huruf tetap: baris dipisah satu spasi).
- `line_pitch(font, extra=10)`
- `draw_highlight_line(L, x, y, line, ks, ke, font, color=CREAM, kcol=DEEP, box=YEL, n=None, padx=7, pady=5)` — Satu baris caption fyp4: kotak kuning menutup sampai bawah ekor huruf (g y p j q).
- `buat_awan(n=8, seed=17)`
- `buat_prop_latar(tema, seed=23)`
- `buat_cahaya_parallax(tema, seed=31)` — Parameter berkas sinar & bokeh parallax sesuai tema objek.
- `buat_bintang(n=85, seed=11)`
- `tekstur_kertas(seed=4)`
- `latar(tema, warna=None)` — Latar malam navy fyp4 atau tema interaktif sesuai objek cerita.
- **class `Bingkai`** — Frame waktu FILE: intro thumbnail (0..INTRO) -> isi video -> outro follow di atas frame blur.
  - `__init__(self, vid, kerja='.', buat_thumb=True)`
  - `.frame(self, tf)`
- `kontak(vid, waktu, keluar='sheet.jpg', kolom=4, waktu_file=False)` — Contact sheet. waktu = detik isi video (tanpa intro) kecuali waktu_file=True.
- `_pilih_encoder_video()` — Pilih encoder GPU NVIDIA (h264_nvenc) bila berfungsi di ffmpeg; fallback ke libx264.
- `_render_potong(vid, a, b_, keluar, enc=None)`
- `render(vid, keluar, backsound=None, proses=None)` — Render gambar dibagi ke beberapa proses (default = jumlah CPU, maks 4), lalu disambung & diberi audio.
- `campur_audio(vid, b, video, keluar, backsound=None)` — Audio fyp4: bus SFX 30% + ketikan 0,30 + VO (mulai di INTRO) + backsound 28% fade out 3 dtk -> -15 LUFS.
- `naskah_vo(vid)` — Naskah untuk ElevenLabs: satu kalimat per baris (frasa digabung, tanda * dibuang).
- `percepat_vo(vo, tempo, keluar=None)` — Percepat VO tanpa mengubah nada (atempo). Nama keluaran mengikuti nama VO supaya tidak tertukar.
- `utama(vid, argv=None)` — CLI: python adegan.py naskah | waktu | stills [t1,t2,..] | render hasil.mp4

## Outro WanDrone Palembang (`outro_wandrone`)

- `_cl(x, a=0.0, b=1.0)`
- `_e_io(x)`
- `_e_out(x)`
- `_e_back(x)`
- `_fade(img: Image.Image, k: float)`
- `_paste_scaled(dst: Image.Image, src: Image.Image, cx: float, cy: float, sc: float, alpha: float=1.0)`
- `_load_avatar(path: str | None)`
- `_make_avatar_ring(av: Image.Image, size: int=172)`
- `_icon_instagram(size: int=44)`
- `_icon_tiktok(size: int=44)`
- `_make_pill(icon: Image.Image, label: str, handle: str, width: int=460, height: int=76)`
- `_make_btn(following: bool, w: int=246, h: int=66)`
- `_make_cursor()`
- **class `OutroWanDrone`** — Outro bersih menyatu ke latar video (tanpa shape kartu besar & tanpa teks duplikat).
  - `__init__(self, profil=None, W: int=720, H: int=1280)`
  - `._backdrop(self, base: Image.Image, tl: float)`
  - `.frame(self, base_rgb, tl: float)`

## Pilihan `tema` Latar Interaktif (bisa diganti per `Langkah`)
- `studio`, `siang`, `alam`, `bengkel`, `kota`, `teknologi`, `sungai`, `grid`

## Palet Warna `PAL`
- `tembaga`, `emas`, `kuningan`, `baja`, `besi`, `biru_mesin`, `biru`, `merah`, `hijau`, `hijau_tua`, `krem`, `hitam`, `putih`, `air`, `kayu`, `oranye`, `kaca`, `ungu`
