/**
 * wanvid5/scripts/scene_core.js
 * Three.js visual core combining wanvid4 multi-tema crossfade with wanvid-story1
 * three-point lighting, 2048x2048 soft shadows, PMREMGenerator reflections,
 * radial fog sprites, and deterministic environment animation.
 */

export const TEMA_PRESETS = {
  studio: {
    skyTop: 0x0b1526,
    skyMid: 0x162947,
    skyBot: 0x263f63,
    fogColor: 0x162844,
    fogDensity: 0.022,
    keyColor: 0xfff0d4,
    keyIntensity: 2.35,
    keyPos: [8, 12, 9],
    fillColor: 0x7cb0ff,
    fillIntensity: 0.85,
    rimColor: 0xffd27a,
    rimIntensity: 0.95,
    hemiSky: 0x8eb8f2,
    hemiGround: 0x1d2738,
    hemiIntensity: 0.72,
    groundColor: 0x1a2638,
    showGrid: false,
    showClouds: false,
    showDust: true,
    exposure: 1.08,
  },
  siang: {
    skyTop: 0x2b6cb0,
    skyMid: 0x6fa8dc,
    skyBot: 0xdfeeff,
    fogColor: 0xcbe2f7,
    fogDensity: 0.016,
    keyColor: 0xfff4d6,
    keyIntensity: 2.75,
    keyPos: [10, 14, 7],
    fillColor: 0x99ccff,
    fillIntensity: 0.95,
    rimColor: 0xffdf99,
    rimIntensity: 0.8,
    hemiSky: 0xbbe0ff,
    hemiGround: 0x607058,
    hemiIntensity: 0.95,
    groundColor: 0x6d7c66,
    showGrid: false,
    showClouds: true,
    showDust: true,
    exposure: 1.05,
  },
  alam: {
    skyTop: 0x2e648f,
    skyMid: 0x7eb4cf,
    skyBot: 0xf4e3be,
    fogColor: 0xdccfa8,
    fogDensity: 0.019,
    keyColor: 0xffdfa0,
    keyIntensity: 2.65,
    keyPos: [11, 10, 8],
    fillColor: 0x8bc2e8,
    fillIntensity: 0.8,
    rimColor: 0xffc46b,
    rimIntensity: 1.05,
    hemiSky: 0xaed9f0,
    hemiGround: 0x4b5e36,
    hemiIntensity: 0.92,
    groundColor: 0x4a6337,
    showGrid: false,
    showClouds: true,
    showDust: true,
    exposure: 1.06,
  },
  bengkel: {
    skyTop: 0x1a1816,
    skyMid: 0x2a2520,
    skyBot: 0x3d342b,
    fogColor: 0x29231d,
    fogDensity: 0.028,
    keyColor: 0xffe2b0,
    keyIntensity: 2.4,
    keyPos: [6, 10, 7],
    fillColor: 0x8fb0d8,
    fillIntensity: 0.65,
    rimColor: 0xffb866,
    rimIntensity: 1.15,
    hemiSky: 0xb8a890,
    hemiGround: 0x382d22,
    hemiIntensity: 0.65,
    groundColor: 0x423529,
    showGrid: false,
    showClouds: false,
    showDust: true,
    exposure: 1.1,
  },
  kota: {
    skyTop: 0x1d2b45,
    skyMid: 0x415b85,
    skyBot: 0xc9a58c,
    fogColor: 0x62708a,
    fogDensity: 0.02,
    keyColor: 0xffcfa0,
    keyIntensity: 2.45,
    keyPos: [-10, 11, 9],
    fillColor: 0x7fa6db,
    fillIntensity: 0.8,
    rimColor: 0xffb470,
    rimIntensity: 1.0,
    hemiSky: 0x90b2e0,
    hemiGround: 0x3c3e45,
    hemiIntensity: 0.78,
    groundColor: 0x3b4047,
    showGrid: false,
    showClouds: true,
    showDust: false,
    exposure: 1.08,
  },
  teknologi: {
    skyTop: 0x050b16,
    skyMid: 0x0c1b33,
    skyBot: 0x13304f,
    fogColor: 0x0b1c33,
    fogDensity: 0.024,
    keyColor: 0xe6f4ff,
    keyIntensity: 2.2,
    keyPos: [8, 11, 8],
    fillColor: 0x38bdf8,
    fillIntensity: 0.95,
    rimColor: 0xffd426,
    rimIntensity: 1.05,
    hemiSky: 0x4ca6e8,
    hemiGround: 0x0e1d30,
    hemiIntensity: 0.62,
    groundColor: 0x0f1f33,
    showGrid: false,
    showClouds: false,
    showDust: true,
    exposure: 1.12,
  },
  sungai: {
    skyTop: 0x264c73,
    skyMid: 0x6da1bf,
    skyBot: 0xf3d7a8,
    fogColor: 0xd9cab0,
    fogDensity: 0.017,
    keyColor: 0xffd996,
    keyIntensity: 2.6,
    keyPos: [12, 9, -6],
    fillColor: 0x7ec0e6,
    fillIntensity: 0.82,
    rimColor: 0xffc161,
    rimIntensity: 1.15,
    hemiSky: 0xaad4eb,
    hemiGround: 0x3b4f4d,
    hemiIntensity: 0.9,
    groundColor: 0x2a5363,
    showGrid: false,
    showClouds: true,
    showDust: true,
    exposure: 1.06,
  },
  grid: {
    skyTop: 0x07101f,
    skyMid: 0x0f2038,
    skyBot: 0x1b3456,
    fogColor: 0x0f2038,
    fogDensity: 0.026,
    keyColor: 0xf5f9ff,
    keyIntensity: 2.35,
    keyPos: [7, 12, 8],
    fillColor: 0x63a4ff,
    fillIntensity: 0.88,
    rimColor: 0xffd426,
    rimIntensity: 1.0,
    hemiSky: 0x7aa7db,
    hemiGround: 0x111d30,
    hemiIntensity: 0.68,
    groundColor: 0x122238,
    showGrid: true,
    showClouds: false,
    showDust: false,
    exposure: 1.1,
  },
};

