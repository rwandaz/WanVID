/**
 * aset_drone_three.js — Model drone lipat 3D PBR presisi tinggi untuk wanvid5
 * (selaras penuh dengan standar ARM_SPECS, sensor depan, gimbal 3-axis 1-kamera,
 * tutup gimbal kubah, Smart Controller 2 antena, & landing pad dari wanvid4/aset_drone.py).
 *
 * Fitur visual PBR ditingkatkan:
 *   - Fuselage aerodinamis sculpted (bahu melengkung, hidung meruncing, panel seam, ventilasi samping)
 *   - Visor gelap ter-recess dengan 2 sensor depan bulat ganda + ring metalik
 *   - Baterai flush 4-LED segmen + alur grip belakang
 *   - Lengan komposit meruncing (tapered) dengan engsel knuckle & pod motor terintegrasi
 *   - Motor brushless outrunner (LatheGeometry bell chamfered + ring koil tembaga + baut + hub)
 *   - Baling-baling airfoil melengkung & terpuntir (pitch twist) dengan strip ujung oranye tajam
 *   - Gimbal CNC 3-axis lengkap (plat damper 4 bola karet, L-yoke lengkung, lensa multi-layer + coating biru)
 *   - Tutup gimbal kubah polikarbonat pas di kamera + rim highlight + klip snap-latch ramping
 */
import * as THREE from 'three';

export const ARM_SPECS = {
  // Tiga aturan lipat standar (Three.js right-handed +Y up, Euler 'YXZ'):
  //  - fl/fr (depan): engsel dilipat ke BELAKANG sejajar bodi (motor tetap menghadap ATAS)
  //  - rl/rr (belakang): diputar ke DEPAN + twist rx=±180° sehingga motor menghadap BAWAH
  fl: { piv: [-0.42, 0.04, 0.44], len: 1.12, angOpen: 30, angFold: -90, rxFold: 0, yFold: 0.07, xFold: -0.58, zFold: 0.48, leg: true },
  fr: { piv: [0.42, 0.04, 0.44], len: 1.12, angOpen: -30, angFold: 90, rxFold: 0, yFold: 0.07, xFold: 0.58, zFold: 0.48, leg: true },
  rl: { piv: [-0.42, -0.05, -0.44], len: 1.06, angOpen: -32, angFold: 90, rxFold: 180, yFold: -0.05, xFold: -0.58, zFold: -0.48, leg: false },
  rr: { piv: [0.42, -0.05, -0.44], len: 1.06, angOpen: 32, angFold: -90, rxFold: -180, yFold: -0.05, xFold: 0.58, zFold: -0.48, leg: false },
};

const DEG = Math.PI / 180;
const easeHalus = (t) => {
  const x = Math.max(0, Math.min(1, t));
  return x * x * (3 - 2 * x);
};

function addShadow(obj) {
  obj.traverse((c) => {
    if (c.isMesh) {
      const ns = Boolean(c.userData?.noShadow);
      c.castShadow = !ns;
      c.receiveShadow = !ns;
    }
  });
  return obj;
}

function rgb(r, g, b) {
  return new THREE.Color(r / 255, g / 255, b / 255);
}

/** Kotak halus (beveled rounded box). */
export function kotakHalus(w, h, d, r = 0.06, mat) {
  const rr = Math.min(r, w * 0.44, h * 0.44, d * 0.44);
  const hw = w / 2 - rr;
  const hh = h / 2 - rr;
  const shape = new THREE.Shape();
  shape.moveTo(-hw, -hh - rr);
  shape.lineTo(hw, -hh - rr);
  shape.quadraticCurveTo(hw + rr, -hh - rr, hw + rr, -hh);
  shape.lineTo(hw + rr, hh);
  shape.quadraticCurveTo(hw + rr, hh + rr, hw, hh + rr);
  shape.lineTo(-hw, hh + rr);
  shape.quadraticCurveTo(-hw - rr, hh + rr, -hw - rr, hh);
  shape.lineTo(-hw - rr, -hh);
  shape.quadraticCurveTo(-hw - rr, -hh - rr, -hw, -hh - rr);

  const depth = Math.max(0.005, d - rr * 2);
  const geo = new THREE.ExtrudeGeometry(shape, {
    depth,
    bevelEnabled: true,
    bevelThickness: rr,
    bevelSize: rr * 0.04,
    bevelSegments: 3,
    curveSegments: 8,
  });
  geo.center();
  return new THREE.Mesh(geo, mat);
}

