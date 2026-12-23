// 実行: node check.mjs　　振り付け・表情・食堂の人と布・曲が壊れていないかを、画面を出さずに確かめる
import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const box = vm.createContext({ console }); box.window = box;
for (const f of ['three.min.js', 'take.js', 'dance.js', 'face.js', 'body.js', 'hall.js']) vm.runInContext(fs.readFileSync(new URL(f, import.meta.url), 'utf8'), box, { filename: f });
const { DANCE, HALL, TAKE } = box, { BONE } = DANCE, far = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const finite = (v, at) => { if (typeof v === 'number') assert.ok(Number.isFinite(v), `数値が壊れている: ${at}`); else for (const [k, w] of Object.entries(v)) finite(w, `${at}.${k}`); };
const near = (d, want, at) => assert.ok(Math.abs(d - want) < .002, `骨の長さが変わった: ${at} ${d.toFixed(4)} (${want})`);
let count = 0, low = 1; const step = DANCE.BPM / 60 / 30;   // 動画の1コマぶんの拍

for (const [name, sets] of [...Object.entries(TAKE), ['shots', DANCE.SHOTS]]) sets.forEach((keys, i) => keys?.forEach((k, j) => { finite([...k], `${name}[${i}][${j}]`); assert.ok(!j || k[0] > keys[j - 1][0], `時刻の順が逆: ${name}[${i}][${j}]`); }));

for (const linked of [false, true]) for (let b = 0; b < DANCE.BEATS; b += step) {
  finite([...DANCE.camera(b)], `カメラ 拍${b}`);
  DANCE.CREW.forEach((_, i) => {
    const o = DANCE.pose(b, i, linked), at = `屋上 拍${b.toFixed(2)} 人${i + 1}`; finite(o, at); finite([...DANCE.face(b, i)], at + ' 表情'); count++;
    for (const j of [0, 1]) {
      near(far(o.S[j], o.E[j]), BONE.upper, at + ' 上腕'); near(far(o.E[j], o.W[j]), BONE.fore, at + ' 前腕'); near(far(o.J[j], o.K[j]), BONE.thigh, at + ' もも'); near(far(o.K[j], o.A[j]), BONE.shin, at + ' すね');
      low = Math.min(low, o.A[j][1]); assert.ok(o.A[j][1] > BONE.ankle - .02, `足首が床に沈んだ: ${at} ${o.A[j][1].toFixed(3)}`); assert.ok(o.K[j][1] > .03, `ひざが床に沈んだ: ${at} ${o.K[j][1].toFixed(3)}`);
    }
  });
}

for (const [i, L] of HALL.CAST.entries()) {
  const play = HALL.act(L.keys, !L.scarf), arm = L.arm || 1, pose = n => HALL.figure(play(n), L);
  for (let n = 933; n <= 1027; n++) { const o = pose(n), at = `食堂 コマ${n} 人${i + 1}`; finite(o, at); count++; for (const j of [0, 1]) { near(far(o.S[j], o.E[j]), BONE.upper * arm, at + ' 上腕'); near(far(o.E[j], o.W[j]), BONE.fore * arm, at + ' 前腕'); } }
  for (const [k, d] of Object.entries(L.drapes?.(pose, L.w || 1) || {})) if (!d.still) { const cloth = HALL.drape(d.cut, d.cols, d.pin, d.bars, d.start, d); for (let n = 933; n <= 1027; n += 2) cloth.put({ put: (_, r, j, p) => { finite([...p], `布 ${k} コマ${n}`); assert.ok(p.every(v => Math.abs(v) < 6), `布が飛び散った: ${k} コマ${n}`); } }, k, n); }
}
// 曲: 実際に作ってみて、長さ・大きさ・壊れた値がないかを見る
box.setTimeout = setTimeout; box.AudioBuffer = class { constructor(o) { Object.assign(this, o, { data: [] }); } copyToChannel(d, i) { this.data[i] = d; } };
vm.runInContext(fs.readFileSync(new URL('sound.js', import.meta.url), 'utf8'), box, { filename: 'sound.js' });
const tune = await box.makeSound(), peak = tune.data.map(d => d.reduce((m, v) => Math.max(m, Math.abs(v)), 0)); assert.ok(tune.data.every(d => d.length === tune.length && d.every(Number.isFinite)), '曲に壊れた値がある');
assert.ok(Math.abs(tune.length / tune.sampleRate - HALL.TO * 60 / DANCE.BPM) < .001, '曲と映像の長さが違う'); assert.ok(peak.every(v => v > .3 && v < 1), `曲の大きさがおかしい: ${peak}`);
console.log(`問題なし: ${count}体ぶんの姿勢と、${(tune.length / tune.sampleRate).toFixed(2)}秒の曲を確認（足首のいちばん低い高さ ${low.toFixed(3)}m、音のいちばん大きい所 ${Math.max(...peak).toFixed(2)}）`);
