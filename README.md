# WanVID

Kumpulan skill **Antigravity** dan paket **Gemini Web (Gem)** untuk membuat video animasi rakit 3D vertikal (`9:16`) **WanDrone Palembang** — lengkap dengan SSAA 2×2, encoding GPU `h264_nvenc` (otomatis fallback `libx264`), intro thumbnail `2,65 dtk`, dan outro khas **WanDrone Palembang** (`@wan.drone.plg` / `@wan.drone`).

## Struktur Repository

```text
WanVID/
├── wanvid1/                  # Skill Antigravity v1 (desain malam navy fyp4)
├── wanvid2/                  # Skill Antigravity v2 (versi hemat token + template & validator)
├── wanvid3/                  # Skill Antigravity v3 (terbaru: multi-lokasi, cahaya parallax,
│   ├── SKILL.md              #   bentuk lengkung halus, outro bersih WanDrone Palembang)
│   ├── scripts/              #   mesin 3D, template, komponen halus, outro, validator
│   ├── assets/               #   font Poppins, backsound, SFX, logo avatar
│   └── references/           #   detail desain & contoh lama
├── gemini-web/
│   └── wanvid3/              # Paket siap upload untuk Gemini Web (Gem)
│       ├── README_PASANG.txt
│       ├── INSTRUCTIONS_PASTE_KE_GEM.md
│       ├── knowledge/        #   Opsi terpisah: tepat 10 file (batas maksimal Gem)
│       └── bundles/          #   Opsi 1 file bundle (ringkas & 1:1 penuh)
├── .gitignore                # Memblokir folder VIDEO/, VOICE/, output, render & file sementara
└── README.md
```

## Instalasi di Antigravity (Ubuntu / Linux)

1. Pasang dependensi sistem:
   ```bash
   sudo apt update && sudo apt install -y gcc ffmpeg python3-numpy python3-opencv python3-pil
   ```
2. Salin skill yang diinginkan ke direktori skill Antigravity:
   ```bash
   mkdir -p ~/.gemini/config/skills
   cp -r wanvid3 ~/.gemini/config/skills/
   ```
3. Buka percakapan baru di Antigravity lalu panggil `/wanvid3 <topik>`.

## Pemasangan di Gemini Web (Gem)

1. Buka **https://gemini.google.com → Explore Gems → + New Gem**, beri nama **`wanvid3`**.
2. Salin isi [`gemini-web/wanvid3/INSTRUCTIONS_PASTE_KE_GEM.md`](gemini-web/wanvid3/INSTRUCTIONS_PASTE_KE_GEM.md) ke kolom **Instructions**.
3. Pada kolom **Knowledge**, pilih salah satu:
   - **Upload terpisah (10 file):** semua file di dalam `gemini-web/wanvid3/knowledge/`
   - **Upload 1 file (1:1 lengkap):** `gemini-web/wanvid3/bundles/WANVID3_GEMINI_FULL_REF.md`
4. Klik **Save**.

> **Catatan:** Repo ini hanya menyimpan skill dan aset pendukung skill. Folder hasil produksi (`VIDEO/`, `VOICE/`, file `.mp4`/`.wav`, dan pratinjau sementara) otomatis diabaikan oleh `.gitignore`.
