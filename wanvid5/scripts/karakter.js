/**
 * wanvid5/scripts/karakter.js
 * Three.js PBR port of wanvid4's `buat_orang_roblox` (aset_drone.py):
 * - Smooth rounded head (NOT blocky cube) with glossy dark eyes + white kilau glint
 * - Soft warm coral smile pill + dynamic angled eyebrows
 * - Continuous smooth sleeves/arms with spherical skin hands
 * - Torso with rounded collar + gaya_baju detail + 11 KONTEKS_PAKAIAN presets
 */
import { createContactShadowTexture } from "./textures_pbr.js";

export const KONTEKS_PAKAIAN = {
  pilot: { baju: 0x203a63, celana: 0x1e2636, kepala: "topi", aksen: 0xfcd563, kulit: 0xe3b18a },
  teknisi: { baju: 0x334155, celana: 0x1f2937, kepala: "helm", aksen: 0x38bdf8, kulit: 0xdba57e },
  petani: { baju: 0x4f6338, celana: 0x332b24, kepala: "caping", aksen: 0xdcb46b, kulit: 0xce9368 },
  nelayan: { baju: 0x1d4e6e, celana: 0x2b3440, kepala: "topi", aksen: 0xfcd563, kulit: 0xc98e63 },
  adat: { baju: 0x7f1d1d, celana: 0x3b1d1d, kepala: "tanjak", aksen: 0xfcd563, kulit: 0xdba57e },
  adat_perempuan: { baju: 0x831843, celana: 0x4c1d3d, kepala: "hijab", aksen: 0xfcd563, kulit: 0xe3b18a },
  tetua: { baju: 0x3f2e21, celana: 0x262320, kepala: "peci", aksen: 0xe5b963, kulit: 0xcf976f },
  umkm: { baju: 0x0f766e, celana: 0x1f2937, kepala: "rambut", aksen: 0xfbbf24, kulit: 0xdba57e },
  warga: { baju: 0x3b82f6, celana: 0x27303f, kepala: "rambut", aksen: 0xf3ecdd, kulit: 0xe3b18a },
  wisatawan: { baju: 0xea580c, celana: 0x334155, kepala: "topi", aksen: 0xfef08a, kulit: 0xe3b18a },
  resmi: { baju: 0x1f2937, celana: 0x111827, kepala: "peci", aksen: 0xe2e8f0, kulit: 0xdba57e },
};

function makeRoundedBoxGeo(THREE, w, h, d, r = 0.05) {
  const rr = Math.min(r, w * 0.45, h * 0.45);
  const shape = new THREE.Shape();
  const hw = w / 2 - rr;
  const hh = h / 2 - rr;
  shape.moveTo(-hw, -h / 2);
  shape.lineTo(hw, -h / 2);
  shape.quadraticCurveTo(w / 2, -h / 2, w / 2, -hh);
  shape.lineTo(w / 2, hh);
  shape.quadraticCurveTo(w / 2, h / 2, hw, h / 2);
  shape.lineTo(-hw, h / 2);
  shape.quadraticCurveTo(-w / 2, h / 2, -w / 2, hh);
  shape.lineTo(-w / 2, -hh);
  shape.quadraticCurveTo(-w / 2, -h / 2, -hw, -h / 2);
  const geo = new THREE.ExtrudeGeometry(shape, {
    depth: Math.max(0.01, d - rr * 2),
    bevelEnabled: true,
    bevelThickness: rr,
    bevelSize: rr,
    bevelSegments: 4,
  });
  geo.center();
  return geo;
}