function cincinMesh(rOut, rIn, h, seg, mat) {
  const shape = new THREE.Shape();
  shape.absarc(0, 0, rOut, 0, Math.PI * 2, false);
  const hole = new THREE.Path();
  hole.absarc(0, 0, rIn, 0, Math.PI * 2, true);
  shape.holes.push(hole);
  const geo = new THREE.ExtrudeGeometry(shape, { depth: h, bevelEnabled: false, curveSegments: seg });
  geo.center();
  geo.rotateX(Math.PI / 2);
  return new THREE.Mesh(geo, mat);
}

function kapsulMesh(r, h, mat) {
  return new THREE.Mesh(new THREE.CapsuleGeometry(r, Math.max(0.001, h), 8, 16), mat);
}

/** Bodi fuselage aerodinamis sculpted (taper depan & belakang, bahu halus). */
function buildSculptedFuselage(mat) {
  const shape = new THREE.Shape();
  shape.moveTo(-0.34, -0.78);
  shape.quadraticCurveTo(-0.46, -0.58, -0.47, -0.10);
  shape.quadraticCurveTo(-0.47, 0.42, -0.36, 0.72);
  shape.quadraticCurveTo(0, 0.86, 0.36, 0.72);
  shape.quadraticCurveTo(0.47, 0.42, 0.47, -0.10);
  shape.quadraticCurveTo(0.46, -0.58, 0.34, -0.78);
  shape.quadraticCurveTo(0, -0.84, -0.34, -0.78);

  const geo = new THREE.ExtrudeGeometry(shape, {
    depth: 0.16,
    bevelEnabled: true,
    bevelThickness: 0.085,
    bevelSize: 0.055,
    bevelSegments: 5,
    curveSegments: 14,
  });
  geo.center();
  geo.rotateX(Math.PI / 2);
  // Sedikit cekung bawah & cembung atas agar aerodinamis
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const z = pos.getZ(i);
    const arch = Math.max(0, 1 - (x * x) / 0.28) * 0.045;
    const taperZ = z > 0.25 ? (z - 0.25) * 0.08 : 0;
    pos.setY(i, y + (y > 0 ? arch : 0) - (y > 0 ? taperZ * 0.55 : -taperZ * 0.15));
  }
  geo.computeVertexNormals();
  return new THREE.Mesh(geo, mat);
}

/** Lengan komposit meruncing (tapered) dari engsel (x=0) ke pod motor (x=sign*L). */
function buildTaperedArm(L, sign, armMat, darkMat) {
  const grp = new THREE.Group();
  const s = new THREE.Shape();
  s.moveTo(0, -0.072);
  s.lineTo(L * 0.96, -0.048);
  s.lineTo(L * 0.96, 0.048);
  s.lineTo(0, 0.072);
  s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, {
    depth: 0.068,
    bevelEnabled: true,
    bevelThickness: 0.018,
    bevelSize: 0.012,
    bevelSegments: 3,
  });
  geo.center();
  geo.rotateX(Math.PI / 2);
  const armMesh = new THREE.Mesh(geo, armMat);
  armMesh.position.set(sign * L * 0.48, 0, 0);
  if (sign < 0) armMesh.rotation.y = Math.PI;
  grp.add(armMesh);

  // Tulang rusuk gelap atas-bawah untuk kesan komposit modern
  const rib = new THREE.Mesh(new THREE.BoxGeometry(L * 0.72, 0.016, 0.026), darkMat);
  rib.position.set(sign * L * 0.46, 0.056, 0);
  grp.add(rib);

  // Pod silinder di ujung lengan tempat motor duduk
  const pod = new THREE.Mesh(new THREE.CylinderGeometry(0.145, 0.128, 0.11, 24), darkMat);
  pod.position.set(sign * L * 0.96, -0.018, 0);
  grp.add(pod);
  return grp;
}

/** Motor brushless outrunner realistis (bell anodized, koil tembaga, hub, baut). */
function buildBrushlessMotor(motorMat, copperMat, silverMat, darkMat) {
  const g = new THREE.Group();
  const pts = [
    [0.01, -0.08], [0.148, -0.08], [0.156, -0.05], [0.156, 0.055],
    [0.142, 0.085], [0.095, 0.095], [0.045, 0.095], [0.045, 0.125], [0.01, 0.125],
  ].map(([x, y]) => new THREE.Vector2(x, y));
  const bell = new THREE.Mesh(new THREE.LatheGeometry(pts, 28), motorMat);
  g.add(bell);

  // Stator koil tembaga yang mengintip di celah bawah bell
  const coil = new THREE.Mesh(new THREE.CylinderGeometry(0.128, 0.128, 0.06, 20), copperMat);
  coil.position.y = -0.025;
  g.add(coil);

  // Ring aksen metalik perak di atas bell
  const topRing = cincinMesh(0.132, 0.086, 0.014, 24, silverMat);
  topRing.position.y = 0.090;
  g.add(topRing);

  // 6 kisi magnet vertikal halus
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2;
    const slot = new THREE.Mesh(new THREE.BoxGeometry(0.016, 0.085, 0.022), darkMat);
    slot.position.set(Math.cos(a) * 0.150, 0.0, Math.sin(a) * 0.150);
    slot.rotation.y = -a;
    g.add(slot);
  }

  // Poros tengah
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.028, 0.028, 0.05, 16), silverMat);
  shaft.position.y = 0.128;
  g.add(shaft);
  return g;
}

