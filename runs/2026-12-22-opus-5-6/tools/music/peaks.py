# 指定した拍の近くの、強い高さを並べる: peaks.py 入力.wav 窓(秒) 拍...
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import find_peaks
NN = 'C C# D D# E F F# G G# A A# B'.split(); T0, SP = 4.2031, 60 / 133
sr, x = wavfile.read(sys.argv[1]); x = x.mean(1) if x.ndim > 1 else x; w = int(float(sys.argv[2]) * sr); N = 1 << 17; f = np.fft.rfftfreq(N, 1 / sr)
for b in map(float, sys.argv[3:]):
    c = int((T0 + b * SP) * sr); s = x[c - w // 2:c + w // 2]; P = 20 * np.log10(np.abs(np.fft.rfft(s * np.hanning(len(s)), N)) / len(s) * 4 + 1e-9)
    k = (f > 110) & (f < 2600); q, F = P[k], f[k]; p, _ = find_peaks(q, height=q.max() - 26, distance=int(14 / (sr / N)), prominence=5); p = p[np.argsort(-q[p])][:14]; p = np.sort(p)
    print('%6.2f ' % b + ' '.join('%s%d%+d:%d' % (NN[int(round(m)) % 12], int(round(m)) // 12 - 1, round((m - round(m)) * 100), q[i]) for i in p for m in [69 + 12 * np.log2(F[i] / 440)]))