export function buatKarakter(THREE, { konteks = "pilot", scale = 1.0 } = {}) {
  const cfg = KONTEKS_PAKAIAN[konteks] || KONTEKS_PAKAIAN.pilot;
  const root = new THREE.Group();
  root.name = `karakter_${konteks}`;
  root.scale.setScalar(scale);

  const skinMat = new THREE.MeshStandardMaterial({ color: cfg.kulit, roughness: 0.56 });
  const shirtMat = new THREE.MeshStandardMaterial({ color: cfg.baju, roughness: 0.72 });
  const pantMat = new THREE.MeshStandardMaterial({ color: cfg.celana, roughness: 0.78 });
  const accentMat = new THREE.MeshStandardMaterial({ color: cfg.aksen, roughness: 0.42 });
  const shoeMat = new THREE.MeshStandardMaterial({ color: 0x1e222b, roughness: 0.72 });
  const eyeMat = new THREE.MeshStandardMaterial({ color: 0x161820, roughness: 0.14, metalness: 0.1 });
  const glintMat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const browMat = new THREE.MeshStandardMaterial({ color: 0x2a221e, roughness: 0.78 });
  const mouthMat = new THREE.MeshStandardMaterial({ color: 0xa8423e, roughness: 0.48 });

  // Legs (smooth tapered trousers + rounded shoes)
  for (const sx of [-0.135, 0.135]) {
    const leg = new THREE.Mesh(new THREE.CapsuleGeometry(0.105, 0.36, 8, 16), pantMat);
    leg.position.set(sx, 0.34, 0);
    root.add(leg);
    const shoe = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.22, 0.11, 0.30, 0.04), shoeMat);
    shoe.position.set(sx, 0.055, 0.04);
    root.add(shoe);
  }

  // Torso (soft rounded-box silhouette like wanvid4 + collar + belt/strip)
  const torso = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.54, 0.58, 0.32, 0.09), shirtMat);
  torso.position.set(0, 0.90, 0);
  root.add(torso);
  const collar = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.14, 0.06, 20), shirtMat);
  collar.position.set(0, 1.20, 0);
  root.add(collar);
  const strip = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.042, 0.46, 0.03, 0.012), accentMat);
  strip.position.set(0, 0.90, 0.165);
  root.add(strip);
  const belt = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.56, 0.072, 0.34, 0.025), accentMat);
  belt.position.set(0, 0.65, 0);
  root.add(belt);

  // Neck joining torso & head smoothly
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.078, 0.088, 0.14, 18), skinMat);
  neck.position.set(0, 1.25, 0);
  root.add(neck);

  // Smooth rounded head (exact wanvid4 buat_orang_roblox look!)
  const head = new THREE.Group();
  head.position.set(0, 1.49, 0);
  const skull = new THREE.Mesh(new THREE.SphereGeometry(0.225, 24, 20), skinMat);
  skull.scale.set(1.0, 0.98, 0.96);
  head.add(skull);

  // Glossy dark eyes + crisp white kilau glint + dynamic eyebrows + warm coral smile pill
  for (const sx of [-0.072, 0.072]) {
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.028, 14, 12), eyeMat);
    eye.position.set(sx, 0.015, 0.192);
    head.add(eye);
    const kilau = new THREE.Mesh(new THREE.SphereGeometry(0.010, 10, 8), glintMat);
    kilau.position.set(sx + 0.009, 0.025, 0.214);
    head.add(kilau);
    const brow = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.068, 0.019, 0.016, 0.007), browMat);
    brow.position.set(sx, 0.076, 0.194);
    brow.rotation.z = sx < 0 ? 0.10 : -0.10;
    head.add(brow);
  }
  const mouth = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.105, 0.022, 0.020, 0.009), mouthMat);
  mouth.position.set(0, -0.072, 0.190);
  head.add(mouth);

  // Headwear matching wanvid4 aset_drone.py
  if (cfg.kepala === "topi") {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.232, 22, 14, 0, Math.PI * 2, 0, Math.PI * 0.56), shirtMat);
    dome.position.set(0, 0.035, -0.005);
    head.add(dome);
    const stripCap = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.105, 0.036, 0.022, 0.01), accentMat);
    stripCap.position.set(0, 0.145, 0.205);
    head.add(stripCap);
    const lidah = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.30, 0.028, 0.22, 0.012), shirtMat);
    lidah.position.set(0, 0.095, 0.21);
    lidah.rotation.x = 0.16;
    head.add(lidah);
  } else if (cfg.kepala === "helm") {
    const dome = new THREE.Mesh(new THREE.SphereGeometry(0.242, 22, 16, 0, Math.PI * 2, 0, Math.PI * 0.58), accentMat);
    dome.position.set(0, 0.045, 0);
    head.add(dome);
    const tepi = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.265, 0.028, 24), accentMat);
    tepi.position.set(0, 0.09, 0.01);
    head.add(tepi);
  } else if (cfg.kepala === "caping") {
    const hat = new THREE.Mesh(new THREE.ConeGeometry(0.43, 0.22, 28), accentMat);
    hat.position.y = 0.22;
    head.add(hat);
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.215, 0.215, 0.03, 24), shirtMat);
    band.position.y = 0.125;
    head.add(band);
  } else if (cfg.kepala === "peci") {
    const peci = new THREE.Mesh(new THREE.CylinderGeometry(0.212, 0.218, 0.15, 24), shoeMat);
    peci.position.y = 0.175;
    head.add(peci);
    const lis = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.022, 24), accentMat);
    lis.position.y = 0.115;
    head.add(lis);
  } else if (cfg.kepala === "tanjak") {
    const lilit = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.225, 0.11, 24), shirtMat);
    lilit.position.y = 0.145;
    head.add(lilit);
    const lipat = new THREE.Mesh(makeRoundedBoxGeo(THREE, 0.26, 0.15, 0.08, 0.024), accentMat);
    lipat.position.set(0.02, 0.23, 0.115);
    lipat.rotation.set(-0.30, 0.14, -0.22);
    head.add(lipat);
  } else if (cfg.kepala === "hijab") {
    const kubah = new THREE.Mesh(new THREE.SphereGeometry(0.245, 22, 18), shirtMat);
    kubah.position.set(0, 0.02, -0.015);
    head.add(kubah);
  } else {
    const hair = new THREE.Mesh(new THREE.SphereGeometry(0.232, 22, 14, 0, Math.PI * 2, 0, Math.PI * 0.54), browMat);
    hair.position.set(0, 0.045, -0.01);
    head.add(hair);
  }
  root.add(head);

  // Continuous smooth arms + spherical skin hands (exact wanvid4 look)
  const arms = {};
  for (const [key, sx] of [["left", -0.345], ["right", 0.345]]) {
    const shoulder = new THREE.Group();
    shoulder.position.set(sx, 1.13, 0);
    const sleeve = new THREE.Mesh(new THREE.CapsuleGeometry(0.082, 0.36, 8, 16), shirtMat);
    sleeve.position.y = -0.22;
    shoulder.add(sleeve);

    const elbow = new THREE.Group();
    elbow.position.y = -0.45;
    const hand = new THREE.Mesh(new THREE.SphereGeometry(0.072, 16, 14), skinMat);
    hand.position.y = -0.02;
    elbow.add(hand);

    shoulder.add(elbow);
    root.add(shoulder);
    arms[key] = { shoulder, elbow };
  }

  // Soft contact shadow
  const sh = new THREE.Mesh(
    new THREE.PlaneGeometry(1.05, 1.05),
    new THREE.MeshBasicMaterial({
      map: createContactShadowTexture(THREE),
      transparent: true,
      depthWrite: false,
      opacity: 0.56,
    })
  );
  sh.rotation.x = -Math.PI / 2;
  sh.position.y = 0.01;
  root.add(sh);

  root.traverse((n) => {
    if (n.isMesh && n !== sh) {
      n.castShadow = true;
      n.receiveShadow = true;
    }
  });

  return { root, head, arms };
}

export function poseKarakter(kar, { t = 0, gestur = "santai" } = {}) {
  const napas = Math.sin(t * 2.1);
  kar.head.position.y = 1.49 + napas * 0.012;
  kar.head.rotation.y = Math.sin(t * 0.95) * 0.075;

  if (gestur === "pegang_kontroler") {
    kar.arms.left.shoulder.rotation.set(-0.68, 0, -0.15);
    kar.arms.right.shoulder.rotation.set(-0.68, 0, 0.15);
  } else if (gestur === "tunjuk") {
    kar.arms.right.shoulder.rotation.set(-1.08, 0, 0.16);
    kar.arms.left.shoulder.rotation.set(0.06, 0, -0.16);
  } else {
    kar.arms.left.shoulder.rotation.set(napas * 0.05, 0, -0.16 - napas * 0.025);
    kar.arms.right.shoulder.rotation.set(-napas * 0.05, 0, 0.16 + napas * 0.025);
  }
}
