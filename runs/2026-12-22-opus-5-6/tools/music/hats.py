# 金物: 1小節を16に分けた位置ごとに、帯ごとの強さと減り方の中央値を出す。拍0は 4.189秒
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
from scipy.optimize import least_squares
SR, T0, SP = 44100, 4.189, 60 / 133; _, D = wavfile.read('drums.wav'); d = D.mean(1).astype(float); BD = [(300, 700), (700, 1500), (1500, 3000), (3000, 6000), (6000, 11000), (11000, 18000)]
F = [sosfiltfilt(butter(3, [lo, hi], 'band', fs=SR, output='sos'), d) for lo, hi in BD]; r = lambda x, b, t0, t1: 10 * np.log10(np.mean(x[int((T0 + b * SP + t0) * SR):int((T0 + b * SP + t1) * SR)] ** 2) + 1e-9)
print('位置ごとの中央値 dB: 帯 0.3-0.7k 0.7-1.5k 1.5-3k 3-6k 6-11k 11-18k (最初の35ms)')
for nm, bars in (('4〜36拍', range(4, 36, 4)), ('36〜56拍', range(36, 56, 4)), ('60拍〜', (60, 64))):
    print(nm); 
    for q in range(16): print('  %5.2f ' % (q / 4) + ' '.join('%4.0f' % np.median([r(x, b + q / 4, 0, .035) for b in bars]) for x in F), ' 3-11k: ' + ' '.join('%.0f' % r(F[3] + F[4], b + q / 4, 0, .035) for b in bars))
print('減り方(10msごと) 裏拍 x.5'); P = [b + .5 for b in range(5, 36) if b % 4 != 0]
for x, bd in zip(F, BD): print('%6d ' % bd[0] + ' '.join('%4.0f' % np.median([r(x, b, k * .01 - .01, k * .01) for b in P]) for k in range(0, 23)))
print('2・4拍目'); P = [b for b in range(5, 36, 2)]
for x, bd in zip(F, BD): print('%6d ' % bd[0] + ' '.join('%4.0f' % np.median([r(x, b, k * .01 - .01, k * .01) for b in P]) for k in range(0, 23)))
print('1・3拍目'); P = [b for b in range(4, 36, 2)]
for x, bd in zip(F, BD): print('%6d ' % bd[0] + ' '.join('%4.0f' % np.median([r(x, b, k * .01 - .01, k * .01) for b in P]) for k in range(0, 23)))
# 低い太鼓の高さを、少ない数の式に
t = np.array([1.5, 3.1, 4.5, 6.1, 8, 10.2, 12.7, 15.5, 18.5, 21.7, 25.3, 29.3, 33.8, 38.6, 44, 50, 56, 62.7, 70, 78, 86.6, 95, 105, 114, 125, 135, 146, 157, 169, 181, 193, 205, 218, 243]); v = np.array([600, 377, 323, 295, 243, 215, 186, 176, 159, 147, 132, 118, 108, 100, 89, 83, 78, 70, 64, 61, 58, 56, 53, 50, 48, 46, 45, 44, 42, 42, 41, 41, 39, 38.])
g = lambda p, t: p[0] + p[1] * np.exp(-t / p[2]) + p[3] * np.exp(-t / p[4]) + p[5] * np.exp(-t / p[6]); s = least_squares(lambda p: np.log(g(p, t) / v), [38, 100, 40, 200, 8, 600, 1.5], bounds=(0, np.inf)); print('低い太鼓の高さ Hz = %.0f + %.0f e^(-t/%.1fms) + %.0f e^(-t/%.1f) + %.0f e^(-t/%.1f)  ずれ最大 %.1f%%' % (*s.x, 100 * np.abs(np.exp(s.fun) - 1).max()))
x = d; print('1拍目の後の小さな太鼓(5.5拍など) 150-260Hz'); q = sosfiltfilt(butter(3, [150, 260], 'band', fs=SR, output='sos'), d)
for b in (5.5, 9.5, 13.5, 21.5, 25.5, 29.5, 33.5, 49.5, 53.5, 55.5): 
    y = q[int((T0 + (b - .1) * SP) * SR):int((T0 + (b + .4) * SP) * SR)]; z = np.where((y[:-1] < 0) & (y[1:] >= 0))[0]; k = int(np.abs(y).argmax()); print('%.1f 山 %.3f @%+.0fms %.0fHz' % (b, np.abs(y).max(), k / SR * 1000 - .1 * SP * 1000, SR / np.median(np.diff(z[(z > k - 1200) & (z < k + 1200)]))), end=' / ')
print()
