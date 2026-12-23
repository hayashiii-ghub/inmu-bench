# そのほかの音: 半拍ごとに、のこぎり波の重なりとして音の高さを読む。拍0は 4.189秒
import numpy as np
from scipy.io import wavfile
from scipy.optimize import nnls
SR, T0, SP = 44100, 4.189, 60 / 133; NN = 'C C# D D# E F F# G G# A A# B'.split(); _, D = wavfile.read('other.wav'); d = D.mean(1).astype(float); sd = (D[:, 0] - D[:, 1]) / 2; N = 1 << 15; f = np.fft.rfftfreq(N, 1 / SR); use = (f > 120) & (f < 2600); mids = list(range(48, 82))
def tpl(m, w):
    g = 440 * 2 ** ((m - 69) / 12); t = np.zeros(len(f)); 
    for h in range(1, 20):
        if g * h < 3000: t += np.exp(-.5 * ((f - g * h) / w) ** 2) / h ** .8
    return t[use]
for bar in range(4, 67, 4):
    row = []
    for q in range(8):
        b0, b1 = bar + q / 2 + .03, bar + q / 2 + .47; a, e = int((T0 + b0 * SP) * SR), int((T0 + b1 * SP) * SR); y = d[a:e]; lv = 20 * np.log10(np.sqrt(np.mean(D[a:e] ** 2)) + 1e-6)
        if lv < -45: row.append('%d --' % lv); continue
        P = np.abs(np.fft.rfft(y * np.hanning(len(y)), N))[use]; w = 1.6 * SR / len(y); T = np.stack([tpl(m, w) for m in mids], 1); c, _ = nnls(T, P); o = [i for i in np.argsort(-c) if c[i] > .22 * c.max()][:6]
        hi = 20 * np.log10(np.sqrt(np.mean(np.abs(np.fft.rfft(y))[int(4000 * len(y) / SR):] ** 2)) / np.sqrt(np.mean(np.abs(np.fft.rfft(y))[int(120 * len(y) / SR):int(2000 * len(y) / SR)] ** 2)) + 1e-6)
        row.append('%d %s 高%d' % (lv, '.'.join(NN[mids[i] % 12] + str(mids[i] // 12 - 1) for i in sorted(o)), hi))
    print('%2d ' % bar + ' | '.join(row))
