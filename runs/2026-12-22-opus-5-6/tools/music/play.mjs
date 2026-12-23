// 楽器ごと、または全部を鳴らして .f32 に書く: node play.mjs drums bass stabs singers all
import fs from 'fs'; import vm from 'vm';
const src = fs.readFileSync(process.env.SRC || 'sound.js', 'utf8');
for (const w of process.argv.slice(2)) {
  let s = src; if (w !== 'all') s = s.replace('drums(); bass(); stabs(); singers();', w + '();').replace('v * min(1, .98 / top)', 'v'); else if (process.env.RAW) s = s.replace('v * min(1, .98 / top)', 'v');
  const c = { window: {}, setTimeout, DANCE: { BPM: 133 }, HALL: { TO: 66.53 }, AudioBuffer: class { constructor(o) { this.o = o; this.c = []; } copyToChannel(d, i) { this.c[i] = d; } } }; vm.createContext(c); const t = Date.now(); vm.runInContext(s, c);
  const b = await c.window.makeSound(), o = new Float32Array(b.o.length * 2); for (let i = 0; i < b.o.length; i++) { o[2 * i] = b.c[0][i]; o[2 * i + 1] = b.c[1][i]; } fs.writeFileSync('out_' + w + '.f32', Buffer.from(o.buffer)); console.log(w, Date.now() - t + 'ms', b.o.length);
}
