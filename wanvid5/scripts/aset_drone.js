/**
 * wanvid5/scripts/aset_drone.js
 * Three.js PBR upgrade of wanvid4's aset_drone.py:
 * folding drone, radial motion-blur propeller shader, 3-axis gimbal,
 * front obstacle sensors, Smart Controller, landing pad, tas drone, meja bengkel.
 */
import { createContactShadowTexture } from "./textures_pbr.js";

function enableShadow(obj) {
  obj.traverse((n) => {
    if (n.isMesh) {
      n.castShadow = true;
      n.receiveShadow = true;
    }
  });
}

function makePropBlurMaterial(THREE) {
  return new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    side: THREE.DoubleSide,
    uniforms: {
      uOpacity: { value: 0.0 },
      uSpin: { value: 0.0 },
    },
    vertexShader: `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      uniform float uOpacity;
      uniform float uSpin;
      varying vec2 vUv;
      void main() {
        vec2 p = (vUv - 0.5) * 2.0;
        float r = length(p);
        if (r > 1.0 || r < 0.14) discard;
        float a = atan(p.y, p.x) + uSpin;
        float streaks = 0.55 + 0.45 * abs(sin(a * 2.0));
        float tip = smoothstep(0.76, 0.96, r) * (1.0 - smoothstep(0.96, 1.0, r));
        float body = smoothstep(0.14, 0.35, r) * (1.0 - smoothstep(0.88, 1.0, r));
        vec3 col = mix(vec3(0.12, 0.14, 0.18), vec3(0.96, 0.82, 0.24), tip * 0.85);
        float alpha = uOpacity * (body * 0.38 * streaks + tip * 0.55);
        gl_FragColor = vec4(col, alpha);
      }
    `,
  });
}

