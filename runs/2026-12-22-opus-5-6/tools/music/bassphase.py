# 低音: 一音ごとに、実際の高さ・始まりの位相・倍音の強さを読む
import re, ast, numpy as np
from scipy.io import wavfile
SR, SP, T0 = 44100, 60 / 133, 4.189; x = wavfile.read('bass.wav')[1].mean(1).astype(float); B = ast.literal_eval(re.search(r'const BASS = (\[.*?\]);', open('data2.js').read(), re.S).group(1)); rows = {}
for i, bar in enumerate(B):
    a = bar.split()
    for q, m in enumerate(a):
        if m == '.': continue
        m = int(m); at = 4 + i * 4 + q / 2; ln = .74 if q == 0 and a[1] != '.' else .27 if q == 1 else .5; st = at + .25 if q == 1 else at; s, e = int((T0 + (st + .08) * SP) * SR), int((T0 + (st + ln - .04) * SP) * SR); y = x[s:e]; n = np.arange(s, e) / SR - (T0 + st * SP); f0 = 440 * 2 ** ((m - 69) / 12); w = np.hanning(len(y)); best = max(((abs((y * w * np.exp(-2j * np.pi * f0 * 2 ** (c / 1200) * k * n)).sum()), c, k) for c in range(-60, 61, 4) for k in (1, 2)), key=lambda v: v[0]); f = f0 * 2 ** (best[1] / 1200)
        H = [(y * w * np.exp(-2j * np.pi * f * k * n)).sum() * 2 / w.sum() for k in (.5, 1, 1.5, 2, 3, 4)]; rows.setdefault(m, []).append((st, best[1], [round(20 * np.log10(abs(h) + 1e-6)) for h in H], [round(float(np.angle(h)), 1) for h in H]))
for m in sorted(rows):
    print('音%d (%.1fHz) %d個' % (m, 440 * 2 ** ((m - 69) / 12), len(rows[m])))
    for st, c, a, p in rows[m][:9]: print('   拍%5.2f ずれ%+3d 強さ(.5,1,1.5,2,3,4倍) %s 位相 %s' % (st, c, a, p))
