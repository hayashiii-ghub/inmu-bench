# 大勢の歌: 主な高さから何半音ずれた所に、ほかの声の倍音が立っているかを数える。左右と中央の別でも見る
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from scipy.ndimage import uniform_filter1d, median_filter
SR, T0, SP = 44100, 4.2031, 60 / 133; X = wavfile.read('vocals.wav')[1].astype(float); R = np.load('f0.npy'); N = 4096; OFF = np.arange(-14, 14.01, .1)
SEG = dict(p1=(.5, 4), p2=(13, 20.5), p3a=(28.5, 33.5), p4a=(36.75, 42.2), p4b=(42.2, 47.4), p5=(53, 56.4), p6=(56.7, 61), c1=(4.8, 7.1), c2=(8.8, 11.1), c3=(20.8, 23.1), c4=(24.8, 27.2), k1=(61.2, 63.2), k2=(63.3, 65.2))
for n in sys.argv[1:] or SEG:
    s, e = SEG[n]; a, b = int((T0 + s * SP) * SR), int((T0 + e * SP) * SR); line = []
    for nm, x in (('左', X[:, 0]), ('右', X[:, 1]), ('中', X.sum(1) / 2), ('差', (X[:, 0] - X[:, 1]) / 2)):
        f, t, Z = stft(x[a:b], SR, nperseg=N, noverlap=N - 512, nfft=N * 2, padded=False, boundary=None); P = np.log(np.abs(Z) + 1e-6); W = np.clip(P - uniform_filter1d(P, 61, axis=0), -1, 2); tb = s + (t) / SP; pit = median_filter(np.interp(tb, R[:, 0], R[:, 1]), 9); lv = np.abs(Z).sum(0); w = lv > np.percentile(lv, 25); S = []
        for o in OFF:
            f0 = 440 * 2 ** ((pit + o - 69) / 12); v = 0
            for h in range(1, 9): v = v + W[np.clip(np.round(f0 * h * 2 * N / SR).astype(int), 0, len(f) - 1), np.arange(len(t))]
            S.append((v / 8)[w].mean())
        S = np.array(S); pk = [i for i in range(1, len(S) - 1) if S[i] > S[i - 1] and S[i] >= S[i + 1] and S[i] > .12]; pk = sorted(pk, key=lambda i: -S[i])[:6]; line.append(nm + ' ' + ' '.join('%+.1f(%.2f)' % (OFF[i], S[i]) for i in pk))
    print(n, ' | '.join(line))