/** Baling-baling airfoil melengkung dengan pitch twist & strip ujung oranye tajam. */
function buildAirfoilBlade(dirSign, bladeMat, orangeMat, silverMat) {
  const grp = new THREE.Group();
  // Bentuk airfoil 2D (akar -> tengah lebar -> ujung meruncing menyapu)
  const s = new THREE.Shape();
  s.moveTo(0.0, -0.032);
  s.quadraticCurveTo(0.18, -0.068, 0.42, -0.052);
  s.quadraticCurveTo(0.58, -0.036, 0.65, -0.010);
  s.quadraticCurveTo(0.67, 0.010, 0.64, 0.028);
  s.quadraticCurveTo(0.46, 0.062, 0.18, 0.054);
  s.quadraticCurveTo(0.05, 0.038, 0.0, 0.024);
  s.closePath();

  const geo = new THREE.ExtrudeGeometry(s, {
    depth: 0.014,
    bevelEnabled: true,
    bevelThickness: 0.004,
    bevelSize: 0.003,
    bevelSegments: 2,
    curveSegments: 10,
  });
  geo.rotateX(Math.PI / 2);
  // Putar pitch twist tipis (lebih miring di akar, melandai di ujung)
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const z = pos.getZ(i);
    const twist = (0.19 - Math.min(x, 0.65) * 0.14) * dirSign;
    const ny = y * Math.cos(twist) - z * Math.sin(twist);
    const nz = y * Math.sin(twist) + z * Math.cos(twist);
    pos.setY(i, ny);
    pos.setZ(i, nz);
  }
  geo.computeVertexNormals();
  // Pusatkan sekitar x=0.33 agar kompatibel dengan animasi lipat blade_*
  geo.translate(-0.33, 0, 0);
  if (dirSign < 0) geo.rotateY(Math.PI);

  const bladeMesh = new THREE.Mesh(geo, bladeMat);
  grp.add(bladeMesh);

  // Strip oranye keselamatan di ujung bilah (2 garis crisp)
  const tipX = dirSign > 0 ? 0.275 : -0.275;
  const tip = new THREE.Mesh(new THREE.BoxGeometry(0.095, 0.016, 0.072), orangeMat);
  tip.position.set(tipX, 0.003, dirSign > 0 ? 0.004 : -0.004);
  tip.rotation.x = 0.08 * dirSign;
  grp.add(tip);

  // Baut pengunci pangkal bilah
  const screw = new THREE.Mesh(new THREE.CylinderGeometry(0.016, 0.016, 0.024, 12), silverMat);
  screw.position.set(dirSign > 0 ? -0.30 : 0.30, 0.006, 0);
  grp.add(screw);

  grp.userData.bladeMesh = bladeMesh;
  return grp;
}

/**
 * Drone lipat 1-kamera 3-axis PBR standar wanvid4/wanvid5.
 */