export function createDeterministicRng(seed = 1337) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

export function terrainHeight(x, z, mode = "flat") {
  if (mode === "flat") return 0;
  const r = Math.hypot(x, z);
  const pad = Math.min(1, Math.max(0, (r - 3.6) / 6.0));
  const hills =
    Math.sin(x * 0.24) * Math.cos(z * 0.22) * 0.85 +
    Math.sin(x * 0.09 + 1.3) * Math.sin(z * 0.11 - 0.5) * 1.45;
  if (mode === "sungai") {
    const channel = Math.exp(-(x * x) / 36) * -1.15;
    return hills * pad * 0.7 + channel * Math.min(1, Math.max(0, (Math.abs(z) - 2) / 6));
  }
  return hills * pad;
}

function makeRadialSpriteTexture(inner = "rgba(255,244,214,0.42)", outer = "rgba(255,244,214,0)") {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  const g = ctx.createRadialGradient(128, 128, 4, 128, 128, 124);
  g.addColorStop(0, inner);
  g.addColorStop(0.55, inner.replace(/[\d.]+\)$/, "0.14)"));
  g.addColorStop(1, outer);
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 256, 256);
  return c;
}

export function buildSkyDome(THREE, preset) {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      uTop: { value: new THREE.Color(preset.skyTop) },
      uMid: { value: new THREE.Color(preset.skyMid) },
      uBot: { value: new THREE.Color(preset.skyBot) },
    },
    vertexShader: `
      varying vec3 vPos;
      void main() {
        vPos = position;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: `
      uniform vec3 uTop;
      uniform vec3 uMid;
      uniform vec3 uBot;
      varying vec3 vPos;
      void main() {
        float h = normalize(vPos).y;
        vec3 col = mix(uBot, uMid, smoothstep(-0.08, 0.25, h));
        col = mix(col, uTop, smoothstep(0.22, 0.85, h));
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(95, 32, 20), mat);
  mesh.name = "sky_dome";
  return { mesh, uniforms: mat.uniforms };
}

