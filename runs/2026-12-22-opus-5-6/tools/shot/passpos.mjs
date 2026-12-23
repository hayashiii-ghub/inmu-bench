// 横顔のカットで、通る人の頭の中心と肩が画面のどこに来るか（幅・高さに対する割合）
import { DANCE, proj, beat } from './side.mjs'; const F = process.argv.slice(2).map(Number);
for (const n of F) { const b = beat(n), c = DANCE.camera(b); console.log(n, b.toFixed(3), 'cam', c.map(v => v.toFixed(2)).join(), ...[2, 1, 3, 4].map(i => { const p = DANCE.pose(b, i, false), a = proj(c, p.HC), d = c[2] - p.HC[2], s = p.S.map(v => (proj(c, v)[0] / 1914).toFixed(2)); return `| ${i}: x${(a[0] / 1914).toFixed(2)} y${(a[1] / 1076).toFixed(2)} 距離${d.toFixed(2)} 肩${s.join('/')}`; })); }
