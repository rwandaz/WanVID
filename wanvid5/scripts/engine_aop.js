/**
 * engine_aop.js — Mesih aset PBR Three.js yang diekstrak murni dari:
 *   /run/media/rwanda/Rwanda/RWD/DRONE/PROJECT APP DRONE/AGE OF PALEMBANG/tools/three_assets/render_batch.html
 *
 * File ini TIDAK mengubah repo Age of Palembang asli.
 * Semua builder mengembalikan THREE.Group siap ditempatkan di scene video 9:16 wanvid4.
 */
import * as THREE from 'three';

export function mulberry32(a) {
  return function () {
    let t = (a += 0x6D2B79F5);
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeTex(drawFn, size = 128, rx = 1, ry = 1, isColor = true) {
  const c = document.createElement('canvas');
  c.width = size;
  c.height = size;
  drawFn(c.getContext('2d'), size, mulberry32(2026));
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rx, ry);
  if (isColor) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

export function buildTextures() {
  const wood = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#d8ccb8'; ctx.fillRect(0, 0, s, s);
    for (let r = 0; r < 4; r++) {
      const y0 = r * s / 4, sh = 200 + Math.floor((rnd() - 0.5) * 32);
      ctx.fillStyle = `rgb(${sh},${sh - 8},${sh - 18})`; ctx.fillRect(0, y0, s, s / 4);
      for (let g = 0; g < 18; g++) {
        ctx.fillStyle = `rgba(88,54,28,${0.07 + rnd() * 0.11})`;
        ctx.fillRect(0, y0 + rnd() * s / 4, s, 1 + rnd() * 1.4);
      }
      ctx.fillStyle = 'rgba(48,28,14,0.52)'; ctx.fillRect(0, y0, s, 2);
    }
  });
  const woodBump = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#888'; ctx.fillRect(0, 0, s, s);
    for (let r = 0; r < 4; r++) {
      ctx.fillStyle = '#1e1e1e'; ctx.fillRect(0, r * s / 4, s, 2.5);
      for (let g = 0; g < 14; g++) {
        ctx.fillStyle = rnd() > 0.5 ? '#b4b4b4' : '#646464';
        ctx.fillRect(0, r * s / 4 + rnd() * s / 4, s, 1);
      }
    }
  }, 128, 1, 1, false);
  const thatch = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#c8ae96'; ctx.fillRect(0, 0, s, s);
    const rh = s / 9;
    for (let r = 0; r < 9; r++) {
      const y0 = r * rh;
      for (let x = 0; x < s; x += 2) {
        const v = 182 + Math.floor((rnd() - 0.5) * 52);
        ctx.fillStyle = `rgb(${v},${Math.floor(v * 0.89)},${Math.floor(v * 0.78)})`;
        ctx.fillRect(x, y0, 2, rh);
      }
      ctx.fillStyle = 'rgba(46,24,10,0.48)'; ctx.fillRect(0, y0, s, 2);
    }
  });
  const tile = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#c4a694'; ctx.fillRect(0, 0, s, s);
    const rh = s / 8, cw = s / 8;
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const v = 185 + Math.floor((rnd() - 0.5) * 34);
        ctx.fillStyle = `rgb(${v},${Math.floor(v * 0.84)},${Math.floor(v * 0.74)})`;
        ctx.fillRect(c * cw, r * rh, cw - 1, rh - 1);
      }
      ctx.fillStyle = 'rgba(42,18,10,0.45)'; ctx.fillRect(0, r * rh, s, 1.8);
    }
  });
  const brick = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#b99d88'; ctx.fillRect(0, 0, s, s);
    const rows = 8, cols = 4, rh = s / rows, cw = s / cols;
    for (let r = 0; r < rows; r++) {
      const off = (r % 2) * (cw / 2);
      for (let c = -1; c <= cols; c++) {
        const v = 178 + Math.floor((rnd() - 0.5) * 38);
        ctx.fillStyle = `rgb(${v},${Math.floor(v * 0.76)},${Math.floor(v * 0.64)})`;
        ctx.fillRect(c * cw + off + 1.5, r * rh + 1.5, cw - 3, rh - 3);
      }
    }
  });
  const plaster = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#ebe6da'; ctx.fillRect(0, 0, s, s);
    for (let i = 0; i < 200; i++) {
      ctx.fillStyle = rnd() > 0.5 ? 'rgba(255,255,255,0.16)' : 'rgba(130,118,98,0.11)';
      ctx.beginPath(); ctx.arc(rnd() * s, rnd() * s, 3 + rnd() * 9, 0, Math.PI * 2); ctx.fill();
    }
  });
  const bark = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#cbbba8'; ctx.fillRect(0, 0, s, s);
    for (let y = 0; y < s; y += 7) {
      ctx.fillStyle = `rgba(58,36,18,${0.22 + rnd() * 0.16})`;
      ctx.fillRect(0, y, s, 2.2);
      ctx.fillStyle = 'rgba(245,228,198,0.15)';
      ctx.fillRect(0, y + 2.2, s, 1.2);
    }
  });
  const leaf = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#dce8d0'; ctx.fillRect(0, 0, s, s);
    for (let i = 0; i < 160; i++) {
      ctx.fillStyle = rnd() > 0.5 ? 'rgba(255,255,205,0.18)' : 'rgba(20,58,18,0.20)';
      ctx.beginPath(); ctx.arc(rnd() * s, rnd() * s, 3 + rnd() * 8, 0, Math.PI * 2); ctx.fill();
    }
  });
  const stone = makeTex((ctx, s, rnd) => {
    ctx.fillStyle = '#dedbd4'; ctx.fillRect(0, 0, s, s);
    for (let i = 0; i < 240; i++) {
      ctx.fillStyle = rnd() > 0.5 ? 'rgba(255,255,255,0.16)' : 'rgba(58,52,44,0.20)';
      ctx.beginPath(); ctx.arc(rnd() * s, rnd() * s, 2 + rnd() * 6, 0, Math.PI * 2); ctx.fill();
    }
  });
  const palmFrond = makeTex((ctx, s) => {
    ctx.clearRect(0, 0, s, s);
    ctx.fillStyle = '#7ba842'; ctx.fillRect(0, s * 0.46, s, s * 0.08);
    const count = 26;
    for (let i = 1; i < count; i++) {
      const t = i / count, x = t * s;
      const len = Math.sin(Math.pow(t, 0.72) * Math.PI) * (s * 0.47);
      const w = Math.max(2.2, s / count * 0.68);
      for (const dir of [-1, 1]) {
        ctx.fillStyle = i % 2 === 0 ? '#529b3a' : '#458932';
        ctx.beginPath();
        ctx.moveTo(x - w * 0.5, s * 0.5);
        ctx.lineTo(x + w * 1.15, s * 0.5 + dir * len);
        ctx.lineTo(x + w * 0.2, s * 0.5 + dir * len * 0.96);
        ctx.lineTo(x + w * 0.3, s * 0.5);
        ctx.closePath(); ctx.fill();
      }
    }
  }, 256, 1, 1, true);
  return { wood, woodBump, thatch, tile, brick, plaster, bark, leaf, stone, palmFrond };
}

