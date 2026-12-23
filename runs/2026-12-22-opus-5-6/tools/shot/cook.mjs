// 料理人: 後ろ向きのコマで、えりの後ろの上端が動画の画素に来る「えりの前」の位置を逆算する
import fs from 'node:fs'; import vm from 'node:vm';
const R = '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/', box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) { let s = fs.readFileSync(R + f, 'utf8'); if (f === 'hall.js') s = s.replace('window.HALL = {', 'window.HALL = { px, camera, dolly, '); vm.runInContext(s, box); }
const { HALL, DANCE } = box, M = DANCE.math, D = Math.PI / 180;
const proj = (n, P) => { const c = HALL.camera(n), t = c[4] * D, d = M.sub([...P], [c[0], c[1], c[2]]), y = d[1] * Math.cos(t) + d[2] * Math.sin(t), z = -d[1] * Math.sin(t) + d[2] * Math.cos(t); return [957 + d[0] / -z * 1725, 538 - y / -z * 1725]; };
// 往復の確認
const q = proj(960, [...HALL.px(960, 1500, 400, .4)]); if (Math.hypot(q[0] - 1500, q[1] - 400) > .5) throw Error('投影が合わない ' + q);
const w = .92, face = (n, yaw, p) => yaw + Math.atan2(-p[0], HALL.dolly(n)[0] - p[2]) / D;
for (const [n, u, v, z, yaw, pit] of [[979, 1399, 313, .30, -88, 12], [981, 1400, 300, .27, -112, 9], [984, 1402, 292, .26, -124, 6], [988, 1411, 288, .26, -129, 4], [991, 1412, 283, .27, -131, 3], [995, 1431, 276, .30, -125, 1], [998, 1452, 272, .32, -118, 0], [1000, 1464, 270, .34, -113, 0], [1002, 1480, 266, .36, -107, 0], [1004, 1506, 262, .38, -97, 0], [1006, 1530, 258, .39, -89, 0], [1010, 1570, 250, .42, -78, 0], [1013, 1590, 248, .42, -70, 0]]) {
  let c = [u - 90, v + 60]; for (let k = 0; k < 40; k++) { const p = [...HALL.px(n, c[0], c[1], z)], qC = M.euler(face(n, yaw, p), pit, 0), C = M.sub(p, M.qrot(qC, [0, .055, .070 * w])), t = proj(n, M.add(C, M.qrot(qC, [0, .139, -.069 * w]))); c = [c[0] + u - t[0], c[1] + v - t[1]]; }
  console.log(n, 'c:', c.map(Math.round).join(), 'z', z, '1mの画素数', Math.round(1725 / (HALL.dolly(n)[0] - z)));
}
