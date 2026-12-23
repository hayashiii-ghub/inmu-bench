// 人1の鼻先が動画と同じ画素に来る e（両目の間）を求める
import { person, proj, HALL, DANCE } from './hallbox.mjs'; const P = person(0), play = HALL.act(P.L.keys, true), { add, sub, qrot } = DANCE.math;
const V = { 1000: [338, 506], 1002: [324, 499], 1004: [305, 481], 1005: [292, 483], 1006: [282, 476], 1008: [271, 472], 1010: [254, 473], 1012: [253, 477], 1014: [256, 484], 1015: [262, 490], 1016: [277, 506], 1018: [287, 513], 1019: [298, 525], 1021: [310, 535], 1022: [321, 542], 1023: [333, 559], 1024: [349, 582], 1025: [356, 592], 1026: [361, 598], 1027: [362, 602] };
const tip = [0, +(process.argv[2] || -.032), +(process.argv[3] || .120)];
for (const n in V) { const s = play(+n), o = HALL.figure(s, P.L), t = proj(+n, add(o.HC, qrot(o.qH, tip))), e = proj(+n, s.e); console.log(n, '描画の鼻', t.map(Math.round).join(), '動画', V[n].join(), 'ずれ', Math.round(V[n][0] - t[0]), Math.round(V[n][1] - t[1]), ' e→', [Math.round(e[0] + V[n][0] - t[0]), Math.round(e[1] + V[n][1] - t[1])].join()); }