export function buatDroneLipat(THREE, mats) {
  const root = new THREE.Group();
  root.name = "drone_lipat";

  // Aerodynamic beveled fuselage
  const bodyShape = new THREE.Shape();
  bodyShape.moveTo(-0.34, -0.58);
  bodyShape.quadraticCurveTo(-0.42, 0.0, -0.32, 0.58);
  bodyShape.quadraticCurveTo(0.0, 0.72, 0.32, 0.58);
  bodyShape.quadraticCurveTo(0.42, 0.0, 0.34, -0.58);
  bodyShape.quadraticCurveTo(0.0, -0.68, -0.34, -0.58);

  const bodyGeo = new THREE.ExtrudeGeometry(bodyShape, {
    depth: 0.26,
    bevelEnabled: true,
    bevelThickness: 0.06,
    bevelSize: 0.05,
    bevelSegments: 4,
  });
  bodyGeo.rotateX(Math.PI / 2);
  bodyGeo.center();
  const body = new THREE.Mesh(bodyGeo, mats.bodyMatte);
  body.position.y = 0.26;
  root.add(body);

  // Carbon fiber top spine hatch
  const spine = new THREE.Mesh(new THREE.BoxGeometry(0.44, 0.06, 0.78), mats.carbon);
  spine.position.set(0, 0.45, -0.02);
  root.add(spine);

  // Belly plate (perut_drone)
  const belly = new THREE.Mesh(new THREE.BoxGeometry(0.48, 0.04, 0.72), mats.anodizedDark);
  belly.position.set(0, 0.08, 0.0);
  root.add(belly);

  // 2 front round obstacle sensors
  for (const sx of [-0.18, 0.18]) {
    const bezel = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.085, 0.05, 20), mats.anodizedDark);
    bezel.rotation.x = Math.PI / 2;
    bezel.position.set(sx, 0.31, 0.65);
    root.add(bezel);
    const lens = new THREE.Mesh(new THREE.SphereGeometry(0.06, 16, 12), mats.glassLens);
    lens.scale.z = 0.5;
    lens.position.set(sx, 0.31, 0.68);
    root.add(lens);
  }

  // 3-axis gimbal + single camera housing
  const gimbal = new THREE.Group();
  gimbal.name = "gimbal_3axis";
  gimbal.position.set(0, 0.17, 0.64);
  const gArm = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.16, 0.09), mats.brushedMetal);
  gArm.position.set(0.08, -0.02, -0.04);
  gimbal.add(gArm);
  const camBody = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.14, 0.14), mats.anodizedDark);
  camBody.position.set(0, -0.06, 0.02);
  gimbal.add(camBody);
  const camLens = new THREE.Mesh(new THREE.CylinderGeometry(0.052, 0.058, 0.07, 20), mats.brushedMetal);
  camLens.rotation.x = Math.PI / 2;
  camLens.position.set(0, -0.06, 0.1);
  gimbal.add(camLens);
  const camGlass = new THREE.Mesh(new THREE.CircleGeometry(0.044, 20), mats.glassLens);
  camGlass.position.set(0, -0.06, 0.136);
  gimbal.add(camGlass);
  root.add(gimbal);

  // 4 foldable arms with props & radial motion-blur discs
  const armSpecs = [
    { key: "fl", x: -0.32, z: 0.34, sx: -1, sz: 1, openYaw: -0.45, foldYaw: 1.55, led: mats.ledGreen.clone() },
    { key: "fr", x: 0.32, z: 0.34, sx: 1, sz: 1, openYaw: 0.45, foldYaw: -1.55, led: mats.ledGreen.clone() },
    { key: "bl", x: -0.32, z: -0.34, sx: -1, sz: -1, openYaw: 0.48, foldYaw: -1.58, led: mats.ledRed.clone() },
    { key: "br", x: 0.32, z: -0.34, sx: 1, sz: -1, openYaw: -0.48, foldYaw: 1.58, led: mats.ledRed.clone() },
  ];

  const arms = {};
  const props = [];
  const blurDiscs = [];
  const leds = [];

  for (const sp of armSpecs) {
    const pivot = new THREE.Group();
    pivot.position.set(sp.x, 0.25, sp.z);

    const arm = new THREE.Mesh(new THREE.BoxGeometry(0.86, 0.08, 0.11), mats.carbon);
    arm.position.set(sp.sx * 0.42, 0, 0);
    pivot.add(arm);

    const motor = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.12, 0.14, 20), mats.brushedMetal);
    motor.position.set(sp.sx * 0.84, 0.06, 0);
    pivot.add(motor);

    const ledMesh = new THREE.Mesh(new THREE.SphereGeometry(0.032, 12, 10), sp.led);
    ledMesh.position.set(sp.sx * 0.84, -0.02, sp.sz * 0.05);
    pivot.add(ledMesh);
    leds.push(sp.led);

    // Propeller assembly
    const propGroup = new THREE.Group();
    propGroup.position.set(sp.sx * 0.84, 0.145, 0);
    const blade1 = new THREE.Mesh(new THREE.BoxGeometry(1.12, 0.015, 0.085), mats.rubber);
    propGroup.add(blade1);
    for (const tx of [-0.54, 0.54]) {
      const tip = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.018, 0.088), mats.accentYellow);
      tip.position.x = tx;
      propGroup.add(tip);
    }
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.035, 16), mats.anodizedDark);
    propGroup.add(hub);
    pivot.add(propGroup);
    props.push(propGroup);

    // Motion-blur radial shader disc
    const blurMat = makePropBlurMaterial(THREE);
    const blurDisc = new THREE.Mesh(new THREE.PlaneGeometry(1.22, 1.22), blurMat);
    blurDisc.rotation.x = -Math.PI / 2;
    blurDisc.position.set(sp.sx * 0.84, 0.148, 0);
    pivot.add(blurDisc);
    blurDiscs.push(blurMat);

    // Landing foot
    const foot = new THREE.Mesh(new THREE.CylinderGeometry(0.028, 0.032, 0.19, 10), mats.rubber);
    foot.position.set(sp.sx * 0.84, -0.08, 0);
    pivot.add(foot);

    root.add(pivot);
    arms[sp.key] = { pivot, spec: sp };
  }

  // Contact shadow disc directly beneath drone
  const shadowMat = new THREE.MeshBasicMaterial({
    map: createContactShadowTexture(THREE),
    transparent: true,
    depthWrite: false,
    opacity: 0.65,
  });
  const contactShadow = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), shadowMat);
  contactShadow.rotation.x = -Math.PI / 2;
  contactShadow.position.y = 0.012;
  root.add(contactShadow);

  enableShadow(root);
  contactShadow.castShadow = false;
  contactShadow.receiveShadow = false;

  return { root, arms, gimbal, props, blurDiscs, leds, contactShadow };
}