export function createSceneCore(THREE, renderer, scene, initialTema = "studio", seed = 2026) {
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = TEMA_PRESETS[initialTema]?.exposure ?? 1.08;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const p0 = TEMA_PRESETS[initialTema] || TEMA_PRESETS.studio;
  scene.fog = new THREE.FogExp2(p0.fogColor, p0.fogDensity);

  const sky = buildSkyDome(THREE, p0);
  scene.add(sky.mesh);

  // PMREMGenerator environment from the sky dome for realistic PBR reflections
  const pmrem = new THREE.PMREMGenerator(renderer);
  pmrem.compileEquirectangularShader();
  const envScene = new THREE.Scene();
  const envSky = buildSkyDome(THREE, p0);
  envScene.add(envSky.mesh);
  const envGround = new THREE.Mesh(
    new THREE.CircleGeometry(80, 24),
    new THREE.MeshBasicMaterial({ color: p0.hemiGround })
  );
  envGround.rotation.x = -Math.PI / 2;
  envGround.position.y = -4;
  envScene.add(envGround);
  let envRT = pmrem.fromScene(envScene, 0.04);
  scene.environment = envRT.texture;

  // Three-point lighting + HemisphereLight (wanvid-story1 standard)
  const keyLight = new THREE.DirectionalLight(p0.keyColor, p0.keyIntensity);
  keyLight.position.set(...p0.keyPos);
  keyLight.castShadow = true;
  keyLight.shadow.mapSize.set(2048, 2048);
  keyLight.shadow.bias = -0.00055;
  keyLight.shadow.normalBias = 0.06;
  keyLight.shadow.camera.near = 1;
  keyLight.shadow.camera.far = 42;
  keyLight.shadow.camera.left = -12;
  keyLight.shadow.camera.right = 12;
  keyLight.shadow.camera.top = 12;
  keyLight.shadow.camera.bottom = -12;
  scene.add(keyLight);

  const fillLight = new THREE.DirectionalLight(p0.fillColor, p0.fillIntensity);
  fillLight.position.set(-9, 6, 7);
  scene.add(fillLight);

  const rimLight = new THREE.DirectionalLight(p0.rimColor, p0.rimIntensity);
  rimLight.position.set(-5, 7, -11);
  scene.add(rimLight);

  const hemiLight = new THREE.HemisphereLight(p0.hemiSky, p0.hemiGround, p0.hemiIntensity);
  scene.add(hemiLight);

  // Subtle perspective grid for tema="grid" (anti-aliasing, selective use only)
  const gridGroup = new THREE.Group();
  gridGroup.name = "tema_grid";
  const gridMain = new THREE.GridHelper(48, 40, 0x60a5fa, 0x254d7a);
  gridMain.position.y = 0.02;
  gridMain.material.transparent = true;
  gridMain.material.opacity = 0.72;
  gridGroup.add(gridMain);
  const gridAccent = new THREE.GridHelper(48, 10, 0xffd426, 0x3b82f6);
  gridAccent.position.y = 0.024;
  gridAccent.material.transparent = true;
  gridAccent.material.opacity = 0.42;
  gridGroup.add(gridAccent);
  gridGroup.visible = p0.showGrid;
  scene.add(gridGroup);

  // Radial horizon mist sprites (never sharp rectangular planes)
  const fogGroup = new THREE.Group();
  const mistTex = new THREE.CanvasTexture(makeRadialSpriteTexture("rgba(235,238,245,0.28)", "rgba(235,238,245,0)"));
  const rng = createDeterministicRng(seed);
  for (let i = 0; i < 8; i++) {
    const mat = new THREE.SpriteMaterial({
      map: mistTex,
      transparent: true,
      depthWrite: false,
      opacity: 0.42,
      color: p0.fogColor,
    });
    const sp = new THREE.Sprite(mat);
    const a = (i / 8) * Math.PI * 2 + rng() * 0.2;
    const d = 19 + rng() * 8;
    sp.position.set(Math.cos(a) * d, 2.2 + rng() * 1.4, Math.sin(a) * d);
    sp.scale.set(18 + rng() * 10, 6.5 + rng() * 3, 1);
    fogGroup.add(sp);
  }
  scene.add(fogGroup);

  // High altitude dust motes (golden atmosphere)
  const dustCount = 120;
  const dustGeo = new THREE.BufferGeometry();
  const dustPos = new Float32Array(dustCount * 3);
  const dustBase = new Float32Array(dustCount * 3);
  for (let i = 0; i < dustCount; i++) {
    const x = (rng() - 0.5) * 18;
    const y = 0.4 + rng() * 6.5;
    const z = (rng() - 0.5) * 18;
    dustPos[i * 3] = dustBase[i * 3] = x;
    dustPos[i * 3 + 1] = dustBase[i * 3 + 1] = y;
    dustPos[i * 3 + 2] = dustBase[i * 3 + 2] = z;
  }
  dustGeo.setAttribute("position", new THREE.BufferAttribute(dustPos, 3));
  const dustMat = new THREE.PointsMaterial({
    color: 0xffe6a6,
    size: 0.06,
    transparent: true,
    opacity: 0.5,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
  });
  const dustPoints = new THREE.Points(dustGeo, dustMat);
  dustPoints.visible = p0.showDust;
  scene.add(dustPoints);

  const tmpC1 = new THREE.Color();
  const tmpC2 = new THREE.Color();
  const tmpV1 = new THREE.Vector3();
  const tmpV2 = new THREE.Vector3();

  let activeTema = initialTema;

  function applyTema(temaA, temaB = temaA, mix = 0) {
    const a = TEMA_PRESETS[temaA] || TEMA_PRESETS.studio;
    const b = TEMA_PRESETS[temaB] || a;
    const k = Math.max(0, Math.min(1, mix));

    sky.uniforms.uTop.value.copy(tmpC1.setHex(a.skyTop)).lerp(tmpC2.setHex(b.skyTop), k);
    sky.uniforms.uMid.value.copy(tmpC1.setHex(a.skyMid)).lerp(tmpC2.setHex(b.skyMid), k);
    sky.uniforms.uBot.value.copy(tmpC1.setHex(a.skyBot)).lerp(tmpC2.setHex(b.skyBot), k);

    scene.fog.color.copy(tmpC1.setHex(a.fogColor)).lerp(tmpC2.setHex(b.fogColor), k);
    scene.fog.density = a.fogDensity + (b.fogDensity - a.fogDensity) * k;

    keyLight.color.copy(tmpC1.setHex(a.keyColor)).lerp(tmpC2.setHex(b.keyColor), k);
    keyLight.intensity = a.keyIntensity + (b.keyIntensity - a.keyIntensity) * k;
    keyLight.position.copy(tmpV1.set(...a.keyPos)).lerp(tmpV2.set(...b.keyPos), k);

    fillLight.color.copy(tmpC1.setHex(a.fillColor)).lerp(tmpC2.setHex(b.fillColor), k);
    fillLight.intensity = a.fillIntensity + (b.fillIntensity - a.fillIntensity) * k;

    rimLight.color.copy(tmpC1.setHex(a.rimColor)).lerp(tmpC2.setHex(b.rimColor), k);
    rimLight.intensity = a.rimIntensity + (b.rimIntensity - a.rimIntensity) * k;

    hemiLight.color.copy(tmpC1.setHex(a.hemiSky)).lerp(tmpC2.setHex(b.hemiSky), k);
    hemiLight.groundColor.copy(tmpC1.setHex(a.hemiGround)).lerp(tmpC2.setHex(b.hemiGround), k);
    hemiLight.intensity = a.hemiIntensity + (b.hemiIntensity - a.hemiIntensity) * k;

    renderer.toneMappingExposure = a.exposure + (b.exposure - a.exposure) * k;

    const gMix = (a.showGrid ? 1 - k : 0) + (b.showGrid ? k : 0);
    gridGroup.visible = gMix > 0.03;
    gridMain.material.opacity = 0.48 * gMix;
    gridAccent.material.opacity = 0.22 * gMix;

    const dMix = (a.showDust ? 1 - k : 0) + (b.showDust ? k : 0);
    dustPoints.visible = dMix > 0.03;
    dustMat.opacity = 0.5 * dMix;

    for (const sp of fogGroup.children) {
      sp.material.color.copy(scene.fog.color);
    }

    const dominant = k < 0.5 ? temaA : temaB;
    if (dominant !== activeTema) {
      activeTema = dominant;
      const dom = TEMA_PRESETS[dominant] || p0;
      envSky.uniforms.uTop.value.setHex(dom.skyTop);
      envSky.uniforms.uMid.value.setHex(dom.skyMid);
      envSky.uniforms.uBot.value.setHex(dom.skyBot);
      envGround.material.color.setHex(dom.hemiGround);
      const nextRT = pmrem.fromScene(envScene, 0.04);
      scene.environment = nextRT.texture;
      envRT.dispose();
      envRT = nextRT;
    }
  }

  function updateAtmosphere(t) {
    const pos = dustGeo.attributes.position.array;
    for (let i = 0; i < dustCount; i++) {
      pos[i * 3] = dustBase[i * 3] + Math.sin(t * 0.25 + i * 0.7) * 0.28;
      pos[i * 3 + 1] = dustBase[i * 3 + 1] + Math.sin(t * 0.35 + i * 1.1) * 0.18;
      pos[i * 3 + 2] = dustBase[i * 3 + 2] + Math.cos(t * 0.2 + i * 0.9) * 0.28;
    }
    dustGeo.attributes.position.needsUpdate = true;
  }

  return {
    keyLight,
    fillLight,
    rimLight,
    hemiLight,
    gridGroup,
    fogGroup,
    dustPoints,
    applyTema,
    updateAtmosphere,
    dispose() {
      envRT.dispose();
      pmrem.dispose();
      mistTex.dispose();
    },
  };
}
