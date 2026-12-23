# ひずんだ音の一打ごとに [拍, 長さ, 根音, 強さdB, 時間の形(4点), 帯の形(11帯)] を作る。形は1文字が3dB刻み(0=0dB)
import re, ast, numpy as np
from scipy.io import wavfile
SR, T0, SP = 44100, 4.189, 60 / 133; D = wavfile.read('other.wav')[1].astype(float); ED = [110, 220, 330, 500, 750, 1100, 1700, 2600, 4000, 6000, 9000, 14000]
ev = ast.literal_eval(re.search(r'STABS = (\[\[.*\]\]);', open('data.js').read()).group(1)); ROOT = {'F': 41, 'A#': 46, 'G#': 44, 'C#': 37, 'C': 48, 'G': 43, 'D#': 39}
# 根音: 測った結果に、低音の旋律を合わせて決めたもの
rt = 'F A# G# F F F C# C C F F F A# G# C# C# C# C C C G F F A# F F C# C C F A# G# C# C# C# C# C C C C F F F A# G# F F D# F D# F F F D# F D# F F F D# F F D# D# C# C# C# C# C# D# F F F F D# F F'.split()
c = lambda v: '0123456789abcdef'[int(np.clip(round(-v / 3), 0, 15))]; out = []
for (at, ln, *_), r in zip(ev, rt):
    a, b = int((T0 + at * SP) * SR), int((T0 + (at + ln) * SP) * SR); y = D[a:b]; q = [10 * np.log10(np.mean(z ** 2) + 1e-9) for z in np.array_split(y, 4)]; top = max(q); Q = np.mean([np.abs(np.fft.rfft(y[:, k])) ** 2 for k in (0, 1)], 0) * 2 / len(y) ** 2; F = np.fft.rfftfreq(len(y), 1 / SR); lv = 10 * np.log10(np.mean(y ** 2))
    out.append("[%g, %g, %d, %d, '%s', '%s']" % (at, ln, ROOT[r], round(top), ''.join(c(v - top) for v in q), ''.join(c(10 * np.log10(Q[(F >= l) & (F < u)].sum() + 1e-9) - lv) for l, u in zip(ED, ED[1:]))))
d = open('data.js').read(); d = d[:d.index('  const STABS')] + '  const STABS = [' + ', '.join(out) + '];\n'; open('data2.js', 'w').write(d); print(len(d))
