// 歌の区切りごとに、飾りなしの声だけを js_名前.f32 に書く
import fs from 'fs'; import vm from 'vm';
const s = fs.readFileSync('sound.js', 'utf8').replace('drums(); bass(); stabs(); singers();', 'window.parts = Object.entries(SONG).map(([n, p]) => [n, sing(p, 1, 0, 1, .004)]);');
const c = { window: {}, setTimeout, DANCE: { BPM: 133 }, HALL: { TO: 66.53 }, AudioBuffer: class { copyToChannel() {} } }; vm.createContext(c); vm.runInContext(s, c); await c.window.makeSound();
for (const [n, y] of c.window.parts) fs.writeFileSync('js_' + n + '.f32', Buffer.from(y.buffer)); console.log(c.window.parts.length, '区切り');
