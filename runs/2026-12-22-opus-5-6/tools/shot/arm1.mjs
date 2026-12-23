import { person, proj } from './hallbox.mjs';
const P = person(0); for (const n of [933, 940, 970, 998, 1004, 1009, 1018, 1027]) { const o = P.at(n), f = p => proj(n, p).map(Math.round).join(',') + ' (' + [...p].map(v => v.toFixed(2)).join(' ') + ')'; console.log(n, '肩', f(o.S[1]), 'ひじ', f(o.E[1]), '手首', f(o.W[1]), '首', f(o.N)); }
