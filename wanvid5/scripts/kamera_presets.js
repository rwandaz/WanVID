/**
 * wanvid5/scripts/kamera_presets.js
 * Three.js port of wanvid4/scripts/kamera_presets.py + continuous Hann-window smoothing.
 */

export function orbit_halus({ target = [0, 0.72, 0], yaw_a = 22, yaw_b = 40, pitch = 18, jarak = 9.8, fov = 32 } = {}) {
  return { target, yaw: [yaw_a, yaw_b], pitch: [pitch, pitch], jarak: [jarak, jarak], fov };
}

export function dolly_in({ target = [0, 0.56, 0.55], yaw = 28, pitch = 16, jarak_a = 9.6, jarak_b = 7.2, fov = 32 } = {}) {
  return { target, yaw: [yaw - 3, yaw + 3], pitch: [pitch, pitch], jarak: [jarak_a, jarak_b], fov };
}

export function drone_follow({ target = [0, 1.12, 0], yaw_a = 24, yaw_b = 14, pitch = 16, jarak = 13.8, fov = 32 } = {}) {
  return { target, yaw: [yaw_a, yaw_b], pitch: [pitch, pitch], jarak: [jarak, jarak], fov };
}

export function wide_reveal({ target = [0, 0.96, 0], yaw_a = 28, yaw_b = 16, pitch_a = 16, pitch_b = 22, jarak_a = 12.2, jarak_b = 14.2, fov = 32 } = {}) {
  return { target, yaw: [yaw_a, yaw_b], pitch: [pitch_a, pitch_b], jarak: [jarak_a, jarak_b], fov };
}

export function focus_detail({ target = [0, 0.48, 0.72], yaw = 18, pitch = 14, jarak = 6.8, fov = 32 } = {}) {
  return { target, yaw: [yaw - 2, yaw + 2], pitch: [pitch, pitch], jarak: [jarak, jarak], fov };
}

function easeHalus(u) {
  const x = Math.max(0, Math.min(1, u));
  return x * x * (3 - 2 * x);
}

function evalRawPreset(shot, u) {
  const e = easeHalus(u);
  const lerp = (a, b) => a + (b - a) * e;
  return {
    tx: shot.target[0],
    ty: shot.target[1],
    tz: shot.target[2],
    yaw: lerp(shot.yaw[0], shot.yaw[1]),
    pitch: lerp(shot.pitch[0], shot.pitch[1]),
    jarak: lerp(shot.jarak[0], shot.jarak[1]),
    fov: shot.fov ?? 32,
  };
}

/**
 * Evaluate a continuous camera track across chapters/steps using a Hann-window filter (N=13),
 * matching wanvid4's silky-smooth camera behavior.
 */
export function evalHannCamera(steps, t, windowSec = 0.85, taps = 13) {
  const sampleAt = (ts) => {
    const s = steps.find((st) => ts >= st.start && ts < st.end) || steps[steps.length - 1];
    const dur = Math.max(0.001, s.end - s.start);
    return evalRawPreset(s.cam, (ts - s.start) / dur);
  };

  let wSum = 0;
  const acc = { tx: 0, ty: 0, tz: 0, yaw: 0, pitch: 0, jarak: 0, fov: 0 };
  const half = windowSec * 0.5;
  for (let i = 0; i < taps; i++) {
    const u = taps === 1 ? 0.5 : i / (taps - 1);
    const w = 0.5 * (1 - Math.cos(2 * Math.PI * u));
    const offset = (u - 0.5) * 2 * half;
    const p = sampleAt(Math.max(0, t + offset));
    acc.tx += p.tx * w;
    acc.ty += p.ty * w;
    acc.tz += p.tz * w;
    acc.yaw += p.yaw * w;
    acc.pitch += p.pitch * w;
    acc.jarak += p.jarak * w;
    acc.fov += p.fov * w;
    wSum += w;
  }

  for (const k of Object.keys(acc)) acc[k] /= Math.max(1e-6, wSum);
  return acc;
}

export function applyCameraPose(camera, pose) {
  const yawRad = (pose.yaw * Math.PI) / 180;
  const pitchRad = (pose.pitch * Math.PI) / 180;
  const dist = pose.jarak;
  const cx = pose.tx + Math.sin(yawRad) * Math.cos(pitchRad) * dist;
  const cy = pose.ty + Math.sin(pitchRad) * dist;
  const cz = pose.tz + Math.cos(yawRad) * Math.cos(pitchRad) * dist;
  camera.position.set(cx, cy, cz);
  camera.fov = pose.fov;
  camera.updateProjectionMatrix();
  camera.lookAt(pose.tx, pose.ty, pose.tz);
}
