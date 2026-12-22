# WanVID

Kumpulan skill **Antigravity** dan **Claude** untuk membuat video animasi rakit 3D vertikal (`9:16`) **WanDrone Palembang** — lengkap dengan SSAA 2×2, encoding GPU `h264_nvenc` (otomatis fallback `libx264`), intro thumbnail `2,65 dtk`, dan outro bersih **WanDrone Palembang** (`@wan.drone.plg` / `@wan.drone`).

## Struktur Repository

```text
WanVID/
├── wanvid1/          # v1: desain malam navy fyp4
├── wanvid2/          # v2: hemat token + template & validator
├── wanvid3/          # v3: multi-lokasi, cahaya parallax, komponen halus, aset_drone.py
├── wanvid4/          # v4 (terbaru): + kamera_presets.py, cakram motion-blur rotor, mode --draft
├── claude/           # Panduan pemasangan untuk Claude.ai & Claude Code
├── .gitignore        # Memblokir VIDEO/, VOICE/, *.zip, output, render & file sementara
└── README.md
```

## Instalasi di Antigravity (Ubuntu / Linux)

```bash
sudo apt update && sudo apt install -y gcc ffmpeg python3-numpy python3-opencv python3-pil
mkdir -p ~/.gemini/config/skills
cp -r wanvid4 ~/.gemini/config/skills/
```

Buka percakapan baru di Antigravity lalu panggil `/wanvid4 <topik>`.

## Instalasi di Claude
Lihat panduan di [`claude/README_CLAUDE.md`](claude/README_CLAUDE.md).

> **Catatan:** Repo ini hanya menyimpan skill dan aset pendukung skill. Folder hasil produksi (`VIDEO/`, `VOICE/`, file `.mp4`/`.wav`, dan arsip `.zip`) otomatis diabaikan oleh `.gitignore`.
