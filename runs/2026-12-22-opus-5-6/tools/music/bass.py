# 低音: 半拍ごとに、高さ(倍音から)・倍音の強さ・強さの変化を測る。拍0は 4.189秒
import numpy as np
from scipy.io import wavfile
from scipy.signal import stft, butter, sosfiltfilt
SR, T0, SP = 44100, 4.189, 60 / 133; NN = 'C C# D D# E F F# G G# A A# B'.split(); _, D = wavfile.read('bass.wav'); d = D.mean(1).astype(float); N = 1 << 17; f = np.fft.rfftfreq(N, 1 / SR)
acc = {}
for bar in range(4, 67, 4):
    row = []
    for q in range(8):
        b = bar + q / 2; a = int((T0 + (b + .06) * SP) * SR); y = d[a:a + int(.42 * SP * SR)]
        if np.sqrt(np.mean(y[-3000:] ** 2)) < .004: row.append('--'); continue
        if np.sqrt(np.mean(y[:3000] ** 2)) < .01: y = y[int(.14 * SR * .9):]
        P = np.abs(np.fft.rfft(y * np.hanning(len(y)), N)) / len(y) * 4; c = np.arange(28, 40.01, .05); hz = 440 * 2 ** ((c - 69) / 12); L = np.log(P + 1e-5); s = sum(L[np.round(hz * h * N / SR).astype(int)] - .5 * L[np.round(hz * (h - .5) * N / SR).astype(int)] - .5 * L[np.round(hz * (h + .5) * N / SR).astype(int)] for h in range(1, 13)); m = c[int(s.argmax())]; g = 440 * 2 ** ((m - 69) / 12)
        H = [20 * np.log10(P[(f > g * (h - .25)) & (f < g * (h + .25))].max() + 1e-6) for h in range(1, 25)]; r = int(round(m)); row.append('%s%d%+03d' % (NN[r % 12], r // 12 - 1, round(100 * (m - r)))); acc.setdefault(r, []).append(H)
    print('%2d ' % bar + ' '.join('%-7s' % v for v in row))
print('音ごとの倍音 Hz:dB (中央値)')
for r in sorted(acc):
    H = np.median(acc[r], 0); g = 440 * 2 ** ((r - 69) / 12); print('%s%d ×%d ' % (NN[r % 12], r // 12 - 1, len(acc[r])) + ' '.join('%d:%.0f' % (g * (i + 1), v) for i, v in enumerate(H) if v > -75))
e = np.sqrt(np.convolve(d ** 2, np.ones(441) / 441, 'same'))
print('強さの変化(1/16拍毎 dB) 小節の平均: 4,8,12,20,24,28 拍始まり'); A = np.array([[20 * np.log10(e[int((T0 + (b + i / 16) * SP) * SR)] + 1e-5) for i in range(64)] for b in (4, 8, 12, 20, 24)]); print(' | '.join(' '.join('%.0f' % v for v in np.median(A, 0)[i:i + 16]) for i in range(0, 64, 16)))
A = np.array([[20 * np.log10(e[int((T0 + (b + i / 16) * SP) * SR)] + 1e-5) for i in range(16)] for b in (37, 38, 39, 41, 42, 43, 61, 62, 63)]); print('36拍以降の1拍: ' + ' '.join('%.0f' % v for v in np.median(A, 0)))
