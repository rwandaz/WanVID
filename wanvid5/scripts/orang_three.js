/**
 * orang_three.js — Karakter stylized 3D PBR detail & ekspresif untuk wanvid5.
 * Menyelaraskan preset KONTEKS_PAKAIAN, gender, postur, gaya_baju, bawahan,
 * penutup_kepala, dan ekspresi dari wanvid4 (aset_drone.py) ke Three.js.
 *
 * Fitur detail & ekspresi:
 *   - Torso membulat proporsional (bahu halus, sabuk & gesper metalik, kerah, saku, lencana/reflektor)
 *   - Wajah ekspresif berlapis: sclera putih, iris cokelat, pupil, catchlight, alis artikulasi,
 *     telinga, hidung halus, rona pipi hangat, dan mulut melengkung sesuai ekspresi
 *     (senang, bangga, kaget, fokus, serius, cemas)
 *   - Kedipan mata otomatis & napas halus di poseOrang()
 *   - Tangan dengan pergelangan/manset & ibu jari, sepatu sneaker/boot bersol putih
 *   - Semua kaki tepat menapak di y = 0 (anti-melayang / anti-tenggelam)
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
    if (c.isMesh) {
      c.castShadow = !c.userData?.noShadow;
      c.receiveShadow = !c.userData?.noShadow;
    }
  });
  return obj;
}

function roundedBox(w, h, d, r, mat) {
  const rr = Math.min(r, w * 0.42, h * 0.42, d * 0.42);
  const hw = w / 2 - rr;
  const hh = h / 2 - rr;
  const s = new THREE.Shape();
  s.moveTo(-hw, -hh - rr);
  s.lineTo(hw, -hh - rr);
  s.quadraticCurveTo(hw + rr, -hh - rr, hw + rr, -hh);
  s.lineTo(hw + rr, hh);
  s.quadraticCurveTo(hw + rr, hh + rr, hw, hh + rr);
  s.lineTo(-hw, hh + rr);
  s.quadraticCurveTo(-hw - rr, hh + rr, -hw - rr, hh);
  s.lineTo(-hw - rr, -hh);
  s.quadraticCurveTo(-hw - rr, -hh - rr, -hw, -hh - rr);
  const geo = new THREE.ExtrudeGeometry(s, {
    depth: Math.max(0.01, d - rr * 2),
    bevelEnabled: true,
    bevelThickness: rr,
    bevelSize: rr * 0.14,
    bevelSegments: 3,
    curveSegments: 8,
  });
  geo.center();
  return new THREE.Mesh(geo, mat);
}

/** Sepatu sneaker/boot stylized bersol karet putih (tapak tepat di y = -0.96 dari pivot pinggul). */
function buildShoe(shoeMat, soleMat) {
  const g = new THREE.Group();
  const sole = roundedBox(0.29, 0.06, 0.46, 0.02, soleMat);
  sole.position.set(0, -0.93, 0.07);
  const upper = roundedBox(0.265, 0.13, 0.41, 0.045, shoeMat);
  upper.position.set(0, -0.85, 0.06);
  const toe = new THREE.Mesh(new THREE.SphereGeometry(0.128, 12, 8), shoeMat);
  toe.scale.set(1.0, 0.56, 1.12);
  toe.position.set(0, -0.86, 0.21);
  g.add(sole, upper, toe);
  return g;
}

