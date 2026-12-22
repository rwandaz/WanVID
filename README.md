# WanVID

Kumpulan skill **Antigravity** dan **Claude** untuk membuat video animasi rakit 3D vertikal (`9:16`) **WanDrone Palembang** — lengkap dengan SSAA 2×2, encoding GPU `h264_nvenc` (otomatis fallback `libx264`), intro thumbnail `2,65 dtk`, dan outro bersih **WanDrone Palembang** (`@wan.drone.plg` / `@wan.drone`).

## Struktur Repository

```text
WanVID/
├── wanvid1/          # Skill Antigravity v1 (desain malam navy fyp4)
├── wanvid2/          # Skill Antigravity v2 (versi hemat token + template & validator)
├── wanvid3/          # Skill Antigravity v3 (terbaru: multi-lokasi, cahaya parallax,
│   ├── SKILL.md      #   bentuk lengkung halus, aset_drone.py, kamera kontinu, outro bersih)
│   ├── scripts/
│   ├── assets/
│   └── references/
├── claude/           # Panduan pemasangan untuk Claude.ai & Claude Code
├── .gitignore        # Memblokir VIDEO/, VOICE/, *.zip, output, render & file sementara
└── README.md
```

## Instalasi di Antigravity (Ubuntu / Linux)

1. Pasang dependensi sistem:
   ```bash
   sudo apt update && sudo apt install -y gcc ffmpeg python3-numpy python3-opencv python3-pil
   ```
2. Salin skill ke direktori skill Antigravity:
   ```bash
   mkdir -p ~/.gemini/config/skills
   cp -r wanvid3 ~/.gemini/config/skills/
   ```
3. Buka percakapan baru di Antigravity lalu panggil `/wanvid3 <topik>`.

## Instalasi di Claude
Lihat panduan di [`claude/README_CLAUDE.md`](claude/README_CLAUDE.md).

> **Catatan:** Repo ini hanya menyimpan skill dan aset pendukung skill. Folder hasil produksi (`VIDEO/`, `VOICE/`, file `.mp4`/`.wav`, dan arsip `.zip`) otomatis diabaikan oleh `.gitignore`.
