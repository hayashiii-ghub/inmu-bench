// 動画のいすの角の画素から、いすの位置を逆算するための確認: 今のいすの角がどの画素に来るか
import { proj } from './hallbox.mjs';
const c = (x, z, a, w, d) => (X, Y, Z) => [x + X * Math.cos(a) + Z * Math.sin(a), Y, z - X * Math.sin(a) + Z * Math.cos(a)];
for (const [name, x, z, a, w, d] of [['人4', .59, -1.25, 0, .33, .33], ['人2', -.57, -1.25, 0, .36, .34]]) for (const n of [940, 1018]) { const P = c(x, z, a, w, d), f = p => proj(n, p).map(Math.round).join(',');
  console.log(name, n, '背の上端 左', f(P(-w / 2, .865, -d / 2 - .055)), '右', f(P(w / 2, .865, -d / 2 - .055)), ' 前脚の下 左', f(P(-w / 2, 0, d / 2)), '右', f(P(w / 2, 0, d / 2)), ' 後脚の下 左', f(P(-w / 2, 0, -d / 2)), '右', f(P(w / 2, 0, -d / 2)), ' 前の桟', f(P(0, .36, d / 2)), f(P(0, .24, d / 2))); }
