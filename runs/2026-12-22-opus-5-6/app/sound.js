// 踊りに合わせた自作の伴奏。録音は使わず、発振器と雑音だけで作る。元の曲とは別の曲
/** 拍0から食堂の終わりまでを1本の音にする */
window.makeSound = async () => {
  const S = 60 / DANCE.BPM, RATE = 44100, ac = new OfflineAudioContext(2, Math.round(HALL.TO * S * RATE), RATE), hz = m => 440 * 2 ** ((m - 69) / 12);
  const out = ac.createDynamicsCompressor(); out.threshold.value = -14; out.ratio.value = 4; out.connect(ac.destination);
  const hiss = ac.createBuffer(1, RATE, RATE), h = hiss.getChannelData(0); for (let i = 0, s = 1; i < RATE; i++) h[i] = (s = s * 16807 % 2147483647) / 1073741823.5 - 1;
  /** 音を1つ置く。b は拍、len は秒、f は高さ(Hz)。[始め, 終わり] ならすべらせ、0 なら雑音 */
  const note = (b, len, vol, f, { type = 'sawtooth', cut, to = cut, kind = 'lowpass', q = .7, a = .004, pan = 0 } = {}) => {
    const t = b * S, e = t + len, g = ac.createGain(), [f0, f1] = [f].flat(); let n, o = g;
    if (f0) { n = ac.createOscillator(); n.type = type; n.frequency.setValueAtTime(f0, t); if (f1) n.frequency.exponentialRampToValueAtTime(f1, e); }
    else { n = ac.createBufferSource(); n.buffer = hiss; n.loop = true; }
    g.gain.setValueAtTime(1e-4, t); g.gain.exponentialRampToValueAtTime(vol, t + a); g.gain.exponentialRampToValueAtTime(1e-4, e); n.connect(g);
    if (cut) { const l = ac.createBiquadFilter(); l.type = kind; l.Q.value = q; l.frequency.setValueAtTime(cut, t); l.frequency.exponentialRampToValueAtTime(to, e); o = o.connect(l); }
    if (pan) { const p = ac.createStereoPanner(); p.pan.value = pan; o = o.connect(p); }
    o.connect(out); n.start(t); n.stop(e);
  };
  const kick = (b, v = 1) => { note(b, .24, .6 * v, [150, 42], { type: 'sine' }); note(b, .02, .2 * v, 0, { cut: 3000 }); };
  const snare = (b, v = 1) => { note(b, .14, .34 * v, 0, { cut: 1500, kind: 'highpass' }); note(b, .1, .3 * v, [200, 130], { type: 'triangle' }); };
  const clap = b => [0, .024, .05].forEach((d, i) => note(b + d, i < 2 ? .03 : .17, .5, 0, { cut: 1700, kind: 'bandpass', q: 1.1 }));
  const hat = (b, v = 1) => note(b, .045, .13 * v, 0, { cut: 8500, kind: 'highpass', pan: .25 }), crash = b => note(b, 1.2, .2, 0, { cut: 5200, kind: 'highpass', pan: -.2 });
  const bass = (b, m) => { note(b, .2, .34, hz(m), { cut: 1100, to: 240, q: 4 }); note(b, .2, .3, hz(m), { type: 'sine' }); };
  const brass = (b, chord, len = .16, v = 1) => chord.forEach((m, i) => [-.07, .07].forEach(d => note(b, len, .085 * v, hz(m + d), { cut: 3600, to: 800, q: 1, a: .012, pan: (i - 1) * .4 })));
  const lead = (b, m, len) => { note(b, len * S, .10, hz(m), { type: 'square', cut: 2800, to: 1200, a: .01, pan: .12 }); note(b, len * S, .05, hz(m + 12.06), { type: 'triangle', pan: -.2 }); };
  const lute = (b, m, v = 1) => { note(b, .9, .2 * v, hz(m), { cut: 2600, to: 420, a: .003, pan: -.15 }); note(b, .5, .1 * v, hz(m + 12), { type: 'triangle', a: .003, pan: .15 }); };

  // 拍4からの12小節は、4つの和音をくり返す
  const CHORDS = [[40, [64, 67, 71]], [36, [64, 67, 72]], [38, [62, 66, 69]], [35, [62, 66, 71]]], bar = b => CHORDS[Math.floor((b - 4) / 4) % 4];
  const RIFF = [[0, 76, .5], [.5, 79, .5], [1, 81, .6], [1.75, 79, .5], [2.5, 76, .5], [3, 74, .5], [3.5, 76, .5], [4, 71, .8], [5, 74, .5], [5.5, 76, .5], [6.25, 79, .6], [7, 76, 1],
    [8, 78, .5], [8.5, 81, .5], [9, 83, .6], [9.75, 81, .5], [10.5, 78, .5], [11, 76, .5], [11.5, 74, .5], [12, 71, .6], [12.75, 74, .6], [13.5, 78, .6], [14.25, 76, .6], [15, 71, 1]];
  // 出だし
  brass(0, [64, 67, 71, 76], .5, 1.3); crash(0); for (const b of [0, 1, 2, 3]) kick(b); for (const b of [1, 3]) clap(b); for (let b = 2; b < 4; b += .25) snare(b, .25 + (b - 2) * .3);
  for (let b = 4; b < 52; b++) {
    const [root, chord] = bar(b), at = (b - 4) % 4, march = b >= 27 && b < 33, pose = b >= 33 && b < 36;
    if (pose) continue;   // 転ぶところは伴奏を止める
    kick(b); if (march) [0, .25, .5, .75].forEach((d, i) => snare(b + d, i ? .32 : .7)); else if (at % 2) clap(b);
    [.25, .5, .75].forEach((d, i) => hat(b + d, i === 1 ? 1 : .4)); bass(b, root); bass(b + .5, root + (at === 3 ? 7 : 12)); if (at === 1) bass(b + .75, root);
    if (!at) for (const d of [0, .75, 1.5, 2.75, 3.5]) if (b + d < 33 || b >= 36) brass(b + d, chord, d === 3.5 ? .26 : .14);
  }
  for (const s of [12, 36]) for (const [d, m, len] of RIFF) if (s + d < 52) lead(s + d, m, len);
  for (const b of [4, 11.5, 19.3, 27, 36, 52]) crash(b);
  note(22.7, .45, .16, 0, { cut: 500, to: 5200, kind: 'bandpass', q: 2, a: .3 });   // 回転ジャンプ
  brass(33.6, [64, 67, 71, 76], .3, 1.3); kick(33.6); note(34, .62, .16, [1500, 260], { type: 'sine', a: .02 }); kick(35.3, .8); snare(35.3, .6);   // 決めと、転ぶところ
  // 走り込んで片手倒立: 小太鼓がだんだん細かく、強くなる
  for (let b = 52; b < 59; b += b < 56 ? .5 : .25) snare(b, .2 + (b - 52) * .09); for (let b = 52; b < 59; b++) { kick(b, .8); bass(b, 40); } note(55, 1.75, .12, 0, { cut: 400, to: 6500, kind: 'bandpass', q: 1.5, a: 1.6 }); brass(59, [64, 67, 71, 76], .24, 1.5); kick(59); crash(59);
  // 食堂: 弦をつまびく。皿が当たる音のあと、がっかりした管の音
  const HIT = 63.57; [[59.75, 57], [60.25, 64], [60.75, 69], [61.25, 72], [61.75, 71], [62.25, 67], [62.75, 64], [63.25, 62]].forEach(([b, m], i) => { lute(b, m); if (i % 2 === 0) lute(b, m - 12, .7); });
  note(HIT - .75, .32, .08, [700, 1500], { type: 'sine', a: .2 }); note(HIT, .3, .8, 0, { cut: 2200, to: 180, q: 2 }); note(HIT, .18, .7, [190, 48], { type: 'sine' });
  [[64.1, 58, .24], [64.6, 57, .24], [65.1, 56, .24]].forEach(([b, m, len]) => note(b, len, .26, [hz(m + .4), hz(m - .3)], { cut: 500, to: 1500, q: 5, a: .05 })); for (let i = 0; i < 6; i++) note(65.6 + i * .15, .10, .26 - i * .03, [hz(55.4), hz(54.7)], { cut: 1300, to: 500, q: 5, a: .02 });
  const tune = await ac.startRendering(), all = [0, 1].map(c => tune.getChannelData(c)); let top = 0; for (const c of all) for (const v of c) top = Math.max(top, Math.abs(v)); for (const c of all) for (let i = 0; i < c.length; i++) c[i] *= .9 / top;   // いちばん大きいところを .9 にそろえ、音割れを防ぐ
  return tune;
};
