# Memasang `wanvid3` di Claude (Claude.ai & Claude Code)

## A. Claude Code (CLI / Desktop lokal)
Salin folder `wanvid3/` ke direktori skill Claude:

```bash
mkdir -p ~/.claude/skills
cp -r ../wanvid3 ~/.claude/skills/wanvid3
```

Buka sesi baru di Claude Code lalu panggil:
```text
/wanvid3 <topik video>
```

## B. Claude.ai Web / Desktop (Upload Skill ZIP)
1. Buat file `.zip` dari folder `wanvid3/` (tanpa `__pycache__/`):
   ```bash
   cd .. && zip -r wanvid3_claude.zip wanvid3 -x "*/__pycache__/*" "*.pyc"
   ```
2. Buka **Claude.ai → Settings → Capabilities → Skills → Upload skill**.
3. Pilih `wanvid3_claude.zip` → aktifkan skill **`wanvid3`**.
4. Panggil di chat: `pakai skill wanvid3 untuk topik <topik>`.

> File siap upload `wanvid3_claude.zip` tersimpan di folder lokal `claude/` (diabaikan oleh `.gitignore` agar repo GitHub tetap ringan).
