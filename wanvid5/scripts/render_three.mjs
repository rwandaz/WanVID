#!/usr/bin/env node
/**
 * render_three.mjs — Mesin render 3D Three.js WebGL PBR untuk wanvid5.
 * Mengikuti format sheet & pipeline wanvid4 secara penuh:
 *   - --stills: 1 frame per langkah (dari window.__STILL_TIMES / --times / --steps)
 *               disusun grid 4 kolom, ukuran tile 240x427 (persis kontak() wanvid4)
 *   - --draft : preview cepat 15fps -> draft.mp4 (GPU h264_nvenc)
 *   - --out   : render penuh 30fps -> hasil.mp4 (+ opsional --vo vo.mp3)
 *   - --raw-dir DIR: ekspor frame PNG/JPG murni (untuk di-composite Bingkai wanvid4:
 *                    intro thumbnail 2,65 dtk, caption ketik, SFX, outro WanDrone Palembang)
 */
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { spawn, execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium } = require("/run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/SKILL AI/WanVID/skill github/explainer-video/node_modules/playwright-core");

const SKILL_DIR = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const THREE_DIR = "/run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/AGE OF PALEMBANG/tools/three_assets/node_modules/three";

const args = process.argv.slice(2);
const flag = (k) => args.includes(k);
const opt = (k, d) => {
  const i = args.indexOf(k);
  return i >= 0 && args[i + 1] ? args[i + 1] : d;
};

const isStills = flag("--stills");
const isDraft = flag("--draft");
const SCENE_ARG = opt("--scene", "");
const SCENE_PATH = SCENE_ARG ? path.resolve(process.cwd(), SCENE_ARG) : path.join(SKILL_DIR, "templates", "scene_template.html");
const PROJ = path.dirname(SCENE_PATH);
const SCENE_FILE = path.basename(SCENE_PATH);
const W = parseInt(opt("--w", "720"), 10);
const H = parseInt(opt("--h", "1280"), 10);
const FPS = isDraft ? 15 : parseInt(opt("--fps", "30"), 10);
const DUR = parseFloat(opt("--dur", "48.0"));
const COLS = parseInt(opt("--cols", "4"), 10);
const OUT = path.resolve(PROJ, opt("--out", isDraft ? "draft.mp4" : "hasil.mp4"));
const VO = opt("--vo", "");
const RAW_DIR = opt("--raw-dir", "");
const TIMES_ARG = opt("--times", "");
const STEPS_ARG = opt("--steps", "");

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
};