/**
 * Buat karakter 3D PBR detail & ekspresif dengan titik tumpu tepat di y = 0.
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

  const skinCol = opts.kulit || '#d9a679';
  const shirtCol = opts.baju || preset.baju;
  const pantCol = opts.bawahan_w || preset.bawahan_w;
  const hatCol = opts.topi_w || preset.topi_w;

  const g = new THREE.Group();
  g.name = `orang_${ctxKey}`;

  const skinMat = new THREE.MeshStandardMaterial({ color: skinCol, roughness: 0.64 });
  const shirtMat = new THREE.MeshStandardMaterial({ color: shirtCol, roughness: 0.72 });
  const pantMat = new THREE.MeshStandardMaterial({ color: pantCol, roughness: 0.80 });
  const hatMat = new THREE.MeshStandardMaterial({ color: hatCol, roughness: 0.52 });
  const goldMat = new THREE.MeshStandardMaterial({ color: '#e5b84b', roughness: 0.28, metalness: 0.68 });
  const silverMat = new THREE.MeshStandardMaterial({ color: '#cbd5e1', roughness: 0.25, metalness: 0.80 });
  const shoeMat = new THREE.MeshStandardMaterial({ color: '#1e293b', roughness: 0.58 });
  const soleMat = new THREE.MeshStandardMaterial({ color: '#f1f5f9', roughness: 0.75 });
  const darkMat = new THREE.MeshStandardMaterial({ color: '#111827', roughness: 0.45 });
  const hairMat = new THREE.MeshStandardMaterial({ color: '#1f1a17', roughness: 0.78 });
  const blushMat = new THREE.MeshStandardMaterial({ color: '#f4847a', transparent: true, opacity: 0.34, roughness: 0.9 });
  const whiteMat = new THREE.MeshStandardMaterial({ color: '#f8fafc', roughness: 0.3 });
  const irisMat = new THREE.MeshStandardMaterial({ color: '#3b2416', roughness: 0.2 });

  const wMul = postur === 'tegap' ? 1.12 : postur === 'ramping' ? 0.88 : 1.0;
  const gMul = gender === 'perempuan' ? 0.92 : 1.0;
  const torsoW = 0.84 * wMul * gMul;
  const torsoH = 0.96;
  const torsoD = 0.48;

  // ---------------- Kaki & Sepatu (menapak persis di y = 0) ----------------
  const legL = new THREE.Group();
  const legR = new THREE.Group();
  legL.position.set(-0.20, 0.96, 0);
  legR.position.set(0.20, 0.96, 0);

  if (bawahan === 'sarung' || bawahan === 'rok') {
    const skirt = new THREE.Mesh(
      new THREE.CylinderGeometry(torsoW * 0.47, torsoW * 0.59, 0.86, 18),
      pantMat
    );
    skirt.position.set(0, 0.53, 0);
    g.add(skirt);
    if (gayaBaju === 'baju_adat') {
      const trim = new THREE.Mesh(new THREE.TorusGeometry(torsoW * 0.57, 0.032, 8, 24), goldMat);
      trim.rotation.x = Math.PI / 2;
      trim.position.set(0, 0.14, 0);
      g.add(trim);
    }
    legL.add(buildShoe(shoeMat, soleMat));
    legR.add(buildShoe(shoeMat, soleMat));
  } else {
    for (const grp of [legL, legR]) {
      const leg = new THREE.Mesh(new THREE.CapsuleGeometry(0.142, 0.56, 8, 14), pantMat);
      leg.position.set(0, -0.44, 0);
      grp.add(leg);
      const cuff = new THREE.Mesh(new THREE.CylinderGeometry(0.148, 0.148, 0.07, 14), pantMat);
      cuff.position.set(0, -0.75, 0);
      grp.add(cuff);
      grp.add(buildShoe(shoeMat, soleMat));
    }
  }
  g.add(legL, legR);

  // ---------------- Badan (Torso membulat + detail pakaian) ----------------
  const bodyGrp = new THREE.Group();
  const torso = roundedBox(torsoW, torsoH, torsoD, 0.14, shirtMat);
  torso.position.set(0, 0.96 + torsoH / 2, 0);
  bodyGrp.add(torso);

  // Sabuk + gesper metalik
  const belt = roundedBox(torsoW + 0.04, 0.10, torsoD + 0.04, 0.02, darkMat);
  belt.position.set(0, 1.03, 0);
  const buckle = roundedBox(0.16, 0.11, 0.06, 0.015, silverMat);
  buckle.position.set(0, 1.03, torsoD / 2 + 0.02);
  bodyGrp.add(belt, buckle);

  // Detail gaya baju
  if (gayaBaju === 'rompi' || gayaBaju === 'celemek') {
    const vestCol = gayaBaju === 'rompi' ? '#f59e0b' : '#fef3c7';
    const vestMat = new THREE.MeshStandardMaterial({ color: vestCol, roughness: 0.65 });
    const vest = roundedBox(torsoW * 0.90, torsoH * 0.78, torsoD + 0.045, 0.08, vestMat);
    vest.position.set(0, 1.48, 0.005);
    bodyGrp.add(vest);
    if (gayaBaju === 'rompi') {
      // Strip reflektor ganda + lencana dada
      const stripeMat = new THREE.MeshStandardMaterial({ color: '#fef08a', emissive: '#facc15', emissiveIntensity: 0.3, roughness: 0.3 });
      for (const sy of [1.26, 1.42]) {
        const st = new THREE.Mesh(new THREE.BoxGeometry(torsoW * 0.92, 0.048, torsoD + 0.056), stripeMat);
        st.position.set(0, sy, 0.005);
        bodyGrp.add(st);
      }
      const badge = roundedBox(0.15, 0.18, 0.04, 0.01, whiteMat);
      badge.position.set(torsoW * 0.22, 1.66, torsoD / 2 + 0.032);
      bodyGrp.add(badge);
    }
  } else if (gayaBaju === 'jaket') {
    // Ritsleting tengah + strip reflektor bahu + kerah tinggi + saku dada
    const zip = new THREE.Mesh(new THREE.BoxGeometry(0.042, torsoH * 0.84, 0.04), silverMat);
    zip.position.set(0, 1.46, torsoD / 2 + 0.012);
    const refMat = new THREE.MeshStandardMaterial({ color: '#fde047', emissive: '#facc15', emissiveIntensity: 0.35, roughness: 0.28 });
    const refBand = new THREE.Mesh(new THREE.BoxGeometry(torsoW + 0.03, 0.055, torsoD + 0.032), refMat);
    refBand.position.set(0, 1.32, 0.005);
    const pocket = roundedBox(0.20, 0.16, 0.04, 0.015, darkMat);
    pocket.position.set(-torsoW * 0.23, 1.62, torsoD / 2 + 0.018);
    const collar = roundedBox(torsoW * 0.56, 0.14, torsoD * 0.72, 0.04, darkMat);
    collar.position.set(0, 1.94, -0.02);
    bodyGrp.add(zip, refBand, pocket, collar);
  } else if (gayaBaju === 'baju_adat') {
    const sash = roundedBox(torsoW * 0.22, torsoH * 0.96, torsoD + 0.05, 0.03, goldMat);
    sash.position.set(0, 0.96 + torsoH / 2, 0.01);
    sash.rotation.z = 0.35;
    bodyGrp.add(sash);
  } else if (gayaBaju === 'kemeja') {
    const collar = roundedBox(torsoW * 0.52, 0.12, torsoD * 0.72, 0.03, whiteMat);
    collar.position.set(0, 1.92, -0.01);
    bodyGrp.add(collar);
  } else if (gayaBaju === 'hoodie') {
    const hood = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.08, 8, 18), shirtMat);
    hood.rotation.x = Math.PI / 2 - 0.35;
    hood.position.set(0, 1.90, -0.06);
    bodyGrp.add(hood);
  }
  g.add(bodyGrp);

  // ---------------- Lengan & Tangan Detail (pivot di bahu) ----------------
  const armL = new THREE.Group();
  const armR = new THREE.Group();
  armL.position.set(-(torsoW / 2 + 0.12), 1.78, 0);
  armR.position.set(torsoW / 2 + 0.12, 1.78, 0);
  for (const [grp, s] of [[armL, -1], [armR, 1]]) {
    const shoulder = new THREE.Mesh(new THREE.SphereGeometry(0.132, 12, 10), shirtMat);
    grp.add(shoulder);
    const sleeve = new THREE.Mesh(new THREE.CapsuleGeometry(0.112, 0.44, 8, 14), shirtMat);
    sleeve.position.set(0, -0.28, 0);
    grp.add(sleeve);
    const cuff = new THREE.Mesh(new THREE.CylinderGeometry(0.106, 0.098, 0.08, 14), darkMat);
    cuff.position.set(0, -0.52, 0);
    grp.add(cuff);
    const hand = new THREE.Mesh(new THREE.SphereGeometry(0.106, 12, 10), skinMat);
    hand.scale.set(0.95, 1.12, 0.78);
    hand.position.set(0, -0.63, 0.01);
    const thumb = new THREE.Mesh(new THREE.CapsuleGeometry(0.032, 0.055, 6, 8), skinMat);
    thumb.position.set(-s * 0.088, -0.60, 0.04);
    thumb.rotation.z = s * 0.55;
    grp.add(hand, thumb);
  }
  g.add(armL, armR);

  // ---------------- Kepala & Wajah Ekspresif ----------------
  const headGrp = new THREE.Group();
  headGrp.position.set(0, 1.98, 0);

  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.125, 0.15, 0.18, 14), skinMat);
  neck.position.y = 0.02;
  headGrp.add(neck);

  const head = new THREE.Mesh(new THREE.SphereGeometry(0.335, 22, 18), skinMat);
  head.position.y = 0.36;
  head.scale.set(0.96, 1.03, 0.96);
  headGrp.add(head);

  // Telinga kiri & kanan
  for (const ex of [-0.315, 0.315]) {
    const ear = new THREE.Mesh(new THREE.SphereGeometry(0.072, 10, 10), skinMat);
    ear.scale.set(0.55, 1.05, 0.85);
    ear.position.set(ex, 0.36, -0.01);
    headGrp.add(ear);
  }

  // Hidung halus
  const nose = new THREE.Mesh(new THREE.SphereGeometry(0.042, 10, 8), skinMat);
  nose.scale.set(0.9, 0.82, 1.25);
  nose.position.set(0, 0.33, 0.32);
  headGrp.add(nose);

  // Rona pipi hangat (blush)
  for (const bx of [-0.18, 0.18]) {
    const cheek = new THREE.Mesh(new THREE.CircleGeometry(0.056, 14), blushMat);
    cheek.position.set(bx, 0.30, 0.275);
    cheek.rotation.y = bx < 0 ? -0.45 : 0.45;
    cheek.userData.noShadow = true;
    headGrp.add(cheek);
  }

  // Mata berlapis (sclera + iris + pupil + catchlight)
  const eyeGrps = [];
  for (const ex of [-0.118, 0.118]) {
    const eGrp = new THREE.Group();
    eGrp.position.set(ex, 0.395, 0.278);

    const sclera = new THREE.Mesh(new THREE.SphereGeometry(0.056, 14, 12), whiteMat);
    sclera.scale.set(1.0, 1.08, 0.45);
    const iris = new THREE.Mesh(new THREE.SphereGeometry(0.036, 12, 10), irisMat);
    iris.scale.set(1.0, 1.08, 0.45);
    iris.position.set(0, 0, 0.018);
    const pupil = new THREE.Mesh(new THREE.SphereGeometry(0.021, 10, 8), darkMat);
    pupil.scale.set(1.0, 1.05, 0.4);
    pupil.position.set(0, 0, 0.030);
    const glint = new THREE.Mesh(
      new THREE.CircleGeometry(0.012, 10),
      new THREE.MeshBasicMaterial({ color: '#ffffff' })
    );
    glint.position.set(-0.012, 0.016, 0.039);
    glint.userData.noShadow = true;

    eGrp.add(sclera, iris, pupil, glint);
    headGrp.add(eGrp);
    eyeGrps.push(eGrp);
  }

  // Alis ekspresif (pivot di tengah masing-masing alis)
  const browCfg = {
    senang: { y: 0.485, rz: 0.10 },
    bangga: { y: 0.495, rz: 0.14 },
    kaget:  { y: 0.525, rz: 0.20 },
    fokus:  { y: 0.468, rz: -0.18 },
    serius: { y: 0.465, rz: -0.22 },
    cemas:  { y: 0.490, rz: 0.26 },
  }[ekspresi] || { y: 0.485, rz: 0.10 };

  const browL = roundedBox(0.115, 0.028, 0.03, 0.01, hairMat);
  browL.position.set(-0.122, browCfg.y, 0.292);
  browL.rotation.z = browCfg.rz;
  const browR = roundedBox(0.115, 0.028, 0.03, 0.01, hairMat);
  browR.position.set(0.122, browCfg.y, 0.292);
  browR.rotation.z = -browCfg.rz;
  headGrp.add(browL, browR);

  // Mulut melengkung sesuai ekspresi
  const mouthMat = new THREE.MeshStandardMaterial({ color: '#6b1e1e', roughness: 0.55 });
  let mouth;
  if (ekspresi === 'kaget') {
    mouth = new THREE.Mesh(new THREE.TorusGeometry(0.042, 0.014, 8, 16), mouthMat);
    mouth.position.set(0, 0.23, 0.305);
  } else if (ekspresi === 'fokus' || ekspresi === 'serius') {
    mouth = roundedBox(0.12, 0.022, 0.025, 0.01, mouthMat);
    mouth.position.set(0, 0.235, 0.305);
  } else if (ekspresi === 'cemas') {
    mouth = new THREE.Mesh(new THREE.TorusGeometry(0.068, 0.015, 8, 16, Math.PI), mouthMat);
    mouth.position.set(0, 0.20, 0.302);
  } else {
    // Senyum hangat / bangga
    mouth = new THREE.Group();
    const arc = new THREE.Mesh(new THREE.TorusGeometry(0.078, 0.016, 8, 18, Math.PI), mouthMat);
    arc.rotation.z = Math.PI;
    arc.position.set(0, 0.258, 0.302);
    mouth.add(arc);
    if (ekspresi === 'senang' || ekspresi === 'bangga') {
      const teeth = new THREE.Mesh(new THREE.BoxGeometry(0.095, 0.022, 0.016), whiteMat);
      teeth.position.set(0, 0.238, 0.298);
      mouth.add(teeth);
    }
  }
  headGrp.add(mouth);

  // ---------------- Rambut & Penutup Kepala Detail ----------------
  if (penutup !== 'hijab') {
    const backHair = new THREE.Mesh(new THREE.SphereGeometry(0.34, 18, 12, 0, Math.PI * 2, 0, Math.PI * 0.62), hairMat);
    backHair.position.set(0, 0.39, -0.04);
    backHair.rotation.x = -0.35;
    headGrp.add(backHair);
  }

  if (penutup === 'caping') {
    const cone = new THREE.Mesh(new THREE.ConeGeometry(0.64, 0.28, 20), hatMat);
    cone.position.y = 0.70;
    headGrp.add(cone);
  } else if (penutup === 'peci') {
    const peci = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.31, 0.21, 20), hatMat);
    peci.position.y = 0.61;
    headGrp.add(peci);
  } else if (penutup === 'tanjak') {
    const tj = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.32, 0.24, 6), hatMat);
    tj.position.y = 0.63;
    const crest = new THREE.Mesh(new THREE.ConeGeometry(0.18, 0.28, 4), goldMat);
    crest.position.set(0, 0.79, 0.08);
    crest.rotation.x = -0.35;
    headGrp.add(tj, crest);
  } else if (penutup === 'hijab') {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.365, 20, 14, 0, Math.PI * 2, 0, Math.PI * 0.74), hatMat);
    dome.position.set(0, 0.38, -0.02);
    const drape = new THREE.Mesh(new THREE.CylinderGeometry(0.29, 0.37, 0.34, 16), hatMat);
    drape.position.set(0, 0.14, -0.03);
    headGrp.add(dome, drape);
  } else if (penutup === 'helm') {
    // Helm keselamatan proyek rounded dengan tulang punggung atas & visor melengkung (tinggi aman di atas alis)
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.365, 22, 14, 0, Math.PI * 2, 0, Math.PI * 0.54), hatMat);
    dome.position.y = 0.50;
    const ridge = roundedBox(0.11, 0.08, 0.56, 0.03, hatMat);
    ridge.position.set(0, 0.83, -0.01);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.026, 8, 28), hatMat);
    rim.rotation.x = Math.PI / 2;
    rim.position.y = 0.55;
    const visor = roundedBox(0.46, 0.035, 0.24, 0.015, hatMat);
    visor.position.set(0, 0.55, 0.31);
    visor.rotation.x = 0.14;
    headGrp.add(dome, ridge, rim, visor);
  } else if (penutup === 'topi') {
    // Topi baseball modern dengan visor melengkung & kancing atas (tinggi aman di atas alis)
    const cap = new THREE.Mesh(new THREE.SphereGeometry(0.35, 20, 14, 0, Math.PI * 2, 0, Math.PI * 0.54), hatMat);
    cap.position.y = 0.51;
    const btn = new THREE.Mesh(new THREE.SphereGeometry(0.038, 10, 8), hatMat);
    btn.position.set(0, 0.86, 0);
    const visor = roundedBox(0.46, 0.034, 0.30, 0.016, hatMat);
    visor.position.set(0, 0.56, 0.31);
    visor.rotation.x = 0.10;
    headGrp.add(cap, btn, visor);
  }
  g.add(headGrp);

  g.scale.setScalar(skala);
  g.userData = {
    armL, armR, legL, legR, headGrp, bodyGrp,
    eyeGrps, browL, browR, browBaseY: browCfg.y, baseScale: skala,
  };
  return addShadow(g);
}

/**
 * Animasi pose karakter halus & hidup (jalan, lambaikan tangan, napas, kedip mata, alis).
 */