export function addCast(obj) {
  obj.traverse((c) => {
    if (c.isMesh) { c.castShadow = true; c.receiveShadow = true; }
  });
  return obj;
}

export function buildPalm(tex, scale = 1.0, seed = 1) {
  const g = new THREE.Group();
  const curve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0, 0, 0),
    new THREE.Vector3(0.9 * scale, 5.2 * scale, 0.3 * scale),
    new THREE.Vector3(2.4 * scale, 11.4 * scale, -0.1 * scale),
    new THREE.Vector3(3.1 * scale, 17.5 * scale, -0.2 * scale),
  ]);
  const segs = 18, rad = 9;
  const geo = new THREE.TubeGeometry(curve, segs, 0.85 * scale, rad, false);
  const pos = geo.attributes.position, rs = rad + 1;
  for (let i = 0; i <= segs; i++) {
    const t = i / segs, c = curve.getPoint(t), tap = 1.32 - 0.68 * t;
    for (let j = 0; j < rs; j++) {
      const idx = i * rs + j;
      pos.setXYZ(idx, c.x + (pos.getX(idx) - c.x) * tap, c.y + (pos.getY(idx) - c.y) * tap, c.z + (pos.getZ(idx) - c.z) * tap);
    }
  }
  geo.computeVertexNormals();
  g.add(new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: '#a87d56', map: tex.bark, roughness: 0.86 })));
  const top = curve.getPoint(1.0);
  const nutMat = new THREE.MeshStandardMaterial({ color: '#6b8636', roughness: 0.58 });
  for (let k = 0; k < 5; k++) {
    const a = k * Math.PI * 2 / 5;
    const n = new THREE.Mesh(new THREE.SphereGeometry(0.75 * scale, 10, 8), nutMat);
    n.position.set(top.x + Math.cos(a) * 0.9 * scale, top.y - 0.9 * scale, top.z + Math.sin(a) * 0.9 * scale);
    g.add(n);
  }
  const fMat = new THREE.MeshStandardMaterial({ map: tex.palmFrond, alphaTest: 0.30, side: THREE.DoubleSide, roughness: 0.70 });
  function frond(len, w, droop, ay, lift) {
    const fg = new THREE.PlaneGeometry(len, w, 12, 2);
    const fp = fg.attributes.position;
    for (let i = 0; i < fp.count; i++) {
      const lx = fp.getX(i) + len / 2, lz = fp.getY(i), t = lx / len;
      fp.setXYZ(i, lx, lift * t - droop * t * t - Math.abs(lz) * 0.25, lz);
    }
    fg.computeVertexNormals();
    const m = new THREE.Mesh(fg, fMat); m.position.copy(top); m.rotation.y = ay; return m;
  }
  for (let k = 0; k < 7; k++) g.add(frond(11.6 * scale, 5.0 * scale, 7.6 * scale, k * Math.PI * 2 / 7 + seed * 0.2, 3.4 * scale));
  for (let k = 0; k < 4; k++) g.add(frond(8.2 * scale, 3.8 * scale, 3.4 * scale, k * Math.PI * 2 / 4 + 0.5, 5.0 * scale));
  g.position.x = -1.2 * scale;
  return addCast(g);
}

