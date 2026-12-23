/**
 * orang_three.js — Karakter stylized 3D PBR bervariasi untuk wanvid5,
 * menyelaraskan preset KONTEKS_PAKAIAN, gender, postur, gaya_baju, bawahan,
 * penutup_kepala, dan ekspresi dari wanvid4 (aset_drone.py) ke Three.js.
 *
 * Semua kaki karakter tepat menapak di y = 0 (anti-melayang / anti-tenggelam).
 */
import * as THREE from 'three';

export const KONTEKS_PAKAIAN = {
  pilot:          { baju: '#2563eb', bawahan_w: '#1e293b', topi_w: '#0f172a', gaya_baju: 'rompi',    bawahan: 'celana', penutup: 'topi',   gender: 'laki',      postur: 'tegap' },
  teknisi:        { baju: '#ea580c', bawahan_w: '#334155', topi_w: '#facc15', gaya_baju: 'jaket',    bawahan: 'celana', penutup: 'helm',   gender: 'laki',      postur: 'standar' },
  petani:         { baju: '#166534', bawahan_w: '#3f2e1f', topi_w: '#d4a359', gaya_baju: 'petani',   bawahan: 'celana', penutup: 'caping', gender: 'laki',      postur: 'santai' },
  nelayan:        { baju: '#0f766e', bawahan_w: '#334155', topi_w: '#c89b54', gaya_baju: 'kaos',     bawahan: 'sarung', penutup: 'caping', gender: 'laki',      postur: 'tegap' },
  adat:           { baju: '#7f1d1d', bawahan_w: '#4a1d1f', topi_w: '#d4a024', gaya_baju: 'baju_adat',bawahan: 'sarung', penutup: 'tanjak', gender: 'laki',      postur: 'tegap' },
  adat_perempuan: { baju: '#9f1239', bawahan_w: '#d4a024', topi_w: '#b91c1c', gaya_baju: 'baju_adat',bawahan: 'rok',    penutup: 'hijab',  gender: 'perempuan', postur: 'ramping' },
  tetua:          { baju: '#f1f5f9', bawahan_w: '#1e293b', topi_w: '#0f172a', gaya_baju: 'kemeja',   bawahan: 'sarung', penutup: 'peci',   gender: 'laki',      postur: 'santai' },
  umkm:           { baju: '#b45309', bawahan_w: '#334155', topi_w: '#fef3c7', gaya_baju: 'celemek',  bawahan: 'celana', penutup: 'hijab',  gender: 'perempuan', postur: 'standar' },
  warga:          { baju: '#0284c7', bawahan_w: '#374151', topi_w: '#1f2937', gaya_baju: 'kaos',     bawahan: 'celana', penutup: 'rambut', gender: 'laki',      postur: 'standar' },
  wisatawan:      { baju: '#f59e0b', bawahan_w: '#1e3a8a', topi_w: '#f8fafc', gaya_baju: 'hoodie',   bawahan: 'celana', penutup: 'topi',   gender: 'perempuan', postur: 'ramping' },
  resmi:          { baju: '#1e293b', bawahan_w: '#0f172a', topi_w: '#0f172a', gaya_baju: 'kemeja',   bawahan: 'celana', penutup: 'peci',   gender: 'laki',      postur: 'tegap' },
};

function addShadow(obj) {
  obj.traverse((c) => {
    if (c.isMesh) { c.castShadow = true; c.receiveShadow = true; }
  });
  return obj;
}

/**
 * Buat karakter 3D PBR dengan titik tumpu tepat di y = 0 (telapak kaki).
 * @param {object} opts - { konteks, gender, postur, gaya_baju, bawahan, penutup, ekspresi, baju, bawahan_w, topi_w, kulit, skala }
 */
