/**
 * wanvid5/scripts/overlays.js
 * Authentic wanvid4 / fyp4 typography & outro layer on Three.js PBR renders:
 * - Left-aligned Poppins Bold caption in CREAM (#F3ECDD) with soft DEEP (#0D1430) shadow
 * - Soft yellow keyword highlight box (#FCD563, dark navy text #0D1430)
 * - Cream pill chip eyebrow (#F3ECDD fill, #0D1430 outline, #FCD563 dot)
 * - Intro thumbnail (2.65s)
 * - Exact wanvid4 outro_wandrone.py layout (3.40s):
 *   avatar.jpg in diagonal yellow-magenta-cyan ring, WanDrone Palembang title,
 *   vector IG @wan.drone.plg & TikTok @wan.drone badges,
 *   Follow (#52F2C6) -> Following button + cursor click arrow.
 */

export const INTRO_DUR = 2.65;
export const OUTRO_DUR = 3.4;

const YEL = "#fcd563";
const MINT = "#52f2c6";
const CREAM = "#f3ecdd";
const CREAM_OUTRO = "#fff8e2";
const DEEP = "#0d1430";
const NAVY_BTN = "#0e1634";

let _avatarImg = null;
let _avatarTried = false;
function getAvatar() {
  if (!_avatarTried && typeof Image !== "undefined") {
    _avatarTried = true;
    const im = new Image();
    im.crossOrigin = "anonymous";
    im.src = "/wanvid4/assets/avatar.jpg";
    im.onload = () => { _avatarImg = im; };
  }
  return _avatarImg;
}

export function preloadWanvidAssets() {
  return new Promise((resolve) => {
    if (typeof Image === "undefined") return resolve();
    _avatarTried = true;
    const im = new Image();
    im.crossOrigin = "anonymous";
    im.onload = () => { _avatarImg = im; resolve(); };
    im.onerror = () => resolve();
    im.src = "/wanvid4/assets/avatar.jpg";
  });
}

function drawRoundedRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, r);
  ctx.closePath();
}