export function buildDroneLipat(scale = 1.0) {
  const g = new THREE.Group();
  g.name = 'drone_lipat';

  const bodyMat = new THREE.MeshStandardMaterial({ color: rgb(166, 173, 184), roughness: 0.38, metalness: 0.32 });
  const topTrimMat = new THREE.MeshStandardMaterial({ color: rgb(120, 128, 140), roughness: 0.35, metalness: 0.36 });
  const batMat = new THREE.MeshStandardMaterial({ color: rgb(108, 116, 128), roughness: 0.42, metalness: 0.28 });
  const bellyMat = new THREE.MeshStandardMaterial({ color: rgb(62, 68, 78), roughness: 0.56, metalness: 0.24 });
  const armMat = new THREE.MeshStandardMaterial({ color: rgb(138, 146, 158), roughness: 0.40, metalness: 0.30 });
  const darkMat = new THREE.MeshStandardMaterial({ color: rgb(42, 47, 56), roughness: 0.45, metalness: 0.42 });
  const motorMat = new THREE.MeshStandardMaterial({ color: rgb(32, 36, 44), roughness: 0.24, metalness: 0.82 });
  const copperMat = new THREE.MeshStandardMaterial({ color: '#c27a34', roughness: 0.32, metalness: 0.85 });
  const silverMat = new THREE.MeshStandardMaterial({ color: '#cbd5e1', roughness: 0.20, metalness: 0.90 });
  const bladeMat = new THREE.MeshStandardMaterial({ color: rgb(28, 32, 40), roughness: 0.34, metalness: 0.28 });
  const orangeMat = new THREE.MeshStandardMaterial({ color: '#f97316', roughness: 0.32, metalness: 0.12 });
  const goldMat = new THREE.MeshStandardMaterial({ color: '#e5b84b', roughness: 0.22, metalness: 0.84 });
  const ledPowerMat = new THREE.MeshStandardMaterial({ color: rgb(74, 244, 162), emissive: rgb(74, 244, 162), emissiveIntensity: 1.4 });
  const sensorRimMat = new THREE.MeshStandardMaterial({ color: rgb(88, 96, 112), roughness: 0.25, metalness: 0.68 });
  const sensorGlassMat = new THREE.MeshStandardMaterial({ color: rgb(12, 18, 28), roughness: 0.05, metalness: 0.95 });
  const camBodyMat = new THREE.MeshStandardMaterial({ color: rgb(32, 36, 45), roughness: 0.34, metalness: 0.50 });
  const lensGlassMat = new THREE.MeshStandardMaterial({ color: rgb(62, 162, 224), roughness: 0.04, metalness: 0.92 });
  const pupilMat = new THREE.MeshStandardMaterial({ color: rgb(10, 22, 44), roughness: 0.03, metalness: 0.98 });

  // 1. Fuselage aerodinamis + garis panel atas + kisi ventilasi samping
  const body = buildSculptedFuselage(bodyMat);
  g.add(body);

  const spine = kotakHalus(0.56, 0.055, 0.88, 0.025, topTrimMat);
  spine.position.set(0, 0.165, 0.28);
  g.add(spine);

  const perut = kotakHalus(0.76, 0.13, 1.18, 0.06, bellyMat);
  perut.position.set(0, -0.15, -0.05);
  g.add(perut);

  // Kisi pendingin samping (cooling vents)
  for (const sx of [-0.465, 0.465]) {
    for (let v = 0; v < 4; v++) {
      const vent = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.025, 0.09), darkMat);
      vent.position.set(sx, 0.02, -0.10 + v * 0.14);
      g.add(vent);
    }
  }

  // 2. Baterai flush lepas-pasang dengan 4 LED segmen
  const batteryGrp = new THREE.Group();
  const batMesh = kotakHalus(0.58, 0.10, 0.72, 0.042, batMat);
  const batGrip = kotakHalus(0.46, 0.04, 0.08, 0.015, darkMat);
  batGrip.position.set(0, 0.01, -0.34);
  batteryGrp.add(batMesh, batGrip);
  for (let i = 0; i < 4; i++) {
    const ledSeg = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.018, 0.026), ledPowerMat);
    ledSeg.position.set(-0.105 + i * 0.07, 0.056, -0.20);
    batteryGrp.add(ledSeg);
  }
  batteryGrp.position.set(0, 0.16, -0.24);
  g.add(batteryGrp);

  // 3. Visor depan gelap & 2 sensor obstacle bulat ganda (tanpa efek "mata kartun")
  const visor = kotakHalus(0.68, 0.16, 0.09, 0.036, darkMat);
  visor.position.set(0, 0.032, 0.805);
  g.add(visor);
  for (const sx of [-0.21, 0.21]) {
    const rim = cincinMesh(0.068, 0.050, 0.024, 28, sensorRimMat);
    rim.rotation.x = Math.PI / 2;
    rim.position.set(sx, 0.034, 0.848);
    const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.050, 0.050, 0.030, 28), sensorGlassMat);
    lens.rotation.x = Math.PI / 2;
    lens.position.set(sx, 0.034, 0.848);
    g.add(rim, lens);
  }

  // 4. Lengan komposit, motor brushless, lampu navigasi, baling-baling airfoil, & motion-blur
  const pivots = {};
  const props = {};
  const bladesA = {};
  const bladesB = {};
  const blurs = {};
  const navMats = {};
  const motors = {};
  const propMeshes = [];

  for (const [tag, sp] of Object.entries(ARM_SPECS)) {
    const sign = tag.endsWith('l') ? -1 : 1;
    const L = sp.len;
    const isFront = tag.startsWith('f');
    const navMat = new THREE.MeshStandardMaterial({
      color: isFront ? rgb(255, 76, 66) : rgb(76, 245, 132),
      emissive: isFront ? rgb(255, 76, 66) : rgb(76, 245, 132),
      emissiveIntensity: 1.3,
      roughness: 0.18,
    });
    navMats[tag] = navMat;

    const pivGrp = new THREE.Group();
    pivGrp.rotation.order = 'YXZ';
    pivGrp.position.set(...sp.piv);
    pivGrp.rotation.y = sp.angOpen * DEG;

    const knuckle = new THREE.Mesh(new THREE.CylinderGeometry(0.082, 0.082, 0.12, 18), darkMat);
    pivGrp.add(knuckle);

    const arm = buildTaperedArm(L, sign, armMat, darkMat);
    pivGrp.add(arm);

    const motorGrp = buildBrushlessMotor(motorMat, copperMat, silverMat, darkMat);
    motorGrp.position.set(sign * L * 0.96, 0.04, 0);
    pivGrp.add(motorGrp);
    motors[tag] = motorGrp;

    const nav = kapsulMesh(0.032, 0.024, navMat);
    nav.position.set(sign * L * 0.96, -0.082, 0);
    pivGrp.add(nav);

    const propGrp = new THREE.Group();
    propGrp.position.set(sign * L * 0.96, 0.165, 0);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.068, 0.072, 0.032, 20), darkMat);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.028, 0.032, 0.044, 16), silverMat);
    cap.position.y = 0.01;
    propGrp.add(hub, cap);

    const bAMat = bladeMat.clone();
    const bBMat = bladeMat.clone();
    const bladeAGrp = buildAirfoilBlade(1, bAMat, orangeMat, silverMat);
    bladeAGrp.position.set(0.33, 0, 0);
    const bladeBGrp = buildAirfoilBlade(-1, bBMat, orangeMat, silverMat);
    bladeBGrp.position.set(-0.33, 0, 0);

    propGrp.add(bladeAGrp, bladeBGrp);
    pivGrp.add(propGrp);
    props[tag] = propGrp;
    bladesA[tag] = bladeAGrp;
    bladesB[tag] = bladeBGrp;
    propMeshes.push(bladeAGrp.userData.bladeMesh);

    const blurGrp = new THREE.Group();
    blurGrp.position.set(sign * L * 0.96, 0.168, 0);
    const blurDisc = new THREE.Mesh(
      new THREE.CylinderGeometry(0.66, 0.66, 0.008, 32),
      new THREE.MeshStandardMaterial({ color: rgb(195, 206, 222), transparent: true, opacity: 0.24, roughness: 0.35, depthWrite: false })
    );
    blurDisc.userData.noShadow = true;
    const blurRim = cincinMesh(
      0.67, 0.625, 0.012, 32,
      new THREE.MeshStandardMaterial({ color: '#f97316', transparent: true, opacity: 0.54, roughness: 0.28, depthWrite: false })
    );
    blurRim.userData.noShadow = true;
    blurGrp.add(blurDisc, blurRim);
    blurGrp.visible = false;
    pivGrp.add(blurGrp);
    blurs[tag] = blurGrp;

    if (sp.leg) {
      const foot = kapsulMesh(0.046, 0.38, bellyMat);
      foot.position.set(sign * L * 0.96, -0.25, 0);
      const pad = new THREE.Mesh(new THREE.CylinderGeometry(0.054, 0.058, 0.036, 14), darkMat);
      pad.position.set(sign * L * 0.96, -0.45, 0);
      pivGrp.add(foot, pad);
    }

    g.add(pivGrp);
    pivots[tag] = pivGrp;
  }

  // 5. Gimbal CNC 3-axis 1-kamera presisi (aman di atas tapak kaki pendaratan, tidak menembus meja!)
  const gimbalGrp = new THREE.Group();
  gimbalGrp.position.set(0, -0.07, 0.72);
  const damperPlate = kotakHalus(0.28, 0.025, 0.26, 0.012, darkMat);
  gimbalGrp.add(damperPlate);
  for (const dx of [-0.10, 0.10]) {
    for (const dz of [-0.09, 0.09]) {
      const rubber = new THREE.Mesh(new THREE.SphereGeometry(0.024, 10, 10), motorMat);
      rubber.position.set(dx, -0.022, dz);
      gimbalGrp.add(rubber);
    }
  }
  const yawMotor = new THREE.Mesh(new THREE.CylinderGeometry(0.084, 0.084, 0.060, 24), motorMat);
  yawMotor.position.set(0, -0.052, 0);
  const yawGold = cincinMesh(0.092, 0.068, 0.014, 24, goldMat);
  yawGold.position.set(0, -0.040, 0);
  const armY = kotakHalus(0.21, 0.040, 0.072, 0.015, darkMat);
  armY.position.set(0.10, -0.066, -0.02);
  const armD = kotakHalus(0.046, 0.16, 0.068, 0.015, darkMat);
  armD.position.set(0.19, -0.135, -0.02);
  const rollMtr = new THREE.Mesh(new THREE.CylinderGeometry(0.066, 0.066, 0.056, 20), motorMat);
  rollMtr.rotation.x = Math.PI / 2; rollMtr.position.set(0, -0.185, -0.11);
  const pitchMtr = new THREE.Mesh(new THREE.CylinderGeometry(0.064, 0.064, 0.052, 20), motorMat);
  pitchMtr.rotation.z = Math.PI / 2; pitchMtr.position.set(0.185, -0.185, 0.07);
  const pitchSilver = cincinMesh(0.064, 0.046, 0.012, 20, silverMat);
  pitchSilver.rotation.z = Math.PI / 2; pitchSilver.position.set(0.214, -0.185, 0.07);

  // Housing kamera + barrel lensa multi-layer + glint
  const kamera = kotakHalus(0.30, 0.22, 0.25, 0.060, camBodyMat);
  kamera.position.set(0, -0.185, 0.08);
  const barrel = new THREE.Mesh(new THREE.CylinderGeometry(0.106, 0.112, 0.090, 28), motorMat);
  barrel.rotation.x = Math.PI / 2; barrel.position.set(0, -0.185, 0.225);
  const ringLensa = cincinMesh(0.108, 0.088, 0.016, 28, goldMat);
  ringLensa.rotation.x = Math.PI / 2; ringLensa.position.set(0, -0.185, 0.272);
  const kacaLensa = new THREE.Mesh(new THREE.CylinderGeometry(0.080, 0.080, 0.022, 28), lensGlassMat);
  kacaLensa.rotation.x = Math.PI / 2; kacaLensa.position.set(0, -0.185, 0.276);
  const pupil = new THREE.Mesh(new THREE.CylinderGeometry(0.038, 0.038, 0.016, 20), pupilMat);
  pupil.rotation.x = Math.PI / 2; pupil.position.set(0, -0.185, 0.285);
  const specDot = new THREE.Mesh(new THREE.CircleGeometry(0.016, 12), new THREE.MeshBasicMaterial({ color: '#e0f2fe' }));
  specDot.position.set(-0.024, -0.160, 0.296);
  gimbalGrp.add(yawMotor, yawGold, armY, armD, rollMtr, pitchMtr, pitchSilver, kamera, barrel, ringLensa, kacaLensa, pupil, specDot);
  g.add(gimbalGrp);

  // 6. Tutup gimbal kubah polikarbonat pas di kamera (bawahnya tetap di atas tapak kaki)
  const gimbalCover = buildTutupGimbal();
  gimbalCover.position.set(0, -0.255, 0.80);
  gimbalCover.scale.setScalar(0.84);
  gimbalCover.visible = false;
  g.add(gimbalCover);

  g.scale.setScalar(scale);
  g.userData = {
    batteryGrp, batMat, ledPowerMat,
    gimbalGrp, gimbalCover,
    pivots, props, bladesA, bladesB, blurs, navMats, motors, propMeshes,
  };
  return addShadow(g);
}

