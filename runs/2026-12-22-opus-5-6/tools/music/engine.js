  const RATE = 44100, SEC = 60 / DANCE.BPM, N = Math.round(HALL.TO * SEC * RATE);
  const { PI, sin, cos, exp, min, max, abs } = Math, dB = v => 10 ** (v / 20), hz = m => 440 * 2 ** ((m - 69) / 12);
  const dice = s => () => (s = s * 48271 % 2147483647) / 1073741823.5 - 1;
  const curve = (t, x) => { let i = 1; while (i < t.length - 1 && t[i][0] < x) i++; const [a, b] = [t[i - 1], t[i]]; return a[1] + (b[1] - a[1]) * max(0, min(1, (x - a[0]) / (b[0] - a[0]))); };
  const rms = y => Math.sqrt(y.reduce((s, v) => s + v * v, 0) / y.length);
  const L = new Float32Array(N), R = new Float32Array(N);
  const put = (y, beat, gl, gr = gl) => { for (let i = 0, j = Math.round(beat * SEC * RATE); i < y.length && j < N; i++, j++) if (j >= 0) { L[j] += y[i] * gl; R[j] += y[i] * gr; } };
  const make = (sec, f) => { const y = new Float32Array(sec * RATE | 0); for (let i = 0; i < y.length; i++) y[i] = f(i / RATE, i); return y; };
  // 響き(帯域を通すフィルター)。k は幅÷高さ、山の高さは 1
  const band = (f, k) => { const g = Math.tan(PI * f / RATE), t = 1 / (1 + g * (g + k)); let a = 0, b = 0; return x => { const v = x - b, p = t * (a + g * v), q = b + g * p; a = 2 * p - a; b = 2 * q - b; return k * p; }; };

  // ---- 太鼓 ----
  const drums = () => {
    let p = -.295; const kick = make(.29, t => { const m = t * 1000, y = sin(2 * PI * p) * curve(KICK, m); p += (37.1 + 81.5 * exp(-m / 61.7) + 196 * exp(-m / 15.9) + 458 * exp(-m / 2.1)) / RATE; return y; });
    // 雑音の一打: 帯の中心Hz, 強さdB, 10ミリ秒ごとに下がるdB
    const hit = (bands, seed) => { const r = dice(seed), y = new Float32Array(.24 * RATE | 0), n = y.map(r); for (const [f, g, fall] of bands) { const x = n.map(band(f, .7)), a = dB(g) / rms(x); for (let i = 0; i < y.length; i++) y[i] += x[i] * a * dB(-fall * i / RATE * 100) * min(1, (y.length - i) / 900); } return y; };
    const clap = hit(CLAP, 11), hat = hit(HAT, 23), tick = hit(TICK, 37);
    HATS.forEach((bar, i) => [...bar].forEach((c, q) => { if (c === '.') return; const kind = q % 8 === 0 ? tick : q % 8 === 4 || q === 3 ? clap : hat; put(kind, 4 + i * 4 + q / 4 - .015, dB(3 * (c - 9))); }));
    for (let b = 4; b < 67; b++) if (b < 57 || b > 59) put(kick, b - .0026, 1);
    [[57.96, -15], [58.46, -16], [58.94, -6]].forEach(([b, g]) => put(clap, b, dB(g))); put(make(.12, t => sin(2 * PI * (90 * t + 1.2 * (1 - exp(-t / .02)))) * exp(-t / .03)), 58.94, .02);
    const r = dice(5), boom = [band(110, 1.6), band(420, 1.8), band(4500, 1.4)]; // 前の場面から残る響き
    put(make(.5, t => { const x = r(); return boom[0](x) * dB(-3 - 60 * t) + boom[1](x) * dB(-12 - 75 * t) + boom[2](x) * dB(-18 - 300 * t); }), 0, 1, -.6);
  };

  // ---- 低音 ---- 1小節を8つに分けた音。F2・D#2・G2 は1オクターブ下が薄く混ざる
  const bass = () => BASS.forEach((bar, i) => bar.split(' ').forEach((m, q, all) => {
    if (m === '.') return; const at = 4 + i * 4 + q / 2, f = hz(+m), low = +m > 38 || i === 12 ? 2 : 1, n = 8 * low, long = q === 0 && all[1] !== '.' ? .74 : q === 1 ? .27 : .5, from = q === 1 ? at + .25 : at;
    const amp = Array.from({ length: n }, (_, h) => dB(curve(BASS_TONE, f * (h + 1) / low) - (low > 1 && h > 1 && (h % 2 === 0 || i === 12) ? 6 : 0)));
    put(make(long * SEC, t => { let y = 0; for (let h = 0; h < n; h++) y += amp[h] * sin(2 * PI * f * (h + 1) / low * t + h); return y * min(1, t / .008, (long * SEC - t) / .012); }), from - .004, 1);
  }));

  // ---- ひずんだ音 ---- [拍, 長さ, 強さdB, 時間の形, 帯の形, 音, 強さdB, 音, 強さdB…]。形は1文字が 3dB 刻みで、0 が山、f が 45dB 下
  const HISS = [0, 0, 0, 0, 0, .15, .35, .5, .65, .8]; // 帯ごとの、雑音の割合
  const WAVE = make(2048 / RATE, (_, i) => sin(2 * PI * i / 2048));
  const stabs = () => {
    const fog = [0, 1].map(side => HISS.map((q, b) => { if (!q) return; const r = dice(90 + side), f = Math.sqrt(EDGE[b] * EDGE[b + 1]), pass = band(f, (EDGE[b + 1] - EDGE[b]) / f), y = make(.8, () => pass(r())), a = Math.sqrt(q) / rms(y); return y.map(v => v * a); }));
    STABS.forEach(([at, len, level, time, tone, ...notes], i) => [0, 1].forEach(side => {
      const r = dice(i * 2 + side + 3), n = len * SEC * RATE | 0, y = new Float32Array(n), loud = b => dB(-3 * parseInt(tone[b], 16)), shape = [...time].map((c, q) => [(q + .5) * n / 4, level - 3 * parseInt(c, 16)]), parts = [], full = new Float32Array(11);
      for (let k = 0; k < notes.length; k += 2) { const f = hz(notes[k] + (side - .5) * .06), a = dB(notes[k + 1]); for (let h = 1; h * f < 14000; h++) { const b = EDGE.findIndex(e => e > h * f) - 1; if (b >= 0) { parts.push([k, h, b, a]); full[b] += a * a / 2; } } }
      for (let k = 0; k < notes.length; k += 2) {
        const wave = new Float32Array(2049), step = 2048 * hz(notes[k] + (side - .5) * .06) / RATE; let p = 0;
        for (const [q, h, b, a] of parts) if (q === k) { const g = a * loud(b) * Math.sqrt((1 - (HISS[b] || 0)) / full[b]), s = (r() + 1) * 1024 | 0; for (let j = 0; j <= 2048; j++) wave[j] += g * WAVE[(h * j + s) & 2047]; }
        for (let j = 0; j < n; j++) { const x = p | 0; y[j] += wave[x] + (wave[x + 1] - wave[x]) * (p - x); p = (p + step) % 2048; }
      }
      fog[side].forEach((f, b) => { if (!f) return; const a = loud(b), from = (r() + 1) * 8000 | 0; for (let j = 0; j < n; j++) y[j] += f[from + j] * a; });
      for (let j = 0, g = 0; j < n; j++) { if (j % 32 === 0) g = dB(curve(shape, j)) * min(1, j / 350, (n - j) / 660); y[j] *= g; }
      put(y, at, side ? .12 : 1, side ? 1 : .12);
    }));
  };
