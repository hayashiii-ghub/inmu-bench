# 分けた音を拍ごとの表にする: ana.py drums|bass|other|vocals
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, stft
D, T0, SP = 'stems/htdemucs_ft/src/', 4.189, 60 / 133; NN = 'C C# D D# E F F# G G# A A# B'.split(); nm = lambda m: NN[int(round(m)) % 12] + str(int(round(m)) // 12 - 1)
what = sys.argv[1]; sr, x = wavfile.read(D + what + '.wav'); m = x.mean(1).astype(np.float64)
def env(lo, hi, win):
    y = np.abs(sosfiltfilt(butter(4, [lo, hi], 'band', fs=sr, output='sos'), m)); n = max(1, int(win * sr)); return np.convolve(y, np.ones(n) / n, 'same')
at = lambda e, b, w: e[max(0, int((T0 + b * SP) * sr)):int((T0 + (b + w) * SP) * sr)]
if what == 'drums':
    low = env(35, 110, .006); hop = 64; l = np.log(low[::hop] + 1e-3); fl = np.maximum(0, l[4:] - l[:-4]); ts, ks = [], []
    for k in range(4, 67):
        a = int((T0 + (k - .2) * SP) * sr / hop); seg = fl[a:a + int(.4 * SP * sr / hop)]
        if len(seg) and seg.max() > .8: ts.append((a + seg.argmax() + 2) * hop / sr); ks.append(k)
    ts, ks = np.array(ts), np.array(ks)
    for _ in range(4):
        c = np.polyfit(ks, ts, 1); r = ts - np.polyval(c, ks); g = np.abs(r) < max(.012, 2 * np.median(np.abs(r))); ts, ks = ts[g], ks[g]
    print('BPM %.3f  拍0の時刻 %.4f  使った打点 %d  ずれ %.1fms' % (60 / c[0], c[1], len(ks), 1000 * np.std(ts - np.polyval(c, ks))))
    B = {'K': env(35, 110, .01), 'T': env(150, 320, .008), 'C': env(1000, 3500, .006), 'H': env(7000, 15000, .005)}; top = {k: np.percentile(v[int(T0 * sr):], 99.6) for k, v in B.items()}
    for bar in range(0, 68, 4):
        print('%2d' % bar, end=' ')
        for k, v in B.items():
            print(k + ':' + ''.join((lambda z: '.' if z < 1 else str(min(9, z)))(int(round(9 * (at(v, bar + q / 4, .16).max(initial=0) - .55 * at(v, bar + q / 4 - .12, .08).mean()) / top[k]))) + (' ' if q % 4 == 3 else '') for q in range(16)), end=' ')
        print()
if what == 'bass':
    N = 1 << 16; f = np.fft.rfftfreq(N, 1 / sr); cand = np.arange(24, 62, .1); rms = np.sqrt(np.mean(m ** 2))
    for bar in range(0, 68, 4):
        row = []
        for q in range(16):
            s = at(m, bar + q / 4 + .03, .22)
            if len(s) < 500 or np.sqrt(np.mean(s ** 2)) < .12 * rms: row.append('--'); continue
            P = np.abs(np.fft.rfft(s * np.hanning(len(s)), N)); sal = [sum(P[int(round(440 * 2 ** ((c - 69) / 12) * h * N / sr))] * .8 ** h for h in range(1, 7)) for c in cand]; c = cand[int(np.argmax(sal))]; row.append(nm(c) + ("'" if abs(c - round(c)) > .3 else ''))
        print('%2d' % bar, ' | '.join(' '.join('%-4s' % v for v in row[i:i + 4]) for i in range(0, 16, 4)))
if what == 'other':
    f, t, Z = stft(m, sr, nperseg=8192, noverlap=8192 - 512); P = np.abs(Z); t = (t - T0) / SP
    for bar in range(0, 68, 4):
        row = []
        for q in range(8):
            k = (t >= bar + q / 2 + .05) & (t < bar + q / 2 + .45); s = P[:, k].mean(1) if k.any() else P[:, 0] * 0; v = np.array([s[(f > 440 * 2 ** ((n - .4 - 69) / 12)) & (f < 440 * 2 ** ((n + .4 - 69) / 12))].max(initial=0) for n in range(48, 97)])
            ch = np.array([np.sqrt((v[[i for i in range(49) if (48 + i) % 12 == c]] ** 2).sum()) for c in range(12)]); o = np.argsort(-ch)[:4]; row.append(','.join(NN[c] for c in o if ch[c] > .3 * ch.max()) if ch.max() > 1e-4 else '--')
        print('%2d' % bar, ' | '.join('%-12s' % r for r in row))
if what == 'vocals':
    W, hop = int(.046 * sr), int(.01 * sr); rows = []
    for i in range(int((T0 - .1) * sr), min(len(m) - 2 * W, int((T0 + 67 * SP) * sr)), hop):
        s = m[i - W // 2:i + W + W // 2]; e = np.sqrt(np.mean(s ** 2)); L = int(sr / 65); a = s[:W]
        d = np.array([np.sum((a - s[k:k + W]) ** 2) for k in range(1, min(L, len(s) - W))]); cm = d * np.arange(1, len(d) + 1) / np.maximum(np.cumsum(d), 1e-9); lo = int(sr / 900); c = np.where(cm[lo:] < .18)[0]
        if len(c): k = c[0] + lo; k = k + int(np.argmin(cm[k:k + 60])); f0, v = sr / (k + 1), cm[k]
        else: k = lo + int(np.argmin(cm[lo:])); f0, v = sr / (k + 1), cm[k]
        rows.append((((i + W // 2) / sr - T0) / SP, 69 + 12 * np.log2(f0 / 440), v, e))
    R = np.array(rows); np.save('vocal_f0.npy', R); top = np.percentile(R[:, 3], 98)
    for bar in range(0, 68, 4):
        row = []
        for q in range(32):
            k = (R[:, 0] >= bar + q / 8) & (R[:, 0] < bar + (q + 1) / 8); r = R[k]
            if not len(r) or r[:, 3].mean() < .06 * top: row.append(' . '); continue
            g = r[r[:, 2] < .3]; row.append(' x ' if len(g) < max(1, len(r) / 3) else '%-3s' % nm(np.median(g[:, 1])))
        print('%2d' % bar, ' | '.join(' '.join(row[i:i + 8]) for i in range(0, 32, 8)))