export function buildTropical(tex, scale = 1.0, seed = 1) {
  const rnd = mulberry32(seed * 997);
  const g = new THREE.Group();
  const tMat = new THREE.MeshStandardMaterial({ color: '#6a4b32', map: tex.bark, roughness: 0.92 });
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.9 * scale, 1.75 * scale, 10.6 * scale, 12), tMat);
  trunk.position.y = 5.3 * scale; g.add(trunk);
  for (let r = 0; r < 4; r++) {
    const a = r * Math.PI / 2 + rnd() * 0.3;
    const rm = new THREE.Mesh(new THREE.ConeGeometry(1.0 * scale, 3.4 * scale, 7), tMat);
    rm.position.set(Math.cos(a) * 1.3 * scale, 1.1 * scale, Math.sin(a) * 1.3 * scale);
    rm.rotation.z = -Math.cos(a) * 0.45; rm.rotation.x = Math.sin(a) * 0.45; g.add(rm);
  }
  const greens = ['#3b7432', '#4c8e3d', '#5ea347', '#74b852'];
  [[0, 11.2, 0, 5.2], [-3.4, 10.8, 2.0, 3.8], [3.6, 10.6, -1.8, 3.9], [-1.8, 13.6, -1.9, 3.8], [2.3, 13.2, 2.2, 3.5], [0.3, 15.3, 0.1, 3.2], [-1.5, 10.2, -2.8, 3.2]].forEach(([bx, by, bz, br], i) => {
    const geo = new THREE.IcosahedronGeometry(br * scale, 2);
    const p = geo.attributes.position;
    for (let k = 0; k < p.count; k++) {
      const vx = p.getX(k), vy = p.getY(k), vz = p.getZ(k);
      const n = 1.0 + 0.14 * Math.sin(vx * 0.7 + i) * Math.cos(vz * 0.7 + by);
      p.setXYZ(k, vx * n, vy * n * 0.76, vz * n);
    }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: greens[Math.min(3, Math.floor((by - 9.8) / 1.9))], map: tex.leaf, roughness: 0.85 }));
    m.position.set(bx * scale, by * scale, bz * scale); g.add(m);
  });
  return addCast(g);
}

export function buildResourceHutan(tex) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(new THREE.CylinderGeometry(8.6, 9.2, 0.8, 12), new THREE.MeshStandardMaterial({ color: '#6b943e', roughness: 0.96 }));
  base.position.y = 0.4; g.add(base);
  const t1 = buildTropical(tex, 0.88, 1); t1.position.set(-2.6, 0.6, -2.0); g.add(t1);
  const t2 = buildTropical(tex, 0.74, 2); t2.position.set(3.2, 0.6, 1.4); g.add(t2);
  const p1 = buildPalm(tex, 0.72, 3); p1.position.set(1.8, 0.6, -3.4); g.add(p1);
  const lMat = new THREE.MeshStandardMaterial({ color: '#7a4e2c', map: tex.bark, roughness: 0.9 });
  for (let i = 0; i < 3; i++) {
    const lg = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.58, 5.2, 8), lMat);
    lg.rotation.z = Math.PI / 2; lg.position.set(-2.2, 1.15, 3.6 + i * 1.1); g.add(lg);
  }
  return addCast(g);
}

