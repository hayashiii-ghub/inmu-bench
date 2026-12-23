# 低い太鼓と低音の波の形が、元とどれだけ重なるか(1 なら同じ)と、ずれた時間
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, correlate
SR, SP = 44100, 60 / 133; a = int(4.189 * SR)
for w, n, lo, hi in (('drums', 'drums', 25, 200), ('drums', 'drums', 2000, 9000), ('bass', 'bass', 30, 160)):
    y = np.fromfile('out_%s.f32' % w, np.float32).reshape(-1, 2).mean(1).astype(float); x = wavfile.read(n + '.wav')[1].mean(1).astype(float)[a:a + len(y)]; f = butter(3, [lo, hi], 'band', fs=SR, output='sos'); x, y = sosfiltfilt(f, x), sosfiltfilt(f, y)
    if lo > 1000: x, y = (np.convolve(np.abs(v), np.ones(220) / 220, 'same') for v in (x, y)); x -= x.mean(); y -= y.mean()
    r = []
    for b in np.arange(4, 56, 4):
        i, j = int(b * SP * SR), int((b + 4) * SP * SR); c = correlate(x[i:j], y[i:j], 'full', 'fft') / np.sqrt((x[i:j] ** 2).sum() * (y[i:j] ** 2).sum()); m = j - i - 1; k = m - 400 + c[m - 400:m + 401].argmax(); r.append((c[k], (k - m) / SR * 1000))
    print(w, '%d-%dHz' % (lo, hi), ' '.join('%.2f(%+.1fms)' % v for v in r))
