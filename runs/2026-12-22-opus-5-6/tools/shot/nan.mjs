// 食堂の人の格子に、壊れた数がないかを調べる
import { HALL, THREE, BODY } from './hallbox.mjs';
for (const L of HALL.CAST) { const play = HALL.act(L.keys, true), pose = n => HALL.figure(play(n), L); const b = new HALL.Robed(new THREE.Group(), L, L.who === undefined ? null : new THREE.Group(), pose); let bad = {};
  for (const n of [933, 940, 970, 1000, 1009, 1018, 1027]) { b.shape(pose(n), n); for (const k in b.g.s) { const { rings, cols, open } = b.g.s[k]; for (let i = 0; i < rings; i++) for (let j = 0; j < cols + (open ? 1 : 0); j++) if (b.g.get(k, i, j).some(v => !Number.isFinite(v))) (bad[k] ||= {})[n] = [i, j]; } }
  console.log(L.who ?? L.face, JSON.stringify(bad)); }