export function buildBoulderProp(tex) {
  const g = new THREE.Group();
  for (const [x, y, z, sx, sy, sz, sd] of [[0, 1.6, 0, 4.8, 2.9, 3.8, 1], [-3.8, 1.0, 2.2, 2.6, 1.8, 2.2, 2], [3.4, 1.1, -1.8, 2.8, 1.9, 2.4, 3]]) {
    const geo = new THREE.IcosahedronGeometry(1, 2);
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const vx = p.getX(i), vy = p.getY(i), vz = p.getZ(i);
      const n = 0.88 + 0.20 * Math.sin(vx * 3.1 + sd) * Math.cos(vz * 2.7 + vy * 2.1);
      p.setXYZ(i, vx * sx * n, Math.max(-0.2, vy * sy * n), vz * sz * n);
    }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: '#8e887e', map: tex.stone, roughness: 0.92 }));
    m.position.set(x, y, z); g.add(m);
  }
  return addCast(g);
}

export function buildBambooProp(tex) {
  const g = new THREE.Group();
  const bMat = new THREE.MeshStandardMaterial({ color: '#6b9e42', roughness: 0.62 });
  const lMat = new THREE.MeshStandardMaterial({ color: '#4c8c34', map: tex.leaf, side: THREE.DoubleSide, roughness: 0.80 });
  const rnd = mulberry32(88);
  for (let i = 0; i < 6; i++) {
    const h = 11 + rnd() * 6;
    const ox = (rnd() - 0.5) * 4.2, oz = (rnd() - 0.5) * 4.0;
    const stalk = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.36, h, 8), bMat);
    stalk.position.set(ox, h / 2, oz);
    stalk.rotation.set((rnd() - 0.5) * 0.16, 0, (rnd() - 0.5) * 0.16);
    g.add(stalk);
    for (let l = 0; l < 4; l++) {
      const lf = new THREE.Mesh(new THREE.ConeGeometry(1.1, 3.4, 4), lMat);
      lf.scale.set(1.2, 1, 0.25);
      lf.position.set(ox + (rnd() - 0.5) * 1.4, h * (0.68 + l * 0.08), oz + (rnd() - 0.5) * 1.4);
      lf.rotation.set((rnd() - 0.5) * 0.9, rnd() * Math.PI, (rnd() - 0.5) * 0.9);
      g.add(lf);
    }
  }
  return addCast(g);
}

export function buildSemakProp(tex) {
  const g = new THREE.Group();
  const greens = ['#488236', '#5e9d42', '#74b450'];
  for (let i = 0; i < 6; i++) {
    const a = i * Math.PI * 2 / 6;
    const r = i === 0 ? 0 : 2.6;
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(i === 0 ? 2.6 : 1.9, 1), new THREE.MeshStandardMaterial({ color: greens[i % 3], map: tex.leaf, roughness: 0.88 }));
    m.position.set(Math.cos(a) * r, i === 0 ? 1.8 : 1.25, Math.sin(a) * r);
    m.scale.set(1.15, 0.72, 1.0); g.add(m);
  }
  const fm = new THREE.MeshStandardMaterial({ color: '#f2c642', roughness: 0.55 });
  for (const [fx, fy, fz] of [[-1.6, 2.1, 1.2], [1.4, 2.0, -0.8], [0.2, 3.1, 0.4], [-0.4, 2.2, -1.6]]) {
    const fl = new THREE.Mesh(new THREE.SphereGeometry(0.42, 8, 8), fm);
    fl.position.set(fx, fy, fz); g.add(fl);
  }
  return addCast(g);
}

