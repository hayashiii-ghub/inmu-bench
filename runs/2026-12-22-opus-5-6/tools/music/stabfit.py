# 和音の一打ごとに、音の高さ・強さ・明るさ(倍音の減り方)・雑音の強さを読む
import re, ast, json, numpy as np
from scipy.io import wavfile
from scipy.optimize import nnls
SR, T0, SP = 44100, 4.189, 60 / 133; D = wavfile.read('other.wav')[1].astype(float); N = 1 << 15; f = np.fft.rfftfreq(N, 1 / SR); use = (f > 140) & (f < 7000); fu = f[use]; wt = (fu / 500) ** .35; mids = [m for m in range(48, 83)]
ev = ast.literal_eval(re.search(r'STABS = (\[\[.*\]\]);', open('data.js').read()).group(1)); out = []
for e in ev:
    at, ln = e[0], e[1]; a, b = int((T0 + (at + .02) * SP) * SR), int((T0 + (at + ln - .03) * SP) * SR); y = D[a:b]; w = np.hanning(len(y)); cg = w.sum() / 2; P = np.sqrt(np.mean([np.abs(np.fft.rfft(y[:, c] * w, N)) ** 2 for c in (0, 1)], 0)) / cg; Pu = P[use]; bw = 1.5 * SR / len(y); best = None
    for s in (.4, .7, 1., 1.3, 1.6, 2., 2.4):
        T = []
        for m in mids:
            g = 440 * 2 ** ((m - 69) / 12); t = np.zeros(len(fu)); h = 1
            while g * h < 7000: t += h ** -s * np.exp(-.5 * ((fu - g * h) / (bw * .75)) ** 2); h += 1
            T.append(t)
        T = np.array(T).T; c, r = nnls(T * wt[:, None], Pu * wt)
        # 強い音だけ残して解き直す
        k = np.argsort(-c)[:5]; k = np.sort(k[c[k] > .12 * c.max()]); c2, r2 = nnls(T[:, k] * wt[:, None], Pu * wt)
        if best is None or r2 < best[0]: best = (r2, s, [(mids[i], c2[j]) for j, i in enumerate(k) if c2[j] > 0], T[:, k] @ c2)
    r, s, notes, fit = best; F = np.fft.rfftfreq(len(y), 1 / SR); hp = np.mean([np.mean(np.abs(np.fft.rfft(y[:, c]))[(F > 3000) & (F < 12000)] ** 2) for c in (0, 1)]) * 2 * ((F > 3000) & (F < 12000)).sum() / len(y) ** 2
    ton = sum((c * h ** -s) ** 2 / 2 for m, c in notes for h in range(1, 60) if 3000 < 440 * 2 ** ((m - 69) / 12) * h < 12000); nz = 10 * np.log10(max(hp - ton, 1e-9)); lv = 10 * np.log10(np.mean(y ** 2))
    out.append([round(at, 2), round(ln, 2), s, round(nz)] + [v for m, c in notes for v in (m, round(20 * np.log10(c)))]); print('%5.2f 強さ%4.0f 残り%.0f%% 傾き%.1f 雑音%.0f ' % (at, lv, 100 * r / np.linalg.norm(Pu * wt), s, nz) + ' '.join('%s%d:%d' % ('C C# D D# E F F# G G# A A# B'.split()[m % 12], m // 12 - 1, 20 * np.log10(c)) for m, c in notes))
json.dump(out, open('stabs.json', 'w'), separators=(',', ':'))
