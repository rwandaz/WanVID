# WanVID (`wanvid1`)

Skill Antigravity untuk membuat video animasi rakit 3D vertikal (`9:16`) berdesain malam navy (`fyp4`), lengkap dengan 2×2 SSAA, encoding GPU `h264_nvenc` (otomatis fallback ke `libx264`), parallax 2D multi-lapis, intro thumbnail, dan outro profil **WanDrone Palembang** (`@wan.drone.plg`).

## Instalasi di Antigravity (Ubuntu / Linux)

1. Pasang dependensi sistem:
   ```bash
   sudo apt update && sudo apt install -y gcc ffmpeg python3-numpy python3-opencv python3-pil
   ```
2. Salin atau symlink folder `wanvid1/` ke direktori skill Antigravity:
   ```bash
   mkdir -p ~/.gemini/config/skills
   cp -r wanvid1 ~/.gemini/config/skills/
   ```
3. Mulai ulang / buka percakapan baru di Antigravity dan panggil `/wanvid1 <topik>`.