export function buildFlagpoleProp(tex) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 2.0, 1.1, 8), new THREE.MeshStandardMaterial({ color: '#8f887d', map: tex.stone, roughness: 0.9 }));
  base.position.y = 0.55; g.add(base);
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.34, 15.5, 10), new THREE.MeshStandardMaterial({ color: '#6b4222', map: tex.wood, roughness: 0.82 }));
  pole.position.y = 8.4; g.add(pole);
  const fin = new THREE.Mesh(new THREE.SphereGeometry(0.55, 10, 8), new THREE.MeshStandardMaterial({ color: '#e2b048', roughness: 0.38, metalness: 0.45 }));
  fin.position.y = 16.4; g.add(fin);
  const fg = new THREE.PlaneGeometry(6.8, 3.6, 10, 2);
  const fp = fg.attributes.position;
  for (let i = 0; i < fp.count; i++) {
    const lx = fp.getX(i) + 3.4;
    fp.setZ(i, Math.sin(lx * 0.9) * 0.55 * (lx / 6.8));
  }
  fg.computeVertexNormals();
  const flag = new THREE.Mesh(fg, new THREE.MeshStandardMaterial({ color: '#b82924', side: THREE.DoubleSide, roughness: 0.72 }));
  flag.position.set(3.4, 14.0, 0); g.add(flag);
  const stripe = new THREE.Mesh(new THREE.BoxGeometry(6.4, 0.6, 0.14), new THREE.MeshStandardMaterial({ color: '#e6b848', roughness: 0.55 }));
  stripe.position.set(3.2, 14.0, 0.18); g.add(stripe);
  return addCast(g);
}

export function buildBoat(tex, era = 2, dir = 'e') {
  const g = new THREE.Group();
  const len = era === 1 ? 12.2 : era === 2 ? 13.5 : 15.0;
  const wid = era === 1 ? 3.1 : era === 2 ? 3.7 : 4.4;
  const hullCol = era === 1 ? '#6e4222' : era === 2 ? '#5d341c' : '#4a2b18';
  const trimCol = era === 1 ? '#c89242' : era === 2 ? '#d6a444' : '#e8be52';
  const roofCol = era === 1 ? '#9f5d32' : era === 2 ? '#8f3a24' : '#6e1f1c';

  const hs = new THREE.Shape();
  hs.moveTo(-len, 0);
  hs.quadraticCurveTo(-len * 0.62, wid, 0, wid * 1.04);
  hs.quadraticCurveTo(len * 0.62, wid, len * 1.04, 0);
  hs.quadraticCurveTo(len * 0.62, -wid, 0, -wid * 1.04);
  hs.quadraticCurveTo(-len * 0.62, -wid, -len, 0);
  const hGeo = new THREE.ExtrudeGeometry(hs, { depth: 2.0, bevelEnabled: true, bevelThickness: 0.32, bevelSize: 0.24, bevelSegments: 3 });
  hGeo.rotateX(Math.PI / 2);
  const hull = new THREE.Mesh(hGeo, new THREE.MeshStandardMaterial({ color: hullCol, map: tex.wood, bumpMap: tex.woodBump, bumpScale: 0.18, roughness: 0.72 }));
  hull.position.y = 2.0; g.add(hull);

  const tipMat = new THREE.MeshStandardMaterial({ color: trimCol, roughness: 0.42, metalness: 0.28 });
  for (const s of [-1, 1]) {
    const c = new THREE.CatmullRomCurve3([
      new THREE.Vector3(s * (len * 0.8), 1.5, 0),
      new THREE.Vector3(s * (len * 1.02), 2.7, 0),
      new THREE.Vector3(s * (len * 1.12), era === 3 ? 5.6 : 4.7, 0),
    ]);
    g.add(new THREE.Mesh(new THREE.TubeGeometry(c, 12, 0.42, 8, false), tipMat));
    const fin = new THREE.Mesh(new THREE.SphereGeometry(0.55, 10, 8), tipMat);
    fin.position.set(s * len * 1.12, era === 3 ? 5.8 : 4.9, 0); g.add(fin);
  }

  if (era >= 2) {
    const cLen = era === 2 ? 7.6 : 9.4;
    const arch = new THREE.CylinderGeometry(wid * 0.85, wid * 0.85, cLen, 18, 1, true, 0, Math.PI);
    arch.rotateZ(Math.PI / 2); arch.rotateX(-Math.PI / 2);
    const can = new THREE.Mesh(arch, new THREE.MeshStandardMaterial({ color: roofCol, map: era === 2 ? tex.thatch : tex.tile, side: THREE.DoubleSide, roughness: 0.86 }));
    can.position.set(-0.4, 2.3, 0); can.scale.set(1, 0.94, 1.0); g.add(can);
    if (era === 3) {
      const mast = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.36, 12.0, 8), new THREE.MeshStandardMaterial({ color: '#643d20', map: tex.bark }));
      mast.position.set(5.4, 7.6, 0); g.add(mast);
      const sail = new THREE.Mesh(new THREE.PlaneGeometry(6.8, 7.2, 6, 4), new THREE.MeshStandardMaterial({ color: '#f0e6cc', side: THREE.DoubleSide, roughness: 0.82 }));
      sail.rotation.y = Math.PI / 2; sail.position.set(5.9, 8.8, 0); g.add(sail);
    }
  } else {
    const bMat = new THREE.MeshStandardMaterial({ color: '#9c6b3c', map: tex.wood, roughness: 0.8 });
    for (const bx of [-4.6, 0, 4.6]) {
      const b = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.3, wid * 1.6), bMat);
      b.position.set(bx, 2.15, 0); g.add(b);
    }
    const bsk = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.7, 1.3, 10), new THREE.MeshStandardMaterial({ color: '#b99354', roughness: 0.88 }));
    bsk.position.set(-1.6, 2.7, 0); g.add(bsk);
  }

  const yawMap = { e: 0, w: Math.PI, s: -Math.PI / 2, n: Math.PI / 2 };
  g.rotation.y = yawMap[dir] || 0;
  return addCast(g);
}