export function buatOrang(opts = {}) {
  const ctxKey = opts.konteks || 'warga';
  const preset = KONTEKS_PAKAIAN[ctxKey] || KONTEKS_PAKAIAN.warga;
  const gender = opts.gender || preset.gender || 'laki';
  const postur = opts.postur || preset.postur || 'standar';
  const gayaBaju = opts.gaya_baju || preset.gaya_baju || 'kaos';
  const bawahan = opts.bawahan || preset.bawahan || 'celana';
  const penutup = opts.penutup || preset.penutup || 'rambut';
  const ekspresi = opts.ekspresi || 'senang';
  const skala = opts.skala ?? 1.0;

  const skinCol = opts.kulit || '#d4a373';
  const shirtCol = opts.baju || preset.baju;
  const pantCol = opts.bawahan_w || preset.bawahan_w;
  const hatCol = opts.topi_w || preset.topi_w;

  const g = new THREE.Group();
  g.name = `orang_${ctxKey}`;

  const skinMat = new THREE.MeshStandardMaterial({ color: skinCol, roughness: 0.72 });
  const shirtMat = new THREE.MeshStandardMaterial({ color: shirtCol, roughness: 0.78 });
  const pantMat = new THREE.MeshStandardMaterial({ color: pantCol, roughness: 0.85 });
  const hatMat = new THREE.MeshStandardMaterial({ color: hatCol, roughness: 0.65 });
  const goldMat = new THREE.MeshStandardMaterial({ color: '#e5b84b', roughness: 0.35, metalness: 0.55 });
  const shoeMat = new THREE.MeshStandardMaterial({ color: '#1f2937', roughness: 0.62 });
  const darkMat = new THREE.MeshStandardMaterial({ color: '#111827', roughness: 0.5 });

  // Lebar bahu sesuai postur & gender
  const wMul = postur === 'tegap' ? 1.12 : postur === 'ramping' ? 0.88 : 1.0;
  const gMul = gender === 'perempuan' ? 0.92 : 1.0;
  const torsoW = 0.82 * wMul * gMul;
  const torsoH = 0.98;
  const torsoD = 0.46;

  // Kaki & Sepatu (menapak persis di y = 0)
  const legL = new THREE.Group();
  const legR = new THREE.Group();
  legL.position.set(-0.20, 0.96, 0);
  legR.position.set(0.20, 0.96, 0);

  if (bawahan === 'sarung' || bawahan === 'rok') {
    const skirt = new THREE.Mesh(
      new THREE.CylinderGeometry(torsoW * 0.48, torsoW * 0.58, 0.86, 12),
      pantMat
    );
    skirt.position.set(0, 0.53, 0);
    g.add(skirt);
    if (gayaBaju === 'baju_adat') {
      const trim = new THREE.Mesh(new THREE.TorusGeometry(torsoW * 0.57, 0.03, 6, 16), goldMat);
      trim.rotation.x = Math.PI / 2;
      trim.position.set(0, 0.14, 0);
      g.add(trim);
    }
    for (const [grp] of [[legL], [legR]]) {
      const shoe = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.14, 0.42), shoeMat);
      shoe.position.set(0, -0.89, 0.06);
      grp.add(shoe);
    }
  } else {
    for (const grp of [legL, legR]) {
      const leg = new THREE.Mesh(new THREE.CapsuleGeometry(0.145, 0.58, 4, 8), pantMat);
      leg.position.set(0, -0.44, 0);
      grp.add(leg);
      const shoe = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.16, 0.44), shoeMat);
      shoe.position.set(0, -0.88, 0.07);
      grp.add(shoe);
    }
  }
  g.add(legL, legR);

  // Badan (torso)
  const torso = new THREE.Mesh(new THREE.BoxGeometry(torsoW, torsoH, torsoD), shirtMat);
  torso.position.set(0, 0.96 + torsoH / 2, 0);
  g.add(torso);

  // Aksen pakaian
  if (gayaBaju === 'rompi' || gayaBaju === 'celemek') {
    const vestCol = gayaBaju === 'rompi' ? '#f59e0b' : '#fef3c7';
    const vest = new THREE.Mesh(
      new THREE.BoxGeometry(torsoW * 0.90, torsoH * 0.88, torsoD + 0.04),
      new THREE.MeshStandardMaterial({ color: vestCol, roughness: 0.72 })
    );
    vest.position.set(0, 0.96 + torsoH * 0.47, 0.01);
    g.add(vest);
  } else if (gayaBaju === 'baju_adat') {
    const sash = new THREE.Mesh(new THREE.BoxGeometry(torsoW * 0.24, torsoH * 1.02, torsoD + 0.05), goldMat);
    sash.position.set(0, 0.96 + torsoH / 2, 0.01);
    sash.rotation.z = 0.35;
    g.add(sash);
  } else if (gayaBaju === 'kemeja' || gayaBaju === 'jaket') {
    const collar = new THREE.Mesh(new THREE.BoxGeometry(torsoW * 0.42, 0.10, torsoD + 0.04), darkMat);
    collar.position.set(0, 0.96 + torsoH - 0.02, 0.01);
    g.add(collar);
  }

  // Lengan kiri & kanan (pivot di bahu)
  const armL = new THREE.Group();
  const armR = new THREE.Group();
  armL.position.set(-(torsoW / 2 + 0.14), 0.96 + torsoH - 0.10, 0);
  armR.position.set(torsoW / 2 + 0.14, 0.96 + torsoH - 0.10, 0);
  for (const grp of [armL, armR]) {
    const sleeve = new THREE.Mesh(new THREE.CapsuleGeometry(0.115, 0.48, 4, 8), shirtMat);
    sleeve.position.set(0, -0.32, 0);
    grp.add(sleeve);
    const hand = new THREE.Mesh(new THREE.SphereGeometry(0.115, 8, 8), skinMat);
    hand.position.set(0, -0.66, 0);
    grp.add(hand);
  }
  g.add(armL, armR);

  // Kepala & leher (pivot di leher)
  const headGrp = new THREE.Group();
  headGrp.position.set(0, 0.96 + torsoH + 0.06, 0);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.15, 0.16, 8), skinMat);
  neck.position.y = 0.02;
  headGrp.add(neck);
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.32, 14, 12), skinMat);
  head.position.y = 0.36;
  head.scale.set(0.95, 1.02, 0.96);
  headGrp.add(head);

  // Mata & mulut sederhana sesuai ekspresi
  for (const ex of [-0.11, 0.11]) {
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.036, 8, 8), darkMat);
    eye.position.set(ex, 0.39, 0.285);
    headGrp.add(eye);
  }
  const mouthW = ekspresi === 'kaget' ? 0.08 : 0.15;
  const mouthH = ekspresi === 'kaget' ? 0.07 : 0.03;
  const mouthCol = ekspresi === 'senang' || ekspresi === 'bangga' ? '#7f1d1d' : '#4b2c20';
  const mouth = new THREE.Mesh(
    new THREE.BoxGeometry(mouthW, mouthH, 0.02),
    new THREE.MeshStandardMaterial({ color: mouthCol, roughness: 0.7 })
  );
  mouth.position.set(0, 0.26, 0.295);
  headGrp.add(mouth);

  // Penutup kepala
  if (penutup === 'caping') {
    const cone = new THREE.Mesh(new THREE.ConeGeometry(0.62, 0.28, 16), hatMat);
    cone.position.y = 0.68;
    headGrp.add(cone);
  } else if (penutup === 'peci') {
    const peci = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.30, 0.20, 14), hatMat);
    peci.position.y = 0.60;
    headGrp.add(peci);
  } else if (penutup === 'tanjak') {
    const tj = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.31, 0.24, 6), hatMat);
    tj.position.y = 0.62;
    headGrp.add(tj);
    const crest = new THREE.Mesh(new THREE.ConeGeometry(0.18, 0.28, 4), goldMat);
    crest.position.set(0, 0.78, 0.08);
    crest.rotation.x = -0.35;
    headGrp.add(crest);
  } else if (penutup === 'hijab') {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.355, 14, 10, 0, Math.PI * 2, 0, Math.PI * 0.72), hatMat);
    dome.position.set(0, 0.38, -0.02);
    headGrp.add(dome);
    const drape = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.36, 0.32, 12), hatMat);
    drape.position.set(0, 0.14, -0.03);
    headGrp.add(drape);
  } else if (penutup === 'topi' || penutup === 'helm') {
    const cap = new THREE.Mesh(new THREE.SphereGeometry(0.33, 14, 8, 0, Math.PI * 2, 0, Math.PI * 0.55), hatMat);
    cap.position.y = 0.44;
    headGrp.add(cap);
    const visor = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.04, 0.28), hatMat);
    visor.position.set(0, 0.48, 0.28);
    headGrp.add(visor);
  } else {
    const hair = new THREE.Mesh(new THREE.SphereGeometry(0.33, 12, 8, 0, Math.PI * 2, 0, Math.PI * 0.58), darkMat);
    hair.position.set(0, 0.40, -0.02);
    headGrp.add(hair);
  }
  g.add(headGrp);

  g.scale.setScalar(skala);
  g.userData = { armL, armR, legL, legR, headGrp, baseScale: skala };
  return addShadow(g);
}

/**
 * Animasi pose karakter halus (jalan, lambaikan tangan, menoleh, napas lembut).
 */
export function poseOrang(orang, {
  armL = 0.08, armR = -0.08,
  jalan = 0.0, t = 0.0,
  kepalaYaw = 0.0, kepalaPitch = 0.0,
} = {}) {
  const u = orang.userData || {};
  const swing = jalan > 0 ? Math.sin(t * 4.5) * 0.45 * jalan : Math.sin(t * 1.4) * 0.04;
  if (u.armL) u.armL.rotation.x = armL + swing;
  if (u.armR) u.armR.rotation.x = armR - swing;
  if (u.legL) u.legL.rotation.x = -swing * 0.8;
  if (u.legR) u.legR.rotation.x = swing * 0.8;
  if (u.headGrp) {
    u.headGrp.rotation.y = kepalaYaw + Math.sin(t * 0.9) * 0.05;
    u.headGrp.rotation.x = kepalaPitch;
  }
}
