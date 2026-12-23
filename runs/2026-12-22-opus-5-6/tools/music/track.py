# 歌の高さを読み直す: 倍音の立ち方を点にして、飛びにくい道筋をえらぶ。1オクターブ違いは、間の倍音の有無で決める
import sys, numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d, median_filter
SR, T0, SP, HOP, N = 44100, 4.2031, 60 / 133, 441, 3072; x = wavfile.read('vocals.wav')[1].mean(1).astype(float); R = np.load('f0.npy'); MD = np.arange(45, 82, .1); NF = 1 << 14
a0 = int(T0 * SR); T = int(66.6 * SP * SR / HOP); w = np.hanning(N); f = np.fft.rfftfreq(NF, 1 / SR); S = np.zeros((len(MD), T)); tb = np.arange(T) * HOP / SR / SP; lev = np.zeros(T)
h = np.arange(1, 13); f0 = 440 * 2 ** ((MD - 69) / 12); wh = h ** -.3 / (h ** -.3).sum()
for t in range(T):
    s = x[a0 + t * HOP - N // 2:a0 + t * HOP + N // 2]; P = 20 * np.log10(np.abs(np.fft.rfft(s * w, NF)) / N * 4 + 1e-5); lev[t] = np.sqrt(np.mean(s ** 2)); u = uniform_filter1d(P, 260); V = np.clip(P - u, -12, 12)
    idx = np.round(f0[:, None] * h * NF / SR).astype(int); mid = np.round(f0[:, None] * (h - .5) * NF / SR).astype(int); S[:, t] = (V[idx] * wh).sum(1) - .8 * (V[mid] * wh).sum(1)
S = S / 12; J = np.abs(MD[:, None] - MD[None]); cost = np.minimum(.12 * J, .5 + .03 * J); C = S[:, 0].copy(); back = np.zeros((len(MD), T), int)
for t in range(1, T): q = C[None] - cost; back[:, t] = q.argmax(1); C = q.max(1) + S[:, t]
p = np.zeros(T, int); p[-1] = C.argmax()
for t in range(T - 1, 0, -1): p[t - 1] = back[p[t], t]
new = MD[p]; old = np.interp(tb, R[:, 0], R[:, 1]); np.save('f0b.npy', np.stack([tb, new, S[p, np.arange(T)]], 1)); d = np.abs(new - old) > .8; loud = lev > .012
i = 0
while i < T:   # ずれている所だけを区間にまとめて出す
    if d[i] and loud[i]:
        j = i
        while j + 1 < T and (d[j + 1] or d[min(T - 1, j + 3)]): j += 1
        if j - i >= 5: print('%.2f-%.2f 前 %.1f → 今 %.1f  (点 前%.2f 今%.2f)' % (tb[i], tb[j], np.median(old[i:j + 1]), np.median(new[i:j + 1]), np.mean([np.interp(old[k], MD, S[:, k]) for k in range(i, j + 1)]), S[p[i:j + 1], np.arange(i, j + 1)].mean()))
        i = j + 1
    else: i += 1
