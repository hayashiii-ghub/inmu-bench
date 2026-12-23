import { DANCE, HEAD, headAt, proj, beat } from './side.mjs';
const n = 534, b = beat(n), o = DANCE.pose(b, 2, false), c = DANCE.camera(b); console.log(b.toFixed(3), c.map(x => +x.toFixed(3)).join(), 'HC', o.HC.map(x => x.toFixed(3)).join());
const seen = { eyeO: [990, 505], eyeI: [1105, 513], iris: [1054, 503], irisF: [1225, 497], nose: [1177, 625], alar: [1086, 655], earT: [566, 398], earB: [630, 660], earBk: [490, 480] };
for (const k in HEAD) console.log(k, proj(c, headAt(o, HEAD[k])).map(Math.round).join(), '描画', seen[k].join());
