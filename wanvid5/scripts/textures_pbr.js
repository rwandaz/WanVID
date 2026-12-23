/**
 * wanvid5/scripts/textures_pbr.js
 * Deterministic procedural PBR texture & material generator (map + bumpMap + roughnessMap).
 * Pure CanvasTexture at $0 cost, zero Math.random().
 */
import { createDeterministicRng } from "./scene_core.js";

function makeCanvas(size = 256) {
  const c = document.createElement("canvas");
  c.width = size;
  c.height = size;
  return { c, ctx: c.getContext("2d") };
}

function finalizeTex(THREE, canvas, repeat = [1, 1], isColor = true) {
  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeat[0], repeat[1]);
  tex.anisotropy = 4;
  tex.colorSpace = isColor ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  tex.needsUpdate = true;
  return tex;
}

export function createCarbonFiberMaps(THREE, repeat = [2, 2]) {
  const size = 256;
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  const rough = makeCanvas(size);
  const step = 16;
  for (let y = 0; y < size; y += step) {
    for (let x = 0; x < size; x += step) {
      const diag = ((x / step) + (y / step)) % 2 === 0;
      const gA = diag
        ? alb.ctx.createLinearGradient(x, y, x + step, y + step)
        : alb.ctx.createLinearGradient(x + step, y, x, y + step);
      gA.addColorStop(0, diag ? "#262b33" : "#1c2026");
      gA.addColorStop(0.5, diag ? "#383f4a" : "#282e37");
      gA.addColorStop(1, diag ? "#20242c" : "#191c22");
      alb.ctx.fillStyle = gA;
      alb.ctx.fillRect(x, y, step, step);

      bump.ctx.fillStyle = diag ? "#c8c8c8" : "#6a6a6a";
      bump.ctx.fillRect(x + 1, y + 1, step - 2, step - 2);

      rough.ctx.fillStyle = diag ? "#585858" : "#8e8e8e";
      rough.ctx.fillRect(x, y, step, step);
    }
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
    roughnessMap: finalizeTex(THREE, rough.c, repeat, false),
  };
}

export function createBrushedMetalMaps(THREE, baseHex = "#9aa3b2", repeat = [1, 1], seed = 42) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  const rough = makeCanvas(size);
  alb.ctx.fillStyle = baseHex;
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);
  rough.ctx.fillStyle = "#5c5c5c";
  rough.ctx.fillRect(0, 0, size, size);

  for (let y = 0; y < size; y++) {
    const delta = Math.round((rng() - 0.5) * 28);
    alb.ctx.fillStyle = delta > 0 ? `rgba(255,255,255,${delta / 255})` : `rgba(0,0,0,${-delta / 255})`;
    alb.ctx.fillRect(0, y, size, 1);
    const b = 128 + delta * 2;
    bump.ctx.fillStyle = `rgb(${b},${b},${b})`;
    bump.ctx.fillRect(0, y, size, 1);
    const r = Math.max(40, Math.min(180, 92 - delta));
    rough.ctx.fillStyle = `rgb(${r},${r},${r})`;
    rough.ctx.fillRect(0, y, size, 1);
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
    roughnessMap: finalizeTex(THREE, rough.c, repeat, false),
  };
}

