# 声の高さを、区間ごとの範囲の中で追う。倍音の並びへの合い具合の合計を最大にする道を選ぶ
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
T0, SP = 4.2031, 60 / 133; sr, x = wavfile.read('stems/htdemucs_ft/src/vocals.wav'); x = x.mean(1)
SEG = [(.3, 4.85, 95, 245), (4.85, 7.1, 300, 460), (7.3, 8.85, 300, 460), (8.85, 11.1, 300, 460), (11.3, 12.36, 400, 760), (12.37, 20.8, 105, 300), (20.85, 27.1, 300, 460), (27.35, 28.36, 450, 860), (28.36, 36.7, 300, 540), (36.8, 47.6, 150, 300), (51.8, 60.95, 150, 300), (61.2, 66.5, 150, 460)]
H = 240; out = []
for b0, b1, lo, hi in SEG:
    N = 4096 if lo < 200 else 3072; a = int((T0 + b0 * SP) * sr); e = int((T0 + b1 * SP) * sr); s = x[a - N // 2:e + N // 2]
    f, t, Z = stft(s, sr, 'hann', N, N - H, nfft=16384, boundary=None, padded=False); L = np.log(np.abs(Z) + 1e-6); k = np.ones(161) / 161; base = np.apply_along_axis(lambda c: np.convolve(np.pad(c, 80, 'edge'), k, 'valid'), 0, L); W = np.clip(L - base, -1, 3)
    c = np.arange(12 * np.log2(lo / 440) + 69, 12 * np.log2(hi / 440) + 69, .1); hz = 440 * 2 ** ((c - 69) / 12); S = np.zeros((len(c), W.shape[1])); df = f[1]
    pick = lambda q: W[np.clip(np.round(q / df).astype(int), 0, len(f) - 1)]
    for h in range(1, 13): S += .88 ** h * (pick(hz * h) - .5 * pick(hz * (h - .5)))
    v = S.max(0); D = S.copy(); B = np.zeros(S.shape, int); r = 12
    for i in range(1, S.shape[1]):
        M = np.stack([np.concatenate([np.full(max(0, d), -1e9), D[max(0, -d):len(c) - max(0, d), i - 1], np.full(max(0, -d), -1e9)]) - .06 * abs(d) for d in range(-r, r + 1)]); j = M.argmax(0); D[:, i] = S[:, i] + M.max(0); B[:, i] = np.arange(len(c)) - (j - r)
    p = [int(D[:, -1].argmax())]
    for i in range(S.shape[1] - 1, 0, -1): p.append(int(np.clip(B[p[-1], i], 0, len(c) - 1)))
    p = p[::-1]; out += [(b0 + i * H / sr / SP, c[q], S[q, i]) for i, q in enumerate(p)]
R = np.array(out); np.save('f0.npy', R); NN = 'C C# D D# E F F# G G# A A# B'.split()
for bar in range(0, 68, 4):
    row = []
    for q in range(32):
        r = R[(R[:, 0] >= bar + q / 8) & (R[:, 0] < bar + (q + 1) / 8)]
        if len(r) and np.median(r[:, 2]) > 2.2: m = np.median(r[:, 1]); row.append('%s%d%+03d' % (NN[int(round(m)) % 12], int(round(m)) // 12 - 1, round(100 * (m - round(m)))))
        else: row.append('  .  ')
    print('%2d' % bar, ' | '.join(' '.join('%-6s' % v for v in row[i:i + 8]) for i in range(0, 32, 8)))
