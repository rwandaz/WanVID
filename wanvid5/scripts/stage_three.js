/**
 * stage_three.js — Boilerplate Three.js PBR 9:16 super ringkas untuk wanvid5
 * (bikin scene.html sehemat token wanvid4: ~60-110 baris saja per video).
 *
 * Otomatis mengurus: renderer, shadows, ACES tone mapping, sky dome, lighting,
 * overlay badge/caption/chip gaya wanvid4, kamera kontinu, multi-lokasi, dan
 * validator window.__VALIDATE.
 */
import * as THREE from 'three';
import { setLokasiAktif } from '/wanvid5/scripts/engine_aop.js';
import { validateScene } from '/wanvid5/scripts/cek_tabrakan.js';

function injectUI(badgeText = '', chipText = '') {
  const style = document.createElement('style');
  style.textContent = `
    html,body{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:#0d1430}
    canvas{display:block;width:100vw;height:100vh}
    #badge{position:fixed;top:28px;left:42px;font:700 16px Poppins,sans-serif;letter-spacing:.6px;color:#fcd563;background:rgba(13,20,48,.68);padding:6px 14px;border-radius:999px;border:1px solid rgba(252,213,99,.45);pointer-events:none}
    #caption{position:fixed;top:82px;left:42px;right:42px;font:800 35px/1.28 Poppins,sans-serif;color:#f3ecdd;text-shadow:0 4px 16px rgba(13,20,48,.72);pointer-events:none}
    #caption .hl{background:#fcd563;color:#0d1430;padding:2px 11px;border-radius:9px;text-shadow:none;display:inline-block}
    #chip{position:fixed;bottom:56px;left:50%;transform:translateX(-50%);font:700 17px Poppins,sans-serif;color:#0d1430;background:#f3ecdd;padding:9px 20px;border-radius:999px;white-space:nowrap;box-shadow:0 8px 24px rgba(13,20,48,.38);pointer-events:none}
  `;
  document.head.appendChild(style);
  if (badgeText) {
    const b = document.createElement('div'); b.id = 'badge'; b.textContent = badgeText; document.body.appendChild(b);
  }
  const c = document.createElement('div'); c.id = 'caption'; document.body.appendChild(c);
  if (chipText) {
    const ch = document.createElement('div'); ch.id = 'chip'; ch.textContent = chipText; document.body.appendChild(ch);
  }
  return c;
}

function makeSky(top = '#13274c', mid = '#3a6ea5', low = '#a6cadf', hor = '#f4d39d') {
  const cv = document.createElement('canvas'); cv.width = 4; cv.height = 256;
  const ctx = cv.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 256);
  g.addColorStop(0, top); g.addColorStop(0.42, mid); g.addColorStop(0.7, low); g.addColorStop(1, hor);
  ctx.fillStyle = g; ctx.fillRect(0, 0, 4, 256);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.Mesh(new THREE.SphereGeometry(260, 24, 16), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide, fog: false }));
}

export function smooth(p) { return p * p * (3 - 2 * p); }
export function lerp(a, b, k) { return a + (b - a) * k; }

export function sampleCam(keys, p) {
  let a = keys[0], b = keys[keys.length - 1];
  for (let i = 0; i < keys.length - 1; i++) {
    if (p >= keys[i].p && p <= keys[i + 1].p) { a = keys[i]; b = keys[i + 1]; break; }
  }
  const k = smooth((p - a.p) / Math.max(1e-5, b.p - a.p));
  return {
    cx: lerp(a.cx, b.cx, k), cy: lerp(a.cy, b.cy, k), cz: lerp(a.cz, b.cz, k),
    lx: lerp(a.lx, b.lx, k), ly: lerp(a.ly, b.ly, k), lz: lerp(a.lz, b.lz, k),
  };
}

export function buatStage({ badge = '', chip = '', fov = 42, dur = 48, sky, fog = '#c9dceb', exposure = 1.12 } = {}) {
  const qs = new URLSearchParams(location.search);
  const W = parseInt(qs.get('w') || '720', 10);
  const H = parseInt(qs.get('h') || '1280', 10);
  const DUR = parseFloat(qs.get('dur') || String(dur));

  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false);
  renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposure;
  document.body.prepend(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#27476e');
  scene.fog = new THREE.Fog(fog, 78, 220);

  const camera = new THREE.PerspectiveCamera(fov, W / H, 0.5, 380);
  const hemi = new THREE.HemisphereLight('#dceeff', '#7c6244', 1.15);
  const sun = new THREE.DirectionalLight('#ffefc8', 2.25);
  sun.position.set(-55, 82, 48); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.camera.left = -78; sun.shadow.camera.right = 78;
  sun.shadow.camera.top = 78; sun.shadow.camera.bottom = -78; sun.shadow.bias = -0.0004;
  const fill = new THREE.DirectionalLight('#9dc5eb', 0.65); fill.position.set(55, 32, -48);
  scene.add(hemi, sun, fill, makeSky(...(sky || [])));

  const capEl = injectUI(badge, chip);
  const stages = {};

  function lokasi(nama, cfg = {}) {
    const group = new THREE.Group();
    group.name = `lokasi_${nama}`;
    scene.add(group);
    stages[nama] = { group, ...cfg };
    return group;
  }

  function mulai({ beats = [], camKeys = [], stillTimes = [], checkObjects = [], obstacles = [], groundY = 0, onFrame } = {}) {
    window.__STILL_TIMES = stillTimes.length ? stillTimes : beats.map((_, i) => ((i + 0.15) / Math.max(1, beats.length)) * DUR);
    window.setFrame = (t) => {
      const p = Math.max(0, Math.min(1, t / DUR));
      if (camKeys.length) {
        const c = sampleCam(camKeys, p);
        camera.position.set(c.cx, c.cy, c.cz);
        camera.lookAt(c.lx, c.ly, c.lz);
      }
      if (beats.length) {
        const b = beats.find((x) => p <= x.end) || beats[beats.length - 1];
        capEl.innerHTML = b.html;
        if (b.lokasi && stages[b.lokasi]) setLokasiAktif(scene, stages, b.lokasi);
      }
      if (typeof onFrame === 'function') onFrame({ t, p, DUR, scene, camera, sun, hemi, stages });
      renderer.render(scene, camera);
    };
    window.__VALIDATE = () => validateScene({
      scene, camera, times: window.__STILL_TIMES, setFrame: window.setFrame,
      objects: checkObjects, obstacles, groundY,
    });
    window.setFrame(0);
    window.__READY = true;
  }

  return { scene, camera, renderer, sun, hemi, DUR, stages, lokasi, setLokasi: (n) => setLokasiAktif(scene, stages, n), mulai };
}
