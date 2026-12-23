# 和音を「1つの低い根音の倍音がずらっと並んだ、ひずんだ音」とみて、根音と倍音の強さの形を読む
import re, ast, numpy as np
from scipy.io import wavfile
SR, T0, SP = 44100, 4.189, 60 / 133; D = wavfile.read('other.wav')[1].astype(float); N = 1 << 16; f = np.fft.rfftfreq(N, 1 / SR); NN = 'C C# D D# E F F# G G# A A# B'.split()
ev = ast.literal_eval(re.search(r'STABS = (\[\[.*\]\]);', open('data.js').read()).group(1)); ED = [110, 220, 330, 500, 750, 1100, 1700, 2600, 4000, 6000, 9000, 14000]
for e in ev:
    a, b = int((T0 + (e[0] + .02) * SP) * SR), int((T0 + (e[0] + e[1] - .03) * SP) * SR); y = D[a:b]; w = np.hanning(len(y)); P = np.mean([np.abs(np.fft.rfft(y[:, c] * w, N)) ** 2 for c in (0, 1)], 0) / (w.sum() / 2) ** 2; k = (f > 130) & (f < 5000); L = np.log(P + 1e-9); sm = np.convolve(L, np.ones(301) / 301, 'same'); W = np.clip(L - sm, -1.5, 3)
    res = []
    for m in np.arange(36, 48, .1):
        g = 440 * 2 ** ((m - 69) / 12); h = np.arange(2, int(3500 / g)); q = np.round(g * h * N / SR).astype(int); off = np.round(g * (h + .5) * N / SR).astype(int); res.append((W[q] * h ** -.4).sum() / (h ** -.4).sum() - (W[off] * h ** -.4).sum() / (h ** -.4).sum())
    o = np.argsort(res)[::-1]; m1 = 36 + .1 * o[0]; r = [i for i in o if abs(i - o[0]) > 7][0]; lv = 10 * np.log10(np.mean(y ** 2)); Q = np.mean([np.abs(np.fft.rfft(y[:, c])) ** 2 for c in (0, 1)], 0) * 2 / len(y) ** 2; F = np.fft.rfftfreq(len(y), 1 / SR)
    print('%5.2f 強さ%4.0f 根音 %s%d%+d(%.1f) 次 %s(%.1f) | 帯の強さ ' % (e[0], lv, NN[int(round(m1)) % 12], int(round(m1)) // 12 - 1, round(100 * (m1 - round(m1))), res[o[0]], NN[int(round(36 + .1 * r)) % 12], res[r]) + ' '.join('%3.0f' % (10 * np.log10(Q[(F >= l) & (F < u)].sum() + 1e-9) - lv) for l, u in zip(ED, ED[1:])))
