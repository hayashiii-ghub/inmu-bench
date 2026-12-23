# ひずんだ音の一打の、山になっている高さを並べる(根音の何倍かも): hpeaks.py 始め拍 終わり拍 根音 ...
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import find_peaks
SR, T0, SP = 44100, 4.189, 60 / 133; D = wavfile.read('other.wav')[1].astype(float); NN = 'C C# D D# E F F# G G# A A# B'.split()
A = list(map(float, sys.argv[1:]))
for s, e, m in zip(A[::3], A[1::3], A[2::3]):
    y = D[int((T0 + s * SP) * SR):int((T0 + e * SP) * SR)]; w = np.hanning(len(y))[:, None]; N = 1 << 17; P = 10 * np.log10((np.abs(np.fft.rfft(y * w, N, axis=0)) ** 2).mean(1) / (w.sum() / 2) ** 2 + 1e-12); f = np.fft.rfftfreq(N, 1 / SR); g = 440 * 2 ** ((m - 69) / 12)
    pk, _ = find_peaks(P, prominence=5, distance=int(12 * N / SR)); pk = [i for i in pk if 60 < f[i] < 2400 and P[i] > P[(f > 60) & (f < 6000)].max() - 32]
    print('%.2f-%.2f 根音%d(%.1fHz): ' % (s, e, m, g) + ' '.join('%.0f(%s%d%+d, %.2f倍):%.0f' % (f[i], NN[int(round(69 + 12 * np.log2(f[i] / 440))) % 12], int(round(69 + 12 * np.log2(f[i] / 440))) // 12 - 1, round(100 * ((69 + 12 * np.log2(f[i] / 440)) - round(69 + 12 * np.log2(f[i] / 440)))), f[i] / g, P[i]) for i in pk))