/** Tutup gimbal kubah polikarbonat halus + rim + 4 pengait snap-latch ramping. */
export function buildTutupGimbal() {
  const g = new THREE.Group();
  const domeMat = new THREE.MeshStandardMaterial({
    color: rgb(196, 220, 240),
    transparent: true,
    opacity: 0.42,
    roughness: 0.12,
    metalness: 0.10,
    depthWrite: false,
  });
  const latchMat = new THREE.MeshStandardMaterial({ color: rgb(62, 70, 84), roughness: 0.40, metalness: 0.42 });
  const rimMat = new THREE.MeshStandardMaterial({ color: rgb(148, 163, 184), transparent: true, opacity: 0.65, roughness: 0.25 });

  const pts = [
    [0.0, -0.22], [0.16, -0.22], [0.24, -0.18], [0.27, -0.04],
    [0.26, 0.12], [0.21, 0.22], [0.13, 0.26], [0.0, 0.27],
  ].map(([x, y]) => new THREE.Vector2(x, y));
  const geo = new THREE.LatheGeometry(pts, 32);
  geo.rotateX(Math.PI / 2);
  const dome = new THREE.Mesh(geo, domeMat);
  dome.scale.set(0.95, 0.90, 1.04);
  dome.userData.noShadow = true;
  g.add(dome);

  const rim = cincinMesh(0.255, 0.232, 0.018, 28, rimMat);
  rim.rotation.x = Math.PI / 2;
  rim.position.set(0, -0.01, -0.18);
  rim.userData.noShadow = true;
  g.add(rim);

  const clipTop = kotakHalus(0.22, 0.036, 0.18, 0.012, latchMat); clipTop.position.set(0, 0.18, -0.12);
  const clipBot = kotakHalus(0.20, 0.036, 0.24, 0.012, latchMat); clipBot.position.set(0, -0.21, -0.18);
  const clipL = kotakHalus(0.034, 0.12, 0.16, 0.010, latchMat); clipL.position.set(-0.26, -0.01, -0.11);
  const clipR = clipL.clone(); clipR.position.x = 0.26;
  g.add(clipTop, clipBot, clipL, clipR);
  return addShadow(g);
}

