# 楽器ごとに、区間と帯の強さの差(再現 − 元, dB)を出す: cmp.py drums bass stabs singers all
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
SR, T0, SP = 44100, 4.189, 60 / 133; NAME = dict(drums='drums', bass='bass', stabs='other', singers='vocals', all='mix'); BD = [(30, 65), (65, 130), (130, 260), (260, 520), (520, 1040), (1040, 2100), (2100, 4200), (4200, 8400), (8400, 16000)]
SEG = [(0, 4), (4, 12), (12, 20), (20, 28), (28, 36), (36, 44), (44, 52), (52, 56.6), (56.6, 60), (60, 66.4)]
for w in sys.argv[1:]:
    y = np.fromfile('out_%s.f32' % w, np.float32).reshape(-1, 2).astype(float); x = wavfile.read(NAME[w] + '.wav')[1].astype(float); a = int(T0 * SR); x = x[a:a + len(y)]
    if w == 'all': y = y * np.sqrt((x ** 2).mean() / (y ** 2).mean())
    lv = lambda z: 10 * np.log10(np.mean(z ** 2) + 1e-10)
    print('== %s 全体 %+.1f  差成分 元%.0f 再現%.0f dB   帯→ %s' % (w, lv(y) - lv(x), lv(x[:, 0] - x[:, 1]) - lv(x.sum(1)), lv(y[:, 0] - y[:, 1]) - lv(y.sum(1)), ' '.join('%5d' % b[0] for b in BD)))
    fx, fy = ([sosfiltfilt(butter(3, b, 'band', fs=SR, output='sos'), z, axis=0) for b in BD] for z in (x, y))
    for s, e in SEG:
        i, j = int(s * SP * SR), int(e * SP * SR); tot = lv(x[i:j])
        print('  %4.0f-%4.1f 元%4.0f 差%+5.1f | ' % (s, e, tot, lv(y[i:j]) - tot) + ' '.join('%+5.1f' % (lv(q[i:j]) - lv(p[i:j])) if lv(p[i:j]) > tot - 45 else '    .' for p, q in zip(fx, fy)))
