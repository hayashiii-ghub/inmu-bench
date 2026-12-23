# 歌の区切りごとに、全体と高い帯の強さを元にそろえる補正を足しこむ(hfix.json: [高い帯1, 高い帯2, 全体])
import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
SR, SP = 44100, 60 / 133; a = int(4.189 * SR); y = np.fromfile('out_singers.f32', np.float32).reshape(-1, 2).astype(float); x = wavfile.read('vocals.wav')[1].astype(float)[a:a + len(y)]; h = json.load(open('hfix.json')); song = json.load(open('segments.json'))
B = [butter(3, b, 'band', fs=SR, output='sos') for b in ([200, 3800], [3800, 7000], [7000, 16000])]; X, Y = ([sosfiltfilt(s, z, axis=0) for s in B] for z in (x, y)); lv = lambda z: 10 * np.log10(np.mean(z ** 2) + 1e-10); big = []
for n, (s, e) in song.items():
    i, j = int((s + .05) * SP * SR), int((e - .05) * SP * SR); d = [lv(p[i:j]) - lv(q[i:j]) for p, q in zip(X, Y)]; v = (h[n] + [0])[:3]; cap = lambda q: round(float(np.clip(q, -15, 6)), 1); h[n] = [cap(v[0] + .8 * (d[1] - d[0])), cap(v[1] + .8 * (d[2] - d[0])), round(float(v[2] + d[0]), 1)]; big.append('%s %+.1f %+.1f %+.1f' % (n, *d))
print('ずれ(声の帯 高1 高2):', ' | '.join(big)); json.dump(h, open('hfix.json', 'w'))
