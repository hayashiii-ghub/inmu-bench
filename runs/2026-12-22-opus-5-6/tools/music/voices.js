
  // ---- 歌 ---- 声帯の代わりのパルスと息の雑音を、口の形にあたる6つの響きに通す。低い所はパルス、高い所は息が多い(境目 wide[8])
  // 数値の並び: 拍, 高さ, 響き1〜4の位置Hz, 響き1〜6の強さdB, 基音dB, 声dB, 息dB, 子音の雑音dB, その高さHz, 1オクターブ下の声%, これより低い所を切るHz
  const sing = ({ shake, wide, at }, seed, cents, shift) => {
    const from = at[0][0], n = (at[at.length - 1][0] - from) * SEC * RATE | 0, out = new Float32Array(n), STEP = 44, r = dice(seed * 7919), z = new Float64Array(14), g = new Float64Array(7), w = new Float64Array(7), a = new Float64Array(7);
    const edge = Math.tan(PI * wide[8] / RATE), G1 = edge / (1 + edge); let phase = 0, j0 = 0, j1 = 0, k = 0, carry = 0, s0 = 0, s1 = 0, s2 = 0, odd = 1;
    for (let i = 0; i < n; i += STEP) {
      const b = from + i / RATE / SEC; while (k < at.length - 2 && at[k + 1][0] <= b) k++;
      const p = at[k], q = at[k + 1], u = min(1, (b - p[0]) / (q[0] - p[0])), v = p.map((e, c) => e + (q[c] - e) * u);
      if (i % 220 === 0) { j0 = j1; j1 = shake * (r() + r() + r()); }
      const f0 = hz(v[1] + cents / 100) * (1 + j0 + (j1 - j0) * (i % 220) / 220), voice = dB(v[13]) * RATE / 2 / f0, breath = dB(v[14]), base = dB(v[12]), cut = Math.tan(PI * v[18] / RATE), G2 = cut / (1 + cut);
      for (let c = 0; c < 7; c++) { const f = c < 4 ? v[2 + c] * shift : c < 6 ? wide[c + 2] : v[16]; g[c] = Math.tan(PI * f / RATE); w[c] = c < 6 ? wide[c] / f : .6; a[c] = c < 6 ? dB(v[6 + c]) * (c % 2 ? -1 : 1) : dB(v[15]); }
      for (let m = i, e = min(n, i + STEP); m < e; m++) {
        phase += f0 / RATE; let x = carry; carry = 0; if (phase >= 1) { phase -= 1; odd = -odd; const d = phase * RATE / f0, hit = voice * (1 + odd * v[17] / 100); x += hit * d; carry = hit * (1 - d); }
        const h = r() * 1.732, e0 = (x - s0) * G1, e1 = (h - s1) * G1; x = e0 + s0 + (h - e1 - s1) * breath; s0 += 2 * e0; s1 += 2 * e1; const e2 = (x - s2) * G2; x -= e2 + s2; s2 += 2 * e2; let y = base * cos(2 * PI * phase);
        for (let c = 0; c < 7; c++) { const G = g[c], K = w[c], s = z[2 * c + 1], d = (c < 6 ? x : h) - s, o = (z[2 * c] + G * d) / (1 + G * (G + K)), l = s + G * o; z[2 * c] = 2 * o - z[2 * c]; z[2 * c + 1] = 2 * l - s; y += a[c] * K * o; }
        out[m] = y * min(1, m / 200, (n - m) / 400);
      }
    }
    return out;
  };
  // 歌い手の置き方: [左右, 高さのずれ(100分の1半音), 口の大きさ, 強さ, 遅れ(拍)]
  const CAST = { solo: [[0, 0, 1, 1, 0]], pair: [[-1, -7, .985, 1.4, 0], [1, 8, 1.015, 1.4, .02]], crew: [[0, 0, 1, .92, 0], [-1, -18, .975, .62, .025], [1, 16, 1.025, .62, .04]] };
  const singers = () => {
    const dry = new Float32Array(N);
    Object.values(SONG).forEach((part, i) => CAST[part.cast].forEach(([pan, cents, shift, gain, late], j) => {
      const y = sing(part, i * 5 + j + 1, cents, shift), at = part.at[0][0] + late;
      if (pan) put(y, at, pan < 0 ? gain : 0, pan > 0 ? gain : 0); else for (let m = 0, o = Math.round(at * SEC * RATE); m < y.length && o < N; m++, o++) dry[o] += y[m] * gain;
    }));
    // 部屋の響き: 左右で違うまばらな反射
    [L, R].forEach((side, s) => { const r = dice(s + 71); for (let i = 0; i < N; i++) side[i] += dry[i]; for (let k = 0; k < 56; k++) { const t = .007 + .3 * (k / 56) ** 2 + .004 * r(), g = .19 * (exp(-t / .035) + .13 * exp(-t / .2)) * (r() < 0 ? -1 : 1), d = t * RATE | 0; for (let i = d; i < N; i++) side[i] += dry[i - d] * g; } });
  };