/** Smart Controller RC layar bawah menyatu + 2 antena pipih mengarah ke atas. */
export function buildSmartController(scale = 1.0) {
  const g = new THREE.Group();
  g.name = 'smart_controller';

  const bodyMat = new THREE.MeshStandardMaterial({ color: rgb(146, 152, 162), roughness: 0.38, metalness: 0.26 });
  const bezelMat = new THREE.MeshStandardMaterial({ color: rgb(20, 24, 32), roughness: 0.18, metalness: 0.42 });
  const screenMat = new THREE.MeshStandardMaterial({ color: rgb(42, 184, 206), emissive: rgb(20, 128, 158), emissiveIntensity: 0.72, roughness: 0.08 });
  const whiteMat = new THREE.MeshStandardMaterial({ color: '#f8fafc', emissive: '#e2e8f0', emissiveIntensity: 0.45 });
  const darkMat = new THREE.MeshStandardMaterial({ color: rgb(42, 46, 54), roughness: 0.42, metalness: 0.34 });
  const stickMat = new THREE.MeshStandardMaterial({ color: rgb(208, 214, 224), roughness: 0.18, metalness: 0.88 });
  const capMat = new THREE.MeshStandardMaterial({ color: rgb(88, 94, 106), roughness: 0.42, metalness: 0.36 });
  const ledMat = new THREE.MeshStandardMaterial({ color: rgb(74, 244, 162), emissive: rgb(74, 244, 162), emissiveIntensity: 1.4 });

  const body = kotakHalus(1.54, 0.26, 1.08, 0.15, bodyMat);
  const bezel = kotakHalus(1.28, 0.032, 0.57, 0.04, bezelMat); bezel.position.set(0, 0.128, 0.18);
  const screen = kotakHalus(1.20, 0.036, 0.50, 0.025, screenMat); screen.position.set(0, 0.130, 0.18);
  const ring = cincinMesh(0.115, 0.092, 0.040, 24, whiteMat); ring.position.set(0, 0.134, 0.18);
  g.add(body, bezel, screen, ring);

  for (const sx of [-0.48, 0.48]) {
    const well = new THREE.Mesh(new THREE.CylinderGeometry(0.158, 0.158, 0.034, 24), darkMat);
    well.position.set(sx, 0.126, -0.26);
    const stick = new THREE.Mesh(new THREE.CylinderGeometry(0.020, 0.020, 0.18, 14), stickMat);
    stick.position.set(sx, 0.205, -0.26);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.058, 0.052, 0.032, 18), capMat);
    cap.position.set(sx, 0.295, -0.26);
    g.add(well, stick, cap);
  }

  const rth = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.048, 0.034, 18), darkMat); rth.position.set(-0.18, 0.128, -0.24);
  const sw = kotakHalus(0.18, 0.038, 0.075, 0.018, darkMat); sw.position.set(0, 0.128, -0.24);
  const pow = new THREE.Mesh(new THREE.CylinderGeometry(0.048, 0.048, 0.034, 18), darkMat); pow.position.set(0.18, 0.128, -0.24);
  const led = kotakHalus(0.24, 0.028, 0.028, 0.01, ledMat); led.position.set(0, 0.128, -0.37);
  g.add(rth, sw, pow, led);

  // 2 antena pipih mengarah KE ATAS (bukan menembus ke bawah meja!)
  for (const sx of [-0.32, 0.32]) {
    const ant = kotakHalus(0.115, 0.044, 0.44, 0.016, darkMat);
    ant.position.set(sx, 0.14, -0.68);
    ant.rotation.x = -26 * DEG;
    g.add(ant);
  }

  g.scale.setScalar(scale);
  return addShadow(g);
}

