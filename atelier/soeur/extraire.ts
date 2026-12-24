import * as THREE from 'three';
import { Personnage } from '/home/claude/Low-Ruins/src/perso';
(window as any).exporter = () => {
  const P = new Personnage('soeur'), poses: any = {
    debout: () => { P.animer(1, { v: 0, phase: 0, vent: 1.4 } as any); },
    montre: () => { P.animer(2, { v: 0, phase: 0, vent: 1.6 } as any); P.epaules[1].rotation.set(-1.5, -0.12, 0.05); P.coudes[1].rotation.set(-0.06, 0, 0); P.tete.rotation.set(0, 0.3, 0); P.tendre(); },
    marche: () => { P.animer(3, { v: 2.6, phase: 0.42, vent: 1.4 } as any); },
    penche: () => { P.animer(1.5, { v: 0, phase: 0, vent: 0.8 } as any); P.torse.rotation.set(0.62, 0, 0); P.tete.rotation.set(0.42, 0, 0.1); for (const i of [0, 1]) { P.epaules[i].rotation.set(-0.7, 0, 0); P.coudes[i].rotation.set(-0.5, 0, 0); } P.tendre(); },
  }, out: any = {};
  for (const k in poses) { poses[k](); P.groupe.updateMatrixWorld(true); const pos: number[] = [], nor: number[] = [], col: number[] = []; let mats: any = {};
    P.groupe.traverse((o: any) => { if (!o.isMesh || !o.visible) return; let g = o.geometry; if (g.index) g = g.toNonIndexed(); const a = g.attributes.position, n = g.attributes.normal, nm = new THREE.Matrix3().getNormalMatrix(o.matrixWorld), v = new THREE.Vector3(), M = Array.isArray(o.material) ? o.material : [o.material], gr = g.groups.length && Array.isArray(o.material) ? g.groups : [{ start: 0, count: a.count, materialIndex: 0 }];
      for (const q of gr) { const m = M[q.materialIndex], c = m.color ? m.color.clone().convertLinearToSRGB() : new THREE.Color(1, 1, 1); const e = m.isMeshBasicMaterial ? 1 : 0; mats[c.getHexString() + e] = (mats[c.getHexString() + e] || 0) + q.count / 3; for (let i = q.start; i < q.start + q.count && i < a.count; i++) { v.fromBufferAttribute(a, i).applyMatrix4(o.matrixWorld); pos.push(v.x, v.y, v.z); v.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); nor.push(v.x, v.y, v.z); col.push(c.r, c.g, c.b, e); } } });
    out[k] = { pos, nor, col, mats }; }
  return out; };