export function poseDroneLipat(drone, { buka = 1.0, spinRad = 0, t = 0, pitch = 0, roll = 0, y = 0 } = {}) {
  drone.root.position.y = y;
  drone.root.rotation.set(pitch, drone.root.rotation.y, roll);

  const fOpen = Math.min(1, Math.max(0, buka * 1.15));
  const bOpen = Math.min(1, Math.max(0, (buka - 0.15) / 0.85));

  for (const [k, a] of Object.entries(drone.arms)) {
    const f = k.startsWith("f") ? fOpen : bOpen;
    a.pivot.rotation.y = a.spec.foldYaw + (a.spec.openYaw - a.spec.foldYaw) * f;
  }

  const fast = spinRad > 4.0;
  for (let i = 0; i < drone.props.length; i++) {
    const dir = i % 2 === 0 ? 1 : -1;
    drone.props[i].rotation.y = t * spinRad * dir;
    drone.props[i].visible = !fast;
    drone.blurDiscs[i].uniforms.uOpacity.value = fast ? Math.min(1, (spinRad - 4) / 14) : 0;
    drone.blurDiscs[i].uniforms.uSpin.value = t * 6.0 * dir;
  }

  // Gentle LED pulse <= 1.5 Hz (wanvid4 rule)
  const pulse = 1.15 + 0.85 * (0.5 + 0.5 * Math.sin(t * Math.PI * 2 * 1.1));
  for (const l of drone.leds) l.emissiveIntensity = pulse;

  // Fade contact shadow as drone climbs
  drone.contactShadow.position.y = 0.012 - y;
  const shScale = Math.max(0.35, 1.0 - y * 0.12);
  drone.contactShadow.scale.set(shScale, shScale, 1);
  drone.contactShadow.material.opacity = y >= 1.15 ? 0 : Math.max(0, 0.65 * (1 - y / 1.15));
}

export function buatLandingPad(THREE, mats, radius = 1.25) {
  const g = new THREE.Group();
  g.name = "landing_pad";
  const base = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius * 1.03, 0.03, 40), mats.anodizedDark);
  base.position.y = 0.015;
  g.add(base);
  const ring = new THREE.Mesh(new THREE.RingGeometry(radius * 0.78, radius * 0.9, 40), mats.accentYellow);
  ring.rotation.x = -Math.PI / 2;
  ring.position.y = 0.033;
  g.add(ring);

  // Clean H marker
  for (const x of [-0.28, 0.28]) {
    const bar = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.01, 0.68), mats.bodyMatte);
    bar.position.set(x, 0.034, 0);
    g.add(bar);
  }
  const mid = new THREE.Mesh(new THREE.BoxGeometry(0.56, 0.01, 0.11), mats.bodyMatte);
  mid.position.set(0, 0.034, 0);
  g.add(mid);
  enableShadow(g);
  return g;
}

export function buatSmartController(THREE, mats) {
  const g = new THREE.Group();
  g.name = "smart_controller";
  const body = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.14, 0.62), mats.anodizedDark);
  body.position.y = 0.07;
  g.add(body);

  // Bottom screen glow
  const scrMat = new THREE.MeshStandardMaterial({
    color: 0x0ea5e9,
    emissive: 0x0369a1,
    emissiveIntensity: 0.95,
    roughness: 0.18,
  });
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(0.76, 0.42), scrMat);
  screen.rotation.x = -Math.PI / 2;
  screen.position.set(0, 0.145, 0.04);
  g.add(screen);

  // 2 flat antennas pointing up
  for (const sx of [-0.28, 0.28]) {
    const ant = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.34, 0.025), mats.rubber);
    ant.position.set(sx, 0.27, -0.26);
    ant.rotation.x = -0.18;
    g.add(ant);
  }
  enableShadow(g);
  return g;
}

export function buatTasDrone(THREE, mats) {
  const g = new THREE.Group();
  g.name = "tas_drone";
  const body = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.56, 1.05), mats.fabric);
  body.position.y = 0.28;
  g.add(body);
  const lid = new THREE.Mesh(new THREE.BoxGeometry(1.48, 0.12, 1.08), mats.fabric);
  lid.position.set(0, 0.59, 0);
  g.add(lid);
  const strap = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.06, 0.16), mats.accentYellow);
  strap.position.set(0, 0.655, 0);
  g.add(strap);
  enableShadow(g);
  return { group: g, lid };
}

export function buatMejaBengkel(THREE, mats) {
  const g = new THREE.Group();
  g.name = "meja_bengkel";
  const top = new THREE.Mesh(new THREE.BoxGeometry(4.6, 0.14, 2.5), mats.wood);
  top.position.y = 0.85;
  g.add(top);
  for (const lx of [-2.0, 2.0]) {
    for (const lz of [-1.0, 1.0]) {
      const leg = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.85, 0.14), mats.anodizedDark);
      leg.position.set(lx, 0.425, lz);
      g.add(leg);
    }
  }
  enableShadow(g);
  return g;
}