function drawChipFyp4(ctx, x, y, label, fontPx, dotColor = YEL) {
  ctx.save();
  ctx.font = `700 ${fontPx}px "Poppins", "DejaVu Sans", sans-serif`;
  const textW = ctx.measureText(label).width;
  const padX = Math.round(fontPx * 0.9);
  const dotR = Math.round(fontPx * 0.28);
  const h = Math.round(fontPx * 1.9);
  const w = padX + dotR * 2 + Math.round(fontPx * 0.55) + textW + padX;

  ctx.shadowColor = "rgba(13, 20, 48, 0.45)";
  ctx.shadowBlur = 14;
  ctx.shadowOffsetY = 5;
  ctx.fillStyle = CREAM;
  ctx.strokeStyle = DEEP;
  ctx.lineWidth = 3;
  drawRoundedRect(ctx, x, y, w, h, h * 0.48);
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.shadowOffsetY = 0;
  ctx.stroke();

  ctx.fillStyle = dotColor;
  ctx.beginPath();
  ctx.arc(x + padX + dotR, y + h / 2, dotR, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = DEEP;
  ctx.lineWidth = 2.5;
  ctx.stroke();

  ctx.fillStyle = DEEP;
  ctx.textAlign = "left";
  ctx.textBaseline = "middle";
  ctx.fillText(label, x + padX + dotR * 2 + Math.round(fontPx * 0.5), y + h / 2 + 1);
  ctx.restore();
}

export function drawCaptionWanvid(ctx, W, H, { eyebrow = "", text = "", yRatio = 0.085 } = {}) {
  if (!text) return;
  const capX = Math.round(W * 0.068);
  const maxW = Math.round(W * 0.86);
  let curY = Math.round(H * yRatio);

  ctx.save();
  const wash = ctx.createLinearGradient(0, 0, 0, H * 0.28);
  wash.addColorStop(0, "rgba(13, 20, 48, 0.52)");
  wash.addColorStop(1, "rgba(13, 20, 48, 0.0)");
  ctx.fillStyle = wash;
  ctx.fillRect(0, 0, W, H * 0.28);

  if (eyebrow) {
    const chipFont = Math.round(W * 0.025);
    drawChipFyp4(ctx, capX, curY, eyebrow, chipFont, YEL);
    curY += Math.round(chipFont * 1.9 + W * 0.026);
  }

  const parts = text.split(/(\*[^*]+\*)/g).filter(Boolean).map((tok) => {
    const hl = tok.startsWith("*") && tok.endsWith("*");
    return { str: hl ? tok.slice(1, -1) : tok, hl };
  });
  const tokens = [];
  for (const p of parts) {
    for (const w of p.str.split(/\s+/).filter(Boolean)) tokens.push({ word: w, hl: p.hl });
  }

  let fontSize = Math.round(W * 0.056);
  let lines = [];
  for (let attempt = 0; attempt < 6; attempt++) {
    ctx.font = `700 ${fontSize}px "Poppins", "DejaVu Sans", sans-serif`;
    const gap = Math.round(fontSize * 0.24);
    lines = [[]];
    let lineW = 0;
    for (const tk of tokens) {
      const ww = ctx.measureText(tk.word).width + (tk.hl ? 20 : 0);
      const add = lines[lines.length - 1].length > 0 ? gap + ww : ww;
      if (lineW + add > maxW && lines[lines.length - 1].length > 0) {
        lines.push([tk]);
        lineW = ww;
      } else {
        lines[lines.length - 1].push(tk);
        lineW += add;
      }
    }
    if (lines.length <= 3) break;
    fontSize = Math.round(fontSize * 0.88);
  }

  ctx.font = `700 ${fontSize}px "Poppins", "DejaVu Sans", sans-serif`;
  ctx.textBaseline = "middle";
  const lineH = Math.round(fontSize * 1.36);
  const gap = Math.round(fontSize * 0.24);
  const padX = Math.round(fontSize * 0.22);
  const padY = Math.round(fontSize * 0.14);

  lines.forEach((line, li) => {
    let x = capX;
    const y = curY + Math.round(fontSize * 0.62) + li * lineH;
    let i = 0;
    while (i < line.length) {
      if (line[i].hl) {
        let j = i;
        while (j < line.length && line[j].hl) j++;
        const phrase = line.slice(i, j).map((it) => it.word).join(" ");
        const tw = ctx.measureText(phrase).width;
        const bw = tw + padX * 2;
        const bh = fontSize + padY * 2;
        ctx.shadowColor = "rgba(13, 20, 48, 0.55)";
        ctx.shadowBlur = 12;
        ctx.shadowOffsetY = 5;
        ctx.fillStyle = YEL;
        drawRoundedRect(ctx, x, y - bh / 2, bw, bh, Math.round(fontSize * 0.22));
        ctx.fill();
        ctx.shadowBlur = 0;
        ctx.shadowOffsetY = 0;
        ctx.fillStyle = DEEP;
        ctx.textAlign = "left";
        ctx.fillText(phrase, x + padX, y + 2);
        x += bw + gap;
        i = j;
      } else {
        const w = line[i].word;
        ctx.shadowColor = "rgba(13, 20, 48, 0.72)";
        ctx.shadowBlur = 14;
        ctx.shadowOffsetY = 5;
        ctx.fillStyle = CREAM;
        ctx.textAlign = "left";
        ctx.fillText(w, x, y + 2);
        ctx.shadowBlur = 0;
        ctx.shadowOffsetY = 0;
        x += ctx.measureText(w).width + gap;
        i++;
      }
    }
  });
  ctx.restore();
}

export function drawIntroThumbnail(ctx, W, H, { title = "TIPS DRONE", subtitle = "WanDrone Palembang", alpha = 1.0 } = {}) {
  ctx.save();
  ctx.globalAlpha = alpha;
  const g = ctx.createLinearGradient(0, 0, 0, H * 0.45);
  g.addColorStop(0, "rgba(13, 20, 48, 0.88)");
  g.addColorStop(1, "rgba(13, 20, 48, 0.0)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H * 0.48);
  drawCaptionWanvid(ctx, W, H, { eyebrow: subtitle, text: title, yRatio: 0.10 });
  ctx.restore();
}

function drawBadgeIG(ctx, x, y, size) {
  ctx.save();
  const g = ctx.createLinearGradient(x, y + size, x + size, y);
  g.addColorStop(0, "#fdbd35");
  g.addColorStop(0.5, "#e1306c");
  g.addColorStop(1, "#833ab4");
  ctx.fillStyle = g;
  drawRoundedRect(ctx, x, y, size, size, size * 0.28);
  ctx.fill();
  ctx.strokeStyle = "#fff";
  ctx.lineWidth = Math.max(2, size * 0.08);
  drawRoundedRect(ctx, x + size * 0.2, y + size * 0.2, size * 0.6, size * 0.6, size * 0.16);
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(x + size / 2, y + size / 2, size * 0.15, 0, Math.PI * 2);
  ctx.stroke();
  ctx.fillStyle = "#fff";
  ctx.beginPath();
  ctx.arc(x + size * 0.68, y + size * 0.32, size * 0.045, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawBadgeTikTok(ctx, x, y, size) {
  ctx.save();
  ctx.fillStyle = "#0a0a0f";
  drawRoundedRect(ctx, x, y, size, size, size * 0.28);
  ctx.fill();
  ctx.strokeStyle = "rgba(255,255,255,0.22)";
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.font = `800 ${Math.round(size * 0.56)}px "DejaVu Sans", sans-serif`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillStyle = "#25f4ee";
  ctx.fillText("♪", x + size / 2 - 2, y + size / 2 + 1);
  ctx.fillStyle = "#fe2c55";
  ctx.fillText("♪", x + size / 2 + 2, y + size / 2 + 3);
  ctx.fillStyle = "#fff";
  ctx.fillText("♪", x + size / 2, y + size / 2 + 2);
  ctx.restore();
}

export function drawOutroWanDrone(ctx, W, H, u = 0.55) {
  const ease = Math.min(1, Math.max(0, u * 2.4));
  const following = u >= 0.52;
  ctx.save();

  // Dim navy overlay over last frame (exact outro_wandrone.py mood)
  ctx.fillStyle = `rgba(13, 20, 48, ${0.76 * ease})`;
  ctx.fillRect(0, 0, W, H);

  const cx = W * 0.5;
  const avY = H * 0.35;
  const avR = W * 0.115;

  // Diagonal gradient ring: yellow -> magenta -> cyan (exact outro_wandrone.py)
  const rg = ctx.createLinearGradient(cx - avR, avY - avR, cx + avR, avY + avR);
  rg.addColorStop(0, "#ffe135");
  rg.addColorStop(0.5, "#dd2a7b");
  rg.addColorStop(1, "#25f4ee");
  ctx.strokeStyle = rg;
  ctx.lineWidth = Math.round(W * 0.012);
  ctx.beginPath();
  ctx.arc(cx, avY, avR, 0, Math.PI * 2);
  ctx.stroke();

  // Real avatar.jpg cropped in circle
  ctx.save();
  ctx.beginPath();
  ctx.arc(cx, avY, avR - W * 0.014, 0, Math.PI * 2);
  ctx.clip();
  const av = getAvatar();
  if (av) {
    const s = (avR - W * 0.014) * 2;
    ctx.drawImage(av, cx - s / 2, avY - s / 2, s, s);
  } else {
    ctx.fillStyle = DEEP;
    ctx.fillRect(cx - avR, avY - avR, avR * 2, avR * 2);
    ctx.fillStyle = YEL;
    ctx.font = `700 ${Math.round(W * 0.068)}px "Poppins", sans-serif`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("WD", cx, avY);
  }
  ctx.restore();

  // Title: WanDrone Palembang
  ctx.fillStyle = CREAM_OUTRO;
  ctx.font = `700 ${Math.round(W * 0.062)}px "Poppins", "DejaVu Sans", sans-serif`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("WanDrone Palembang", cx, H * 0.468);

  // Separate IG & TikTok badge rows (exact outro_wandrone.py style)
  const bSize = Math.round(W * 0.056);
  const rowGap = Math.round(W * 0.088);
  const r1Y = H * 0.52;
  const r2Y = r1Y + rowGap;
  ctx.font = `600 ${Math.round(W * 0.036)}px "Poppins", "DejaVu Sans", sans-serif`;
  ctx.textAlign = "left";

  const drawRow = (badgeFn, handle, y) => {
    const tw = ctx.measureText(handle).width;
    const totalW = bSize + 18 + tw;
    const sx = cx - totalW / 2;
    badgeFn(ctx, sx, y - bSize / 2, bSize);
    ctx.fillStyle = CREAM_OUTRO;
    ctx.fillText(handle, sx + bSize + 18, y + 2);
  };
  drawRow(drawBadgeIG, "@wan.drone.plg", r1Y);
  drawRow(drawBadgeTikTok, "@wan.drone", r2Y);

  // Follow -> Following pill button (exact MINT #52F2C6)
  const btnW = W * 0.42;
  const btnH = W * 0.102;
  const btnX = cx - btnW / 2;
  const btnY = H * 0.635;
  ctx.fillStyle = following ? "rgba(255, 248, 226, 0.18)" : MINT;
  drawRoundedRect(ctx, btnX, btnY, btnW, btnH, W * 0.03);
  ctx.fill();
  ctx.textAlign = "center";
  ctx.fillStyle = following ? CREAM_OUTRO : NAVY_BTN;
  ctx.font = `700 ${Math.round(W * 0.04)}px "Poppins", "DejaVu Sans", sans-serif`;
  ctx.fillText(following ? "Following" : "Follow", cx + (following ? 26 : 0), btnY + btnH / 2 + 2);
  if (following) {
    ctx.strokeStyle = MINT;
    ctx.lineWidth = 6;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.beginPath();
    ctx.moveTo(cx - btnW * 0.32, btnY + btnH * 0.50);
    ctx.lineTo(cx - btnW * 0.26, btnY + btnH * 0.59);
    ctx.lineTo(cx - btnW * 0.17, btnY + btnH * 0.40);
    ctx.stroke();
  }

  // White click cursor pointer
  const curX = btnX + btnW * 0.72;
  const curY = btnY + btnH * 0.62;
  ctx.save();
  ctx.translate(curX, curY);
  ctx.fillStyle = "#ffffff";
  ctx.strokeStyle = DEEP;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(0, 44);
  ctx.lineTo(12, 34);
  ctx.lineTo(20, 50);
  ctx.lineTo(28, 46);
  ctx.lineTo(20, 30);
  ctx.lineTo(34, 30);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();
  ctx.restore();

  ctx.restore();
}
