# 低い太鼓: 元の一打の平均に、高さの落ち方と大きさの形を波の形のまま合わせる
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
from scipy.optimize import least_squares
SR, SP, T0 = 44100, 60 / 133, 4.189; x = wavfile.read('drums.wav')[1].mean(1).astype(float); PRE, LEN = int(.02 * SR), int(.32 * SR)
H = np.array([x[int(round((T0 + b * SP) * SR)) - PRE:][:LEN] for b in list(range(5, 56)) if b % 2 == 1]); lo = butter(3, 400, 'low', fs=SR, output='sos'); K = np.median(H, 0); KL = sosfiltfilt(lo, K); each = [np.corrcoef(sosfiltfilt(lo, h), KL)[0, 1] for h in H]; print('一打ごとの似かた %.3f〜%.3f' % (min(each), max(each)))
t = (np.arange(LEN) - PRE) / SR; ND = np.array([0, 3, 12, 30, 50, 75, 100, 125, 150, 175, 200, 245, 290.]) / 1000
def model(p):
    t0, f8, a1, k1, a2, k2, a3, k3, ph = p[:9]; u = np.maximum(t - t0, 0); f = lambda a, k: a * k * (1 - np.exp(-u / k)); amp = np.interp(u, ND, np.r_[p[9:9 + len(ND) - 1], 0]) * (t >= t0); return amp * np.sin(2 * np.pi * (f8 * u + f(a1, k1) + f(a2, k2) + f(a3, k3)) + ph)
best = None
for t0 in (-.011, -.008, -.005, -.002):
    for ph in (0, 1.5, -1.5, 3.1):
        p0 = np.r_[t0, 37, 90, .0584, 209, .0142, 656, .0017, ph, .03, .085, .13, .14, .175, .165, .19, .2, .19, .15, .1, .04]; lb = np.r_[-.018, 20, 0, .02, 0, .004, 0, .0005, -7, [0] * 12]; ub = np.r_[.006, 60, 300, .2, 600, .03, 4000, .004, 7, [.6] * 12]
        r = least_squares(lambda p: sosfiltfilt(lo, model(p)) - KL, p0, bounds=(lb, ub), x_scale=np.maximum(np.abs(p0), .01), max_nfev=60)
        if best is None or r.cost < best.cost: best = r; print('%.4f %.1f → 似かた %.4f' % (t0, ph, np.corrcoef(sosfiltfilt(lo, model(r.x)), KL)[0, 1]))
p = best.x; print('始まり %.2fms f8 %.1f a1 %.1f k1 %.1f a2 %.1f k2 %.2f a3 %.1f k3 %.2f 位相 %.3f' % (p[0] * 1000, p[1], p[2], p[3] * 1000, p[4], p[5] * 1000, p[6], p[7] * 1000, p[8])); print('大きさ', [[round(a * 1000), round(float(v), 3)] for a, v in zip(ND, np.r_[p[9:], 0])]); np.save('kick_p.npy', p)
