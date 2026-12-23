// ざらつきの調べ用: 区切り × 息の境目 × ゆらぎ の組み合わせを、歌い手の重ね方もまねて書き出す
import fs from 'fs'; import vm from 'vm';
const s = fs.readFileSync('sound.js', 'utf8').replace('drums(); bass(); stabs(); singers();', 'window.sing = sing; window.SONG = SONG; window.CAST = CAST;');
const c = { window: {}, setTimeout, DANCE: { BPM: 133 }, HALL: { TO: 66.53 }, AudioBuffer: class { copyToChannel() {} } }; vm.createContext(c); vm.runInContext(s, c); await c.window.makeSound(); const { sing, SONG, CAST } = c.window; fs.mkdirSync('rough', { recursive: true });
for (const [n, p] of Object.entries(SONG)) for (const fv of [800, 1300, 2000, 3000, 4500, 7000, 12000]) for (const jit of [.004, .009, .015]) {
  const at = p.at.map(k => { const q = [...k]; q[14] = Math.max(k[14], k[13] + 10 * Math.log10(44100 / 4 / (440 * 2 ** ((k[1] - 69) / 12)))); return q; }), wide = [...p.wide.slice(0, 8), fv]; let out;
  CAST[p.cast].forEach(([pan, cents, shift, gain, late], j) => { const y = sing({ wide, at }, 7 + j, cents, shift, jit), d = Math.round(late * 60 / 133 * 44100), g = pan ? gain / 2 : gain; out ??= new Float32Array(y.length); for (let i = d; i < out.length; i++) out[i] += y[i - d] * g; });
  fs.writeFileSync(`rough/${n}_${fv}_${jit}.f32`, Buffer.from(out.buffer));
}