export function buildRumahLimas(tex, era = 3, lv = 3) {
  const g = new THREE.Group();
  const isE1 = era === 1, isE3 = era === 3;
  const wallMat = isE1
    ? new THREE.MeshStandardMaterial({ color: '#b48655', map: tex.wood, bumpMap: tex.woodBump, bumpScale: 0.24, roughness: 0.82 })
    : era === 2
    ? new THREE.MeshStandardMaterial({ color: '#b85f44', map: tex.brick, roughness: 0.88 })
    : new THREE.MeshStandardMaterial({ color: '#ebe4d6', map: tex.plaster, roughness: 0.78 });
  const roofMat = isE1
    ? new THREE.MeshStandardMaterial({ color: '#944e28', map: tex.thatch, roughness: 0.92 })
    : era === 2
    ? new THREE.MeshStandardMaterial({ color: '#8f3a24', map: tex.tile, roughness: 0.82 })
    : new THREE.MeshStandardMaterial({ color: '#6b1e1c', map: tex.tile, roughness: 0.74 });
  const darkWood = new THREE.MeshStandardMaterial({ color: isE3 ? '#7c5534' : '#5b391e', map: tex.bark, roughness: 0.88 });
  const goldMat = new THREE.MeshStandardMaterial({ color: '#dfb04a', roughness: 0.36, metalness: 0.42 });
  const deckMat = new THREE.MeshStandardMaterial({ color: isE3 ? '#d8cfc0' : '#96663a', map: isE3 ? tex.stone : tex.wood, roughness: 0.80 });
  const openMat = new THREE.MeshStandardMaterial({ color: '#2b1c12', roughness: 0.9 });
  const glowMat = new THREE.MeshStandardMaterial({ color: '#ffe1a6', emissive: '#ffaf3a', emissiveIntensity: 1.0 });

  const wScale = 1.0 + (lv - 1) * 0.08;
  const deckY = 4.6;
  if (isE1) {
    for (const sx of [-5.8, -1.9, 1.9, 5.8]) {
      for (const sz of [-4.8, 0, 4.8]) {
        const p = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.52, deckY, 8), darkWood);
        p.position.set(sx * wScale, deckY / 2, sz * wScale); g.add(p);
        const f = new THREE.Mesh(new THREE.BoxGeometry(1.25, 0.55, 1.25), new THREE.MeshStandardMaterial({ color: '#8a8376', map: tex.stone }));
        f.position.set(sx * wScale, 0.27, sz * wScale); g.add(f);
      }
    }
  } else {
    const plinth = new THREE.Mesh(new THREE.BoxGeometry(14.2 * wScale, deckY, 12.2 * wScale), wallMat);
    plinth.position.y = deckY / 2; g.add(plinth);
  }

  const deck = new THREE.Mesh(new THREE.BoxGeometry(14.8 * wScale, 0.8, 12.8 * wScale), deckMat);
  deck.position.y = deckY + 0.4; g.add(deck);
  const bodyH = 5.4 + (lv - 1) * 0.9;
  const body = new THREE.Mesh(new THREE.BoxGeometry(11.4 * wScale, bodyH, 9.2 * wScale), wallMat);
  body.position.set(0, deckY + 0.8 + bodyH / 2, -0.5); g.add(body);

  if (lv >= 2) {
    const wing = new THREE.Mesh(new THREE.BoxGeometry(4.2, bodyH * 0.78, 6.2), wallMat);
    wing.position.set(7.2 * wScale, deckY + 0.8 + bodyH * 0.39, -0.8); g.add(wing);
    const wRoof = new THREE.Mesh(new THREE.ConeGeometry(4.2, 2.8, 4), roofMat);
    wRoof.rotation.y = Math.PI / 4; wRoof.position.set(7.2 * wScale, deckY + 0.8 + bodyH * 0.78 + 1.3, -0.8); g.add(wRoof);
  }

  const door = new THREE.Mesh(new THREE.BoxGeometry(2.2, 3.6, 0.35), openMat);
  door.position.set(0, deckY + 2.6, 4.6 * wScale - 0.42); g.add(door);
  for (const wx of [-3.6, 3.6]) {
    const wg = new THREE.Mesh(new THREE.BoxGeometry(1.5, 2.1, 0.35), lv >= 2 ? glowMat : openMat);
    wg.position.set(wx * wScale, deckY + 3.4, 4.6 * wScale - 0.42); g.add(wg);
  }
  for (const rx of [-4.5, 4.5]) {
    const top = new THREE.Mesh(new THREE.BoxGeometry(5.0 * wScale, 0.35, 0.35), darkWood);
    top.position.set(rx * wScale, deckY + 2.8, 6.0 * wScale); g.add(top);
    for (const px of [-2.2, 0, 2.2]) {
      const post = new THREE.Mesh(new THREE.BoxGeometry(0.42, 2.6, 0.42), darkWood);
      post.position.set((rx + px) * wScale, deckY + 1.8, 6.0 * wScale); g.add(post);
    }
  }
  for (let s = 0; s < 5; s++) {
    const st = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.8, 1.0), deckMat);
    st.position.set(0, deckY * (1 - s / 5) - 0.2, 6.6 * wScale + s * 0.75); g.add(st);
  }

  const rY = deckY + 0.8 + bodyH;
  const rW = 14.2 * wScale, rD = 7.4 * wScale;
  const slopeF = new THREE.Mesh(new THREE.BoxGeometry(rW, 0.55, rD), roofMat);
  slopeF.position.set(0, rY + 2.0, rD * 0.38 - 0.5); slopeF.rotation.x = 0.56; g.add(slopeF);
  const slopeB = new THREE.Mesh(new THREE.BoxGeometry(rW, 0.55, rD), roofMat);
  slopeB.position.set(0, rY + 2.0, -rD * 0.38 - 0.5); slopeB.rotation.x = -0.56; g.add(slopeB);
  const rCore = new THREE.Mesh(new THREE.BoxGeometry(rW * 0.9, 2.8, rD * 0.65), roofMat);
  rCore.position.set(0, rY + 1.2, -0.5); g.add(rCore);
  const ridge = new THREE.Mesh(new THREE.BoxGeometry(rW + 0.4, 0.7, 0.85), isE3 || lv === 3 ? goldMat : darkWood);
  ridge.position.set(0, rY + 4.15, -0.5); g.add(ridge);

  if (lv >= 2 || isE3) {
    const count = lv === 3 ? 7 : 3;
    for (let i = 0; i < count; i++) {
      const fx = count === 3 ? (i - 1) * (rW * 0.45) : (i - 3) * (rW * 0.155);
      const h = (i === 0 || i === count - 1) ? 1.85 : 1.1;
      const fin = new THREE.Mesh(new THREE.ConeGeometry(0.42, h, 5), isE3 || lv === 3 ? goldMat : darkWood);
      fin.position.set(fx, rY + 4.5 + h / 2, -0.5); g.add(fin);
    }
  }
  if (lv >= 2) {
    const lan = new THREE.Mesh(new THREE.SphereGeometry(0.5, 8, 8), new THREE.MeshStandardMaterial({ color: '#ffdf8c', emissive: '#ffbc48', emissiveIntensity: 2.0 }));
    lan.position.set(0, deckY + 4.2, 6.2 * wScale); g.add(lan);
  }
  return addCast(g);
}

