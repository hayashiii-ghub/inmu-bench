// 高い帯を作っているのがどの部品かを、1つずつ消して調べる
import fs from 'fs'; import vm from 'vm';
const s = fs.readFileSync('sound.js', 'utf8').replace('drums(); bass(); stabs(); singers();', 'window.sing = sing; window.SONG = SONG;');
const c = { window: {}, setTimeout, DANCE: { BPM: 133 }, HALL: { TO: 66.53 }, AudioBuffer: class { copyToChannel() {} } }; vm.createContext(c); vm.runInContext(s, c); await c.window.makeSound(); const { sing, SONG } = c.window;
const cut = { all: [], res5: [10], res6: [11], hiss: [15], breath: [14], pulse: [13] };
for (const n of ['p1', 'k1', 'k3', 'c3b']) for (const [k, off] of Object.entries(cut)) { const p = SONG[n], at = p.at.map(r => r.map((v, i) => off.includes(i) ? -90 : v)); fs.writeFileSync(`q_${n}_${k}.f32`, Buffer.from(sing({ ...p, at }, 7, 0, 1).buffer)); }
