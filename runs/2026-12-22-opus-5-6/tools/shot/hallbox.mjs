// 食堂の人の格子を、画面なしで組み立てて画素に直す
import fs from 'node:fs'; import vm from 'node:vm';
const R = '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'hall.js') s = s.replace('window.HALL = {', 'window.HALL = { px, camera, dolly, Robed, '); vm.runInContext(s, box); }
export const { HALL, DANCE, THREE, BODY } = box, M = DANCE.math, D = Math.PI / 180;
export const proj = (n, P) => { const c = HALL.camera(n), t = c[4] * D, d = M.sub([...P], [c[0], c[1], c[2]]), y = d[1] * Math.cos(t) + d[2] * Math.sin(t), z = -d[1] * Math.sin(t) + d[2] * Math.cos(t); return [957 + d[0] / -z * 1725, 538 - y / -z * 1725]; };
export const person = who => { const L = HALL.CAST.find(l => l.who === who), play = HALL.act(L.keys, true), pose = n => HALL.figure(play(n), L); L.drapes = undefined; const body = new HALL.Robed(new THREE.Group(), L, new THREE.Group(), pose); return { L, body, pose, at: n => { const o = pose(n); body.shape(o); return o; } }; };
