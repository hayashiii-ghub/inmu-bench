// 人1の左ひじ: 机に載せたひじの右端が動画の線に来るかを確かめる
import { person, proj, HALL } from './hallbox.mjs'; const P = person(0), play = HALL.act(P.L.keys, true), T = { 936: 497, 970: 454, 985: 422, 1000: 379 };
const tryIt = (n, l, lp) => { const s = { ...play(n) }; s.l = [...HALL.px(n, ...l)]; s.lp = lp; const o = HALL.figure(s, P.L); return [proj(n, o.E[0]).map(Math.round).join(), [...o.E[0]].map(v => v.toFixed(2)).join(), '右端', Math.round(proj(n, [o.E[0][0] + .045, o.E[0][1], o.E[0][2]])[0]), '目標', T[n]].join(' '); };
for (const z of [-.60, -.66]) for (const lp of [[1, -.6, 0], [1, -1, 0], [.6, -1, 0]]) console.log(z, lp.join(), '\n ', [[936, 415], [970, 370], [985, 335], [1000, 290]].map(([n, u]) => n + ': ' + tryIt(n, [u, 680, z], lp)).join('\n  '));
