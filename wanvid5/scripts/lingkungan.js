/**
 * wanvid5/scripts/lingkungan.js
 * Outdoor life upgraded from wanvid-story1:
 * single terrainHeight(x, z), flat-shaded low-poly faceted hills,
 * InstancedMesh grass tufts, branched trees, flapping birds, and water plane.
 */
import { createDeterministicRng, terrainHeight } from "./scene_core.js";
import { createGroundMaps } from "./textures_pbr.js";

export function buatTerrain(THREE, { mode = "alam", seed = 515 } = {}) {
  const g = new THREE.Group();
  g.name = `lingkungan_${mode}`;

  const hexA = mode === "alam" ? "#456338" : mode === "sungai" ? "#3b5949" : "#223044";
  const hexB = mode === "alam" ? "#2f4725" : mode === "sungai" ? "#2a4134" : "#182434";
  const maps = createGroundMaps(THREE, hexA, hexB, [10, 10], seed);

  const geo = new THREE.PlaneGeometry(58, 58, 46, 46);
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const z = pos.getZ(i);
    pos.setY(i, terrainHeight(x, z, mode));
  }
  geo.computeVertexNormals();

  const mat = new THREE.MeshStandardMaterial({
    ...maps,
    flatShading: mode === "alam" || mode === "sungai",
    roughness: 0.92,
    metalness: 0.02,
    bumpScale: 0.04,
  });
  const ground = new THREE.Mesh(geo, mat);
  ground.receiveShadow = true;
  g.add(ground);

  // Water strip for tema="sungai"
  let water = null;
  if (mode === "sungai") {
    water = new THREE.Mesh(
      new THREE.PlaneGeometry(18, 58, 1, 1),
      new THREE.MeshPhysicalMaterial({
        color: 0x1e5f7a,
        metalness: 0.15,
        roughness: 0.08,
        clearcoat: 1.0,
        transparent: true,
        opacity: 0.88,
      })
    );
    water.rotation.x = -Math.PI / 2;
    water.position.y = -0.35;
    g.add(water);
  }

  // InstancedMesh grass tufts around center pad
  if (mode === "alam" || mode === "sungai") {
    const rng = createDeterministicRng(seed + 19);
    const count = 220;
    const bladeGeo = new THREE.ConeGeometry(0.05, 0.34, 4);
    bladeGeo.translate(0, 0.17, 0);
    const bladeMat = new THREE.MeshStandardMaterial({ color: 0x5c803b, roughness: 0.86, flatShading: true });
    const grass = new THREE.InstancedMesh(bladeGeo, bladeMat, count);
    const dummy = new THREE.Object3D();
    let idx = 0;
    for (let i = 0; i < count; i++) {
      const a = rng() * Math.PI * 2;
      const r = 3.2 + rng() * 14;
      const x = Math.cos(a) * r;
      const z = Math.sin(a) * r;
      if (mode === "sungai" && Math.abs(x) < 4.5) continue;
      dummy.position.set(x, terrainHeight(x, z, mode), z);
      dummy.rotation.set((rng() - 0.5) * 0.25, rng() * Math.PI, (rng() - 0.5) * 0.25);
      dummy.scale.setScalar(0.75 + rng() * 0.9);
      dummy.updateMatrix();
      grass.setMatrixAt(idx++, dummy.matrix);
    }
    grass.count = idx;
    grass.receiveShadow = true;
    g.add(grass);
  }

  // Low-poly trees around the outer horizon (keeping river/valley open)
  if (mode === "alam" || mode === "sungai") {
    const rng = createDeterministicRng(seed + 88);
    const trunkMat = new THREE.MeshStandardMaterial({ color: 0x4f3828, roughness: 0.92, flatShading: true });
    const leafMat = new THREE.MeshStandardMaterial({ color: 0x3b6334, roughness: 0.88, flatShading: true });
    for (let i = 0; i < 16; i++) {
      const a = (i / 16) * Math.PI * 2 + (rng() - 0.5) * 0.18;
      // Leave open valley gap along -Z horizon
      if (Math.sin(a) < -0.78 && Math.abs(Math.cos(a)) < 0.45) continue;
      const d = 10 + rng() * 11;
      const x = Math.cos(a) * d;
      const z = Math.sin(a) * d;
      const y = terrainHeight(x, z, mode);
      const tGroup = new THREE.Group();
      const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.22, 1.8, 7), trunkMat);
      trunk.position.y = 0.9;
      tGroup.add(trunk);
      const crown = new THREE.Mesh(new THREE.DodecahedronGeometry(1.15 + rng() * 0.45, 0), leafMat);
      crown.position.y = 2.4;
      crown.scale.y = 0.88;
      tGroup.add(crown);
      tGroup.position.set(x, y, z);
      tGroup.traverse((n) => {
        if (n.isMesh) {
          n.castShadow = true;
          n.receiveShadow = true;
        }
      });
      g.add(tGroup);
    }
  }

  // Simple flapping birds high in the sky
  const birds = [];
  if (mode === "alam" || mode === "sungai" || mode === "siang") {
    const birdMat = new THREE.MeshBasicMaterial({ color: 0x1e293b, side: THREE.DoubleSide });
    for (let i = 0; i < 5; i++) {
      const bg = new THREE.Group();
      const wL = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 0.12), birdMat);
      wL.position.x = -0.22;
      const wR = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 0.12), birdMat);
      wR.position.x = 0.22;
      bg.add(wL, wR);
      g.add(bg);
      birds.push({ group: bg, wL, wR, phase: i * 1.3, radius: 9 + i * 1.8, height: 6.2 + (i % 3) * 0.9 });
    }
  }

  return {
    group: g,
    water,
    update(t) {
      for (const b of birds) {
        const a = t * 0.22 + b.phase;
        b.group.position.set(Math.cos(a) * b.radius, b.height + Math.sin(t * 1.3 + b.phase) * 0.2, Math.sin(a) * b.radius);
        b.group.rotation.y = -a;
        const flap = Math.sin(t * 6.5 + b.phase) * 0.45;
        b.wL.rotation.z = flap;
        b.wR.rotation.z = -flap;
      }
    },
  };
}
