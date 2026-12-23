// 横顔のカットを画面なしで組み立て、目印の点を画素に直す
import fs from 'node:fs'; import vm from 'node:vm';
const R = process.env.APP || '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'dance.js') s = s.replace('  return rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 });', '  if (root.HOOK) root.HOOK(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 }, i); return rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 });'); if (f === 'body.js') s = s.replace('BODY = {', 'BODY = { scalp, slope, lineAt, HAIR3, '); vm.runInContext(s, box); }
export const ctx = box; export const { DANCE, THREE, FACE, BODY, Dancer } = box, M = DANCE.math, D = Math.PI / 180;
export const beat = n => ((n - 1) / 30 - 4.189) * 133 / 60;
export const proj = (c, P) => { const y = -c[3] * D, p = -c[4] * D, d = M.sub(P, c.slice(0, 3)), X = d[0] * Math.cos(y) + d[2] * Math.sin(y), Z = -d[0] * Math.sin(y) + d[2] * Math.cos(y), Y2 = d[1] * Math.cos(p) - Z * Math.sin(p), Z2 = d[1] * Math.sin(p) + Z * Math.cos(p), f = 538 / Math.tan(c[5] * D / 2); return [957 + X / -Z2 * f, 538 - Y2 / -Z2 * f]; };
// 頭の座標での目印。右ほお側（画面の手前）が x<0
const e = FACE.FACES[2], ear = v => { const s = -1, k = e.ear || 1, q = new THREE.Vector3(v[0] * s * k, v[1] * .98 * k, v[2] * (e.earW || 1.18) * k).applyEuler(new THREE.Euler(-.28, s * -.46, s * -.06, 'YXZ')); return [q.x + s * .0738, q.y - .0150 - (e.earY || 0), q.z - .0130 + (e.earZ || 0)]; };
export const HEAD = { eyeO: [-.0462, -.0020, .0735], eyeI: [-.0180, -.0040, .0845], iris: [-.0320, .0002, .0870], irisF: [.0320, .0002, .0870], nose: [-.0020, -.0300, .1090], alar: [-.0200, -.0350, .0880], earT: ear([.009, .031, 0]), earB: ear([.007, -.033, 0]), earBk: ear([.012, .004, -.019]) };
export const headAt = (o, v) => M.add(o.HC, M.qrot(o.qH, M.mul(M.add([0, -.021 / 1.035, 0], v), 1.035)));
