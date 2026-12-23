import { person, proj } from './hallbox.mjs';
const [who, ...ns] = process.argv.slice(2).map(Number), P = person(who), f = q => q.map(Math.round).join(',');
for (const n of ns) { const o = P.at(n), G = P.body.g; console.log(`== ${who} n=${n}  肩 左${f(proj(n, o.S[0]))} 右${f(proj(n, o.S[1]))}  ひじ 左${f(proj(n, o.E[0]))} 右${f(proj(n, o.E[1]))}`);
  for (const r of [12, 11, 10, 9, 8, 7, 6, 5, 4]) console.log('輪' + r, [10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38].map(c => c + ':' + f(proj(n, G.get('top', r, c)))).join(' '));
  for (const k of ['sl', 'sr']) for (const i of [0, 1, 2, 3, 4, 5]) console.log(k, i, [0, 5, 10, 15].map(c => c + ':' + f(proj(n, G.get(k, i, c)))).join(' ')); }