export function createAsset(name, tex) {
  if (name === 'tree_palm') return buildPalm(tex, 1.0, 1);
  if (name === 'tree_tropical') return buildTropical(tex, 1.0, 2);
  if (name === 'resource_hutan') return buildResourceHutan(tex);
  if (name === 'prop_batu_sungai') return buildBoulderProp(tex);
  if (name === 'prop_rumpun_bambu') return buildBambooProp(tex);
  if (name === 'prop_semak_rawa') return buildSemakProp(tex);
  if (name === 'prop_tiang_bendera') return buildFlagpoleProp(tex);
  const bm = name.match(/^boat_jukung_([123])_([ewns])$/);
  if (bm) return buildBoat(tex, parseInt(bm[1], 10), bm[2]);
  const rm = name.match(/^rumah_limas_([123])(?:_lv([123]))?$/);
  if (rm) return buildRumahLimas(tex, parseInt(rm[1], 10), parseInt(rm[2] || '1', 10));
  return buildPalm(tex, 1.0, 1);
}

/**
 * Air sungai agak transparan PBR + dasar sungai bertekstur lumpur/pasir.
 * Tiang dermaga & tubuh buaya terlihat samar di bawah permukaan air.
 */
export function buildRiverWater(tex, {
  width = 280, depth = 180, waterY = -0.9, bedY = -3.8,
  color = '#247387', opacity = 0.72, zCenter = 44,
} = {}) {
  const g = new THREE.Group();
  g.name = 'river_water_group';

  // Dasar sungai (lumpur & pasir)
  const bed = new THREE.Mesh(
    new THREE.PlaneGeometry(width, depth),
    new THREE.MeshStandardMaterial({ color: '#4d4131', map: tex.stone, roughness: 0.98 })
  );
  bed.rotation.x = -Math.PI / 2;
  bed.position.set(0, bedY, zCenter);
  bed.receiveShadow = true;
  g.add(bed);

  // Permukaan air agak transparan
  const waterMat = new THREE.MeshStandardMaterial({
    color,
    transparent: true,
    opacity,
    depthWrite: false,
    roughness: 0.14,
    metalness: 0.20,
  });
  const surface = new THREE.Mesh(new THREE.PlaneGeometry(width, depth, 32, 20), waterMat);
  surface.rotation.x = -Math.PI / 2;
  surface.position.set(0, waterY, zCenter);
  surface.receiveShadow = true;
  surface.renderOrder = 2;
  g.add(surface);

  g.userData = { surface, waterMat, waterY, bedY };
  return g;
}