const server = http.createServer((req, res) => {
  const urlPath = (req.url || "/").split("?")[0];
  let filePath;
  if (urlPath.startsWith("/three/")) {
    filePath = path.join(THREE_DIR, urlPath.slice("/three/".length));
  } else if (urlPath.startsWith("/wanvid5/")) {
    filePath = path.join(SKILL_DIR, urlPath.slice("/wanvid5/".length));
  } else {
    filePath = path.join(PROJ, urlPath === "/" ? SCENE_FILE : urlPath);
  }
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    res.writeHead(404);
    res.end("Not found: " + urlPath);
    return;
  }
  const ext = path.extname(filePath);
  if (filePath === SCENE_PATH && ext === ".html") {
    // Saat dirender lokal oleh render_three.mjs, otomatis alihkan CDN three -> /three/ lokal (offline)
    let html = fs.readFileSync(filePath, "utf8");
    html = html.replace(
      /https?:\/\/(?:cdn\.jsdelivr\.net\/npm|unpkg\.com|esm\.sh)\/three(?:@[^/"]+)?\/build\/three\.module\.js/g,
      "/three/build/three.module.js"
    );
    res.writeHead(200, { "Content-Type": MIME[ext] });
    res.end(html);
    return;
  }
  res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
  fs.createReadStream(filePath).pipe(res);
});

await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
const { port } = server.address();

const browser = await chromium.launch({
  executablePath: "/snap/bin/chromium",
  headless: true,
  args: [
    "--no-sandbox",
    "--disable-gpu-sandbox",
    "--use-gl=angle",
    "--use-angle=swiftshader",
    "--enable-unsafe-swiftshader",
    "--ignore-gpu-blocklist",
  ],
});

try {
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const url = `http://127.0.0.1:${port}/${SCENE_FILE}?w=${W}&h=${H}&dur=${DUR}`;
  await page.goto(url, { waitUntil: "domcontentloaded" });
  await page.waitForFunction(() => window.__READY === true, { timeout: 20000 });

  if (isStills) {
    // Validasi logika & anti-tembus otomatis (bila scene menyediakan window.__VALIDATE)
    const issues = await page.evaluate(() => {
      if (typeof window.__VALIDATE === "function") return window.__VALIDATE();
      return null;
    });
    if (Array.isArray(issues)) {
      if (issues.length === 0) {
        console.log("[VALIDASI] OK — 0 tabrakan, 0 objek melayang, 0 kamera terhalang.");
      } else {
        console.warn(`[VALIDASI] Ditemukan ${issues.length} peringatan:`);
        for (const msg of issues) console.warn("  - " + msg);
      }
    }

    // Tentukan daftar timestamp seperti wanvid4: 1 frame per Langkah (+0.7 dtk)
    let times = [];
    if (TIMES_ARG) {
      times = TIMES_ARG.split(",").map((x) => parseFloat(x.trim())).filter((n) => !Number.isNaN(n));
    } else if (STEPS_ARG) {
      const n = Math.max(1, parseInt(STEPS_ARG, 10));
      times = Array.from({ length: n }, (_, i) => (DUR * i) / Math.max(1, n - 1));
    } else {
      times = await page.evaluate(() => {
        if (Array.isArray(window.__STILL_TIMES) && window.__STILL_TIMES.length > 0) {
          return window.__STILL_TIMES;
        }
        return null;
      });
      if (!times) {
        // Default 12 frame (3 baris x 4 kolom) bila scene tidak mendefinisikan __STILL_TIMES
        const n = 12;
        times = Array.from({ length: n }, (_, i) => (DUR * i) / (n - 1));
      }
    }

    const tmpDir = path.join(PROJ, "_stills");
    fs.mkdirSync(tmpDir, { recursive: true });
    const files = [];
    for (let i = 0; i < times.length; i++) {
      const t = Math.max(0, Math.min(DUR, times[i]));
      await page.evaluate((tt) => window.setFrame(tt), t);
      const fp = path.join(tmpDir, `s_${String(i).padStart(2, "0")}.jpg`);
      await page.screenshot({ path: fp, type: "jpeg", quality: 90 });
      files.push(fp);
      console.log(`[still ${i + 1}/${times.length}] t=${t.toFixed(2)}s`);
    }

    // Susun grid persis wanvid4 kontak(): kolom=4, tile=240x427, padding hitam
    const sheet = path.join(PROJ, "sheet.jpg");
    const pyGrid = `
import sys, cv2, numpy as np
from PIL import Image
files = sys.argv[1:-2]
kolom = int(sys.argv[-2])
out = sys.argv[-1]
fr = [cv2.cvtColor(cv2.resize(cv2.imread(f), (240, 427)), cv2.COLOR_BGR2RGB) for f in files]
while len(fr) % kolom:
    fr.append(np.zeros_like(fr[0]))
rows = [np.hstack(fr[i:i+kolom]) for i in range(0, len(fr), kolom)]
Image.fromarray(np.vstack(rows)).save(out, quality=90)
`;
    execFileSync("python3", ["-c", pyGrid, ...files, String(COLS), sheet]);
    fs.rmSync(tmpDir, { recursive: true, force: true });
    console.log(`Sheet (${files.length} frame, ${COLS} kolom, 240x427) disimpan:`, sheet);
  } else if (RAW_DIR) {
    // Ekspor frame mentah untuk di-composite oleh Bingkai wanvid4 (intro, caption, outro, audio)
    fs.mkdirSync(RAW_DIR, { recursive: true });
    const totalFrames = Math.ceil(DUR * FPS);
    for (let f = 0; f < totalFrames; f++) {
      const t = f / FPS;
      await page.evaluate((tt) => window.setFrame(tt), t);
      const fp = path.join(RAW_DIR, `f_${String(f).padStart(5, "0")}.jpg`);
      await page.screenshot({ path: fp, type: "jpeg", quality: isDraft ? 84 : 95 });
      if (f % FPS === 0 || f === totalFrames - 1) {
        console.log(`[raw ${f + 1}/${totalFrames}] t=${t.toFixed(2)}s`);
      }
    }
    console.log("Raw frames disimpan:", RAW_DIR);
  } else {
    const totalFrames = Math.ceil(DUR * FPS);
    const ffArgs = [
      "-y", "-hide_banner", "-loglevel", "warning",
      "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", String(FPS), "-i", "-",
    ];
    if (VO && fs.existsSync(VO)) {
      ffArgs.push("-i", VO, "-c:a", "aac", "-b:a", "160k", "-shortest");
    }
    ffArgs.push(
      "-c:v", "h264_nvenc", "-preset", "p4", "-cq", isDraft ? "28" : "21",
      "-pix_fmt", "yuv420p", "-g", String(FPS), "-bf", "0", "-movflags", "+faststart",
      OUT
    );
    const ff = spawn("ffmpeg", ffArgs, { stdio: ["pipe", "inherit", "inherit"] });
    const t0 = Date.now();
    for (let f = 0; f < totalFrames; f++) {
      const t = f / FPS;
      await page.evaluate((tt) => window.setFrame(tt), t);
      const buf = await page.screenshot({ type: "jpeg", quality: isDraft ? 82 : 94 });
      if (!ff.stdin.write(buf)) {
        await new Promise((res) => ff.stdin.once("drain", res));
      }
      if (f % FPS === 0 || f === totalFrames - 1) {
        console.log(`[frame ${f + 1}/${totalFrames}] t=${t.toFixed(2)}s (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
      }
    }
    ff.stdin.end();
    await new Promise((res, rej) => ff.on("close", (code) => (code === 0 ? res() : rej(new Error("ffmpeg exit " + code)))));
    console.log("Video disimpan:", OUT);
  }
} finally {
  await browser.close();
  server.close();
}
