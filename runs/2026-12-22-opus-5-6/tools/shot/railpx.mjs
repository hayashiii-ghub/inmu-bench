// 描画の手すり(角の高さ)の画素: 屋上の奥の角と右端
import { DANCE, proj, beat } from './side.mjs'; for (const n of process.argv.slice(2)) { const c = DANCE.camera(beat(+n)); console.log(n, 'cam', c.map(v => v.toFixed(3)).join(' '), '水平線', (538 + 538 / Math.tan(c[5] * Math.PI / 360) * Math.tan(c[4] * Math.PI / 180)).toFixed(0)); }
