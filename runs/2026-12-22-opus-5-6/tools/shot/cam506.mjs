// 横顔のカットで、世界の点が画面のどこに出るか: APP=… node cam506.mjs コマ…
import fs from 'node:fs'; import vm from 'node:vm'; const A = process.env.APP, box = vm.createContext({ console }); box.window = box; for (const f of ['take.js', 'dance.js']) vm.runInContext(fs.readFileSync(A + f, 'utf8'), box);
const { DANCE } = box, { sub, add, qrot } = DANCE.math; console.log(Object.keys(DANCE).join());
for (const n of process.argv.slice(2)) { const b = ((n - 1) / 30 - 4.189) * 133 / 60, p = DANCE.pose(b, 2, false), c = DANCE.camera(b); console.log(n, 'cam', JSON.stringify(c), 'C', p.C.map(v => v.toFixed(3)).join(), 'N', p.N.map(v => v.toFixed(3)).join(), 'HC', p.HC.map(v => v.toFixed(3)).join()); }
