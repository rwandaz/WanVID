/**
 * cek_tabrakan.js — Validator logika & anti-tembus otomatis untuk wanvid5 (Three.js).
 * Dipanggil oleh render_three.mjs sebelum membuat sheet.jpg / render akhir:
 *   - Cek tabrakan Box3 antar objek solid terdaftar (window.__CHECK_OBJECTS)
 *   - Cek garis pandang kamera (Raycaster) di setiap timestamp window.__STILL_TIMES
 *   - Cek apakah objek darat melayang terlalu tinggi di atas groundY
 */
import * as THREE from 'three';

export function validateScene({ scene, camera, times, setFrame, objects = [], obstacles = [], groundY = 0 }) {
  const issues = [];
  const raycaster = new THREE.Raycaster();
  const camPos = new THREE.Vector3();
  const target = new THREE.Vector3();

  // 1. Cek posisi vertikal objek darat (tidak melayang / tenggelam berlebihan)
  for (const item of objects) {
    if (!item?.obj || item.kind !== 'land') continue;
    item.obj.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(item.obj);
    const dy = box.min.y - groundY;
    if (dy > 0.35) {
      issues.push(`[MELAYANG] ${item.name}: min.y=${box.min.y.toFixed(2)} (harus menapak di y=${groundY.toFixed(2)})`);
    }
  }

  // 2. Cek tabrakan Box3 antar pasangan objek solid di tiap timestamp
  const sampleTimes = Array.isArray(times) && times.length > 0 ? times : [0];
  const seenPairs = new Set();
  for (const t of sampleTimes) {
    if (typeof setFrame === 'function') setFrame(t);
    scene.updateMatrixWorld(true);

    const boxes = objects
      .filter((x) => x?.obj && x.obj.visible !== false && x.solid !== false)
      .map((x) => ({
        name: x.name || 'obj',
        box: new THREE.Box3().setFromObject(x.obj).expandByScalar(-(x.margin ?? 0.25)),
        allowOverlap: x.allowOverlap || [],
      }));

    for (let i = 0; i < boxes.length; i++) {
      for (let j = i + 1; j < boxes.length; j++) {
        const a = boxes[i], b = boxes[j];
        if (a.allowOverlap.includes(b.name) || b.allowOverlap.includes(a.name)) continue;
        if (a.box.intersectsBox(b.box)) {
          const key = `${a.name}<->${b.name}`;
          if (!seenPairs.has(key)) {
            seenPairs.add(key);
            issues.push(`[TABRAKAN] ${a.name} menembus ${b.name} pada t=${t.toFixed(1)}s`);
          }
        }
      }
    }

    // 3. Cek garis pandang kamera (Raycaster ke target lihat)
    if (obstacles.length > 0) {
      camera.getWorldPosition(camPos);
      const dir = new THREE.Vector3();
      camera.getWorldDirection(dir);
      const lookDist = 38;
      target.copy(camPos).addScaledVector(dir, lookDist);
      raycaster.set(camPos, dir);
      raycaster.far = lookDist * 0.65;
      const hits = raycaster.intersectObjects(obstacles, true);
      if (hits.length > 0) {
        issues.push(`[KAMERA TERHALANG] t=${t.toFixed(1)}s terhalang objek pada jarak ${hits[0].distance.toFixed(1)}`);
      }
    }
  }

  return issues;
}