export function createWoodPlankMaps(THREE, repeat = [2, 2], seed = 77) {
  const size = 512;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  const rough = makeCanvas(size);
  const planks = 6;
  const ph = size / planks;

  for (let p = 0; p < planks; p++) {
    const y0 = p * ph;
    const tone = 92 + Math.floor(rng() * 34);
    alb.ctx.fillStyle = `rgb(${tone + 26}, ${tone}, ${Math.max(20, tone - 28)})`;
    alb.ctx.fillRect(0, y0, size, ph);
    bump.ctx.fillStyle = "#909090";
    bump.ctx.fillRect(0, y0, size, ph);
    rough.ctx.fillStyle = "#b8b8b8";
    rough.ctx.fillRect(0, y0, size, ph);

    for (let i = 0; i < 48; i++) {
      const yy = y0 + rng() * ph;
      const dark = rng() > 0.5;
      alb.ctx.strokeStyle = dark ? "rgba(42,24,10,0.22)" : "rgba(220,175,120,0.16)";
      alb.ctx.lineWidth = 1 + rng() * 2.2;
      alb.ctx.beginPath();
      alb.ctx.moveTo(0, yy);
      alb.ctx.bezierCurveTo(
        size * 0.33, yy + (rng() - 0.5) * 8,
        size * 0.66, yy + (rng() - 0.5) * 8,
        size, yy + (rng() - 0.5) * 4
      );
      alb.ctx.stroke();

      bump.ctx.strokeStyle = dark ? "rgba(50,50,50,0.35)" : "rgba(190,190,190,0.2)";
      bump.ctx.beginPath();
      bump.ctx.moveTo(0, yy);
      bump.ctx.lineTo(size, yy);
      bump.ctx.stroke();
    }

    alb.ctx.fillStyle = "rgba(24,14,6,0.75)";
    alb.ctx.fillRect(0, y0, size, 3);
    bump.ctx.fillStyle = "#181818";
    bump.ctx.fillRect(0, y0, size, 4);
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
    roughnessMap: finalizeTex(THREE, rough.c, repeat, false),
  };
}

export function createFabricMaps(THREE, baseHex = "#2d3748", repeat = [3, 3], seed = 91) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  alb.ctx.fillStyle = baseHex;
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);

  for (let y = 0; y < size; y += 4) {
    for (let x = 0; x < size; x += 4) {
      const checker = ((x + y) / 4) % 2 === 0;
      const v = checker ? 18 : -16;
      const noise = Math.round((rng() - 0.5) * 10);
      alb.ctx.fillStyle = v > 0
        ? `rgba(255,255,255,${(v + Math.abs(noise)) / 420})`
        : `rgba(0,0,0,${(-v + Math.abs(noise)) / 360})`;
      alb.ctx.fillRect(x, y, 4, 4);
      const b = 128 + v * 2 + noise;
      bump.ctx.fillStyle = `rgb(${b},${b},${b})`;
      bump.ctx.fillRect(x, y, 4, 4);
    }
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
  };
}

export function createRubberMaps(THREE, repeat = [2, 2], seed = 109) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  alb.ctx.fillStyle = "#26282e";
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);

  for (let i = 0; i < 4200; i++) {
    const x = Math.floor(rng() * size);
    const y = Math.floor(rng() * size);
    const bright = rng() > 0.5;
    alb.ctx.fillStyle = bright ? "rgba(255,255,255,0.05)" : "rgba(0,0,0,0.09)";
    alb.ctx.fillRect(x, y, 2, 2);
    bump.ctx.fillStyle = bright ? "rgba(215,215,215,0.35)" : "rgba(40,40,40,0.35)";
    bump.ctx.fillRect(x, y, 2, 2);
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
  };
}

export function createGroundMaps(THREE, hexA = "#233042", hexB = "#1c2636", repeat = [8, 8], seed = 313) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  alb.ctx.fillStyle = hexA;
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);

  for (let i = 0; i < 1600; i++) {
    const x = rng() * size;
    const y = rng() * size;
    const r = 1.5 + rng() * 5.5;
    alb.ctx.fillStyle = hexB;
    alb.ctx.globalAlpha = 0.08 + rng() * 0.14;
    alb.ctx.beginPath();
    alb.ctx.arc(x, y, r, 0, Math.PI * 2);
    alb.ctx.fill();

    bump.ctx.fillStyle = rng() > 0.5 ? "#a8a8a8" : "#585858";
    bump.ctx.globalAlpha = 0.25;
    bump.ctx.beginPath();
    bump.ctx.arc(x, y, r * 0.8, 0, Math.PI * 2);
    bump.ctx.fill();
  }
  alb.ctx.globalAlpha = 1;
  bump.ctx.globalAlpha = 1;
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
  };
}

export function createContactShadowTexture(THREE) {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  const g = ctx.createRadialGradient(128, 128, 10, 128, 128, 120);
  g.addColorStop(0, "rgba(0,0,0,0.52)");
  g.addColorStop(0.5, "rgba(0,0,0,0.22)");
  g.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 256, 256);
  const tex = new THREE.CanvasTexture(c);
  tex.needsUpdate = true;
  return tex;
}