/** Landing pad oktagonal oranye dengan cincin & huruf H putih (anti z-fighting). */
export function buildLandingPad() {
  const g = new THREE.Group();
  const orangeMat = new THREE.MeshStandardMaterial({ color: '#ea580c', roughness: 0.72 });
  const whiteMat = new THREE.MeshStandardMaterial({ color: '#f8fafc', roughness: 0.55 });
  const base = new THREE.Mesh(new THREE.CylinderGeometry(1.70, 1.72, 0.06, 8), orangeMat);
  base.position.y = 0.032;
  const ring = cincinMesh(1.38, 1.22, 0.024, 32, whiteMat);
  ring.position.y = 0.072;
  const hL = kotakHalus(0.16, 0.024, 0.72, 0.006, whiteMat); hL.position.set(-0.28, 0.072, 0);
  const hR = kotakHalus(0.16, 0.024, 0.72, 0.006, whiteMat); hR.position.set(0.28, 0.072, 0);
  const hC = kotakHalus(0.56, 0.024, 0.16, 0.006, whiteMat); hC.position.set(0, 0.072, 0);
  g.add(base, ring, hL, hR, hC);
  return addShadow(g);
}

/** Pose lipat/buka, denyut lampu navigasi <= 1.2 Hz, dan cakram motion-blur baling-baling. */
export function poseDroneLipat(drone, { t = 0, kTotal = 1.0, mode = 'buka', spinRad = 0 } = {}) {
  const ud = drone.userData;
  if (!ud?.pivots) return;

  const pulse = 0.5 + 0.5 * Math.sin(t * Math.PI * 2.0 * 1.2);
  const cf = rgb(110 + 145 * pulse, 42 + 34 * pulse, 38 + 28 * pulse);
  const cr = rgb(38 + 38 * pulse, 105 + 140 * pulse, 58 + 74 * pulse);
  for (const tag of ['fl', 'fr']) {
    if (ud.navMats[tag]) { ud.navMats[tag].color.copy(cf); ud.navMats[tag].emissive.copy(cf); }
  }
  for (const tag of ['rl', 'rr']) {
    if (ud.navMats[tag]) { ud.navMats[tag].color.copy(cr); ud.navMats[tag].emissive.copy(cr); }
  }

  let kf, kr;
  if (mode === 'buka') {
    kf = easeHalus(kTotal / 0.55);
    kr = easeHalus((kTotal - 0.45) / 0.55);
  } else {
    kr = 1.0 - easeHalus(kTotal / 0.55);
    kf = 1.0 - easeHalus((kTotal - 0.45) / 0.55);
  }

  for (const [tag, sp] of Object.entries(ARM_SPECS)) {
    const k = tag.startsWith('f') ? kf : kr;
    const sign = tag.endsWith('l') ? -1 : 1;
    const [px, py, pz] = sp.piv;
    const xx = sp.xFold + (px - sp.xFold) * k;
    const yy = sp.yFold + (py - sp.yFold) * k;
    const zz = (sp.zFold ?? pz) + (pz - (sp.zFold ?? pz)) * k;
    const ry = sp.angFold + (sp.angOpen - sp.angFold) * k;
    const rx = sp.rxFold * (1.0 - k);

    const piv = ud.pivots[tag];
    piv.rotation.order = 'YXZ';
    piv.position.set(xx, yy, zz);
    piv.rotation.set(rx * DEG, ry * DEG, 0);

    // Lipat bilah baling-baling rapat sejajar lengan
    const foldB = 1.0 - k;
    const arahIn = sign > 0 ? -1 : 1;
    ud.bladesA[tag].position.set(arahIn * 0.28 * foldB + 0.33 * k, 0, 0.045 * foldB);
    ud.bladesA[tag].rotation.set(0, (sign > 0 ? 180 * foldB : 0) * DEG, 0);
    ud.bladesB[tag].position.set(arahIn * 0.28 * foldB - 0.33 * k, 0, -0.045 * foldB);
    ud.bladesB[tag].rotation.set(0, (sign < 0 ? 180 * foldB : 0) * DEG, 0);

    const prop = ud.props[tag];
    const blur = ud.blurs[tag];
    const dir = (tag === 'fl' || tag === 'rr') ? 1 : -1;
    if (spinRad > 0.05 && k > 0.85) {
      if (spinRad >= 10.0) {
        prop.rotation.y = t * 6.5 * dir;
        prop.scale.setScalar(0.92);
        blur.visible = true;
      } else {
        prop.rotation.y = t * spinRad * dir;
        prop.scale.setScalar(1.0);
        blur.visible = false;
      }
    } else {
      prop.rotation.y = 0;
      prop.scale.setScalar(1.0);
      blur.visible = false;
    }
  }
}