/**
 * Rumpun eceng gondok tepi rawa lebak / sungai.
 */
export function buildEcengGondok(tex, seed = 1) {
  const rnd = mulberry32(seed * 313);
  const g = new THREE.Group();
  const leafMat = new THREE.MeshStandardMaterial({ color: '#3f7d2e', map: tex.leaf, roughness: 0.80 });
  const flowerMat = new THREE.MeshStandardMaterial({ color: '#b48ce2', roughness: 0.55 });
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2 + rnd() * 0.4;
    const r = 0.6 + rnd() * 1.4;
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(0.65, 0.52, 0.14, 9), leafMat);
    pad.position.set(Math.cos(a) * r, 0.08, Math.sin(a) * r);
    g.add(pad);
    if (i % 2 === 0) {
      const fl = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.42, 6), flowerMat);
      fl.position.set(Math.cos(a) * r, 0.34, Math.sin(a) * r);
      g.add(fl);
    }
  }
  return addCast(g);
}

/**
 * Riak busa putih tipis di belakang/haluan perahu.
 */
export function buildBoatWake() {
  const g = new THREE.Group();
  const mat = new THREE.MeshBasicMaterial({
    color: '#e8f7fb', transparent: true, opacity: 0.34, depthWrite: false,
  });
  for (let i = 0; i < 2; i++) {
    const line = new THREE.Mesh(new THREE.PlaneGeometry(14, 0.85), mat);
    line.rotation.x = -Math.PI / 2;
    line.rotation.z = i === 0 ? 0.16 : -0.16;
    line.position.set(-10, 0.06, i === 0 ? 2.2 : -2.2);
  g.add(line);
  }
  return g;
}

/**
 * Pengatur multi-lokasi / multi-scene untuk wanvid5:
 * Hanya 1 panggung aktif yang tampil pada saat tertentu (bebas tumpang tindih antar tempat),
 * sekaligus otomatis menyesuaikan warna langit & kabut sesuai suasana lokasi.
 */
export function setLokasiAktif(scene, stages, namaAktif) {
  for (const [nama, data] of Object.entries(stages)) {
    const aktif = nama === namaAktif;
    if (data.group) data.group.visible = aktif;
    if (aktif) {
      if (data.bg && scene.background?.set) scene.background.set(data.bg);
      if (data.fog && scene.fog) {
        scene.fog.color.set(data.fog);
        if (data.fogNear != null) scene.fog.near = data.fogNear;
        if (data.fogFar != null) scene.fog.far = data.fogFar;
      }
    }
  }
}