export function createWaterRippleMaps(THREE, repeat = [4, 4], seed = 404) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  const rough = makeCanvas(size);
  alb.ctx.fillStyle = "#24749c";
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);
  rough.ctx.fillStyle = "#262626";
  rough.ctx.fillRect(0, 0, size, size);

  for (let i = 0; i < 64; i++) {
    const x = rng() * size;
    const y = rng() * size;
    const w = 24 + rng() * 58;
    const h = 3 + rng() * 6;
    alb.ctx.fillStyle = rng() > 0.35 ? "rgba(180,228,248,0.14)" : "rgba(12,52,78,0.18)";
    alb.ctx.beginPath();
    alb.ctx.ellipse(x, y, w * 0.5, h * 0.5, 0, 0, Math.PI * 2);
    alb.ctx.fill();
    bump.ctx.fillStyle = rng() > 0.5 ? "rgba(215,215,215,0.42)" : "rgba(45,45,45,0.38)";
    bump.ctx.beginPath();
    bump.ctx.ellipse(x, y, w * 0.5, h * 0.5, 0, 0, Math.PI * 2);
    bump.ctx.fill();
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
    roughnessMap: finalizeTex(THREE, rough.c, repeat, false),
  };
}

export function createWovenBambooMaps(THREE, baseHex = "#c79f59", repeat = [3, 3], seed = 512) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  alb.ctx.fillStyle = baseHex;
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);

  const step = 16;
  for (let y = 0; y < size; y += step) {
    for (let x = 0; x < size; x += step) {
      const over = ((x / step) + (y / step)) % 2 === 0;
      const shade = Math.round((rng() - 0.5) * 18);
      alb.ctx.fillStyle = over ? `rgba(255,235,190,${0.18 + Math.abs(shade) / 255})` : "rgba(85,54,18,0.24)";
      alb.ctx.fillRect(x + 1, y + 1, step - 2, step - 2);
      alb.ctx.strokeStyle = "rgba(62,38,14,0.42)";
      alb.ctx.strokeRect(x, y, step, step);
      bump.ctx.fillStyle = over ? "#d4d4d4" : "#565656";
      bump.ctx.fillRect(x + 1, y + 1, step - 2, step - 2);
    }
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
  };
}

export function createRoofTileMaps(THREE, baseHex = "#8a422c", repeat = [3, 3], seed = 618) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  alb.ctx.fillStyle = baseHex;
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#707070";
  bump.ctx.fillRect(0, 0, size, size);

  const rows = 8;
  const cols = 8;
  const rh = size / rows;
  const cw = size / cols;
  for (let r = 0; r < rows; r++) {
    const off = (r % 2) * (cw * 0.5);
    for (let c = -1; c <= cols; c++) {
      const x = c * cw + off;
      const y = r * rh;
      const delta = Math.round((rng() - 0.5) * 26);
      alb.ctx.fillStyle = `rgba(${delta > 0 ? 255 : 0},${delta > 0 ? 210 : 0},${delta > 0 ? 180 : 0},${Math.abs(delta) / 220})`;
      alb.ctx.fillRect(x + 1, y + 1, cw - 2, rh - 2);
      alb.ctx.fillStyle = "rgba(30,12,8,0.48)";
      alb.ctx.fillRect(x, y + rh - 3, cw, 3);
      bump.ctx.fillStyle = "#c8c8c8";
      bump.ctx.fillRect(x + 1, y + 1, cw - 2, rh - 4);
      bump.ctx.fillStyle = "#242424";
      bump.ctx.fillRect(x, y + rh - 3, cw, 3);
    }
  }
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
  };
}