export function poseOrang(orang, {
  armL = 0.08, armR = -0.08,
  jalan = 0.0, t = 0.0,
  kepalaYaw = 0.0, kepalaPitch = 0.0, kepalaRoll = 0.0,
} = {}) {
  const u = orang.userData || {};
  const swing = jalan > 0 ? Math.sin(t * 4.5) * 0.45 * jalan : Math.sin(t * 1.4) * 0.04;
  if (u.armL) u.armL.rotation.x = armL + swing;
  if (u.armR) u.armR.rotation.x = armR - swing;
  if (u.legL) u.legL.rotation.x = -swing * 0.8;
  if (u.legR) u.legR.rotation.x = swing * 0.8;
  if (u.bodyGrp) {
    // Napas halus di dada
    const breathe = 1.0 + Math.sin(t * 2.1) * 0.012;
    u.bodyGrp.scale.set(1.0, breathe, 1.0);
  }
  if (u.headGrp) {
    u.headGrp.rotation.y = kepalaYaw + Math.sin(t * 0.9) * 0.05;
    u.headGrp.rotation.x = kepalaPitch + Math.sin(t * 1.6) * 0.02;
    u.headGrp.rotation.z = kepalaRoll + Math.sin(t * 0.7) * 0.025;
  }
  // Kedip mata alami tiap ~3.8 detik
  if (Array.isArray(u.eyeGrps)) {
    const phase = (t + (orang.id % 5) * 0.73) % 3.8;
    const blink = phase > 3.66 ? 0.14 : 1.0;
    for (const e of u.eyeGrps) e.scale.y = blink;
  }
  // Gerak alis halus
  if (u.browL && u.browR && u.browBaseY != null) {
    const bob = Math.sin(t * 1.8) * 0.008;
    u.browL.position.y = u.browBaseY + bob;
    u.browR.position.y = u.browBaseY + bob;
  }
}
