# Memasang `wanvid4` (atau `wanvid3`) di Claude

## A. Claude Code (CLI / Desktop lokal)
```bash
mkdir -p ~/.claude/skills
cp -r ../wanvid4 ~/.claude/skills/wanvid4
```
Buka sesi baru di Claude Code lalu panggil `/wanvid4 <topik video>`.

## B. Claude.ai Web / Desktop (Upload Skill ZIP)
1. Upload file arsip lokal `claude/wanvid4_claude.zip` (atau `claude/wanvid3_claude.zip`).
2. Buka **Claude.ai → Settings → Capabilities → Skills → Upload skill**.
3. Aktifkan toggle **`wanvid4`**, lalu panggil di chat: `pakai skill wanvid4 untuk topik <topik>`.

> File `.zip` disimpan lokal di `claude/` (diabaikan oleh `.gitignore` agar repo GitHub tetap ringan).