export function createMudSawahMaps(THREE, repeat = [4, 4], seed = 719) {
  const size = 256;
  const rng = createDeterministicRng(seed);
  const alb = makeCanvas(size);
  const bump = makeCanvas(size);
  const rough = makeCanvas(size);
  alb.ctx.fillStyle = "#5c4630";
  alb.ctx.fillRect(0, 0, size, size);
  bump.ctx.fillStyle = "#808080";
  bump.ctx.fillRect(0, 0, size, size);
  rough.ctx.fillStyle = "#7a7a7a";
  rough.ctx.fillRect(0, 0, size, size);

  for (let i = 0; i < 1800; i++) {
    const x = rng() * size;
    const y = rng() * size;
    const r = 1.5 + rng() * 6.5;
    const wet = rng() > 0.72;
    alb.ctx.fillStyle = wet ? "rgba(38,28,18,0.22)" : "rgba(122,94,64,0.16)";
    alb.ctx.beginPath();
    alb.ctx.arc(x, y, r, 0, Math.PI * 2);
    alb.ctx.fill();
    bump.ctx.fillStyle = wet ? "#4a4a4a" : "#b0b0b0";
    bump.ctx.globalAlpha = 0.25;
    bump.ctx.beginPath();
    bump.ctx.arc(x, y, r, 0, Math.PI * 2);
    bump.ctx.fill();
    rough.ctx.fillStyle = wet ? "#2e2e2e" : "#c4c4c4";
    rough.ctx.globalAlpha = 0.35;
    rough.ctx.beginPath();
    rough.ctx.arc(x, y, r, 0, Math.PI * 2);
    rough.ctx.fill();
  }
  bump.ctx.globalAlpha = 1;
  rough.ctx.globalAlpha = 1;
  return {
    map: finalizeTex(THREE, alb.c, repeat, true),
    bumpMap: finalizeTex(THREE, bump.c, repeat, false),
    roughnessMap: finalizeTex(THREE, rough.c, repeat, false),
  };
}

export function createPBRMaterialLibrary(THREE) {
  const carbon = createCarbonFiberMaps(THREE, [2, 2]);
  const metal = createBrushedMetalMaps(THREE, "#8d99ae", [1, 1], 42);
  const wood = createWoodPlankMaps(THREE, [2, 2], 77);
  const rubber = createRubberMaps(THREE, [2, 2], 109);
  const bagFabric = createFabricMaps(THREE, "#2c3545", [4, 4], 91);

  return {
    carbon: new THREE.MeshStandardMaterial({
      ...carbon,
      metalness: 0.35,
      roughness: 0.42,
      bumpScale: 0.02,
    }),
    bodyMatte: new THREE.MeshStandardMaterial({
      color: 0xb7bcc6,
      metalness: 0.16,
      roughness: 0.48,
      bumpMap: metal.bumpMap,
      bumpScale: 0.008,
    }),
    anodizedDark: new THREE.MeshStandardMaterial({
      color: 0x323946,
      metalness: 0.72,
      roughness: 0.32,
      roughnessMap: metal.roughnessMap,
    }),
    brushedMetal: new THREE.MeshStandardMaterial({
      ...metal,
      metalness: 0.85,
      roughness: 0.28,
      bumpScale: 0.012,
    }),
    rubber: new THREE.MeshStandardMaterial({
      ...rubber,
      metalness: 0.05,
      roughness: 0.9,
      bumpScale: 0.018,
    }),
    glassLens: new THREE.MeshPhysicalMaterial({
      color: 0x0b172a,
      metalness: 0.1,
      roughness: 0.06,
      clearcoat: 1.0,
      clearcoatRoughness: 0.05,
      reflectivity: 0.95,
      ior: 1.52,
    }),
    wood: new THREE.MeshStandardMaterial({
      ...wood,
      metalness: 0.04,
      roughness: 0.78,
      bumpScale: 0.035,
    }),
    fabric: new THREE.MeshStandardMaterial({
      ...bagFabric,
      metalness: 0.02,
      roughness: 0.92,
      bumpScale: 0.025,
    }),
    ledGreen: new THREE.MeshStandardMaterial({
      color: 0x4ade80,
      emissive: 0x22c55e,
      emissiveIntensity: 2.2,
      roughness: 0.2,
    }),
    ledRed: new THREE.MeshStandardMaterial({
      color: 0xf87171,
      emissive: 0xef4444,
      emissiveIntensity: 2.2,
      roughness: 0.2,
    }),
    accentYellow: new THREE.MeshStandardMaterial({
      color: 0xffd426,
      metalness: 0.1,
      roughness: 0.42,
    }),
  };
}
