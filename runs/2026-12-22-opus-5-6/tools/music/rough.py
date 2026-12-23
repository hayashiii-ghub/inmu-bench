# 元の歌と同じざらつき(倍音の山と谷の差)になる、息の境目とゆらぎを区切りごとに選ぶ
import glob, json, numpy as np
from scipy.io import wavfile
SR, SP, N = 44100, 60 / 133, 2048; R = np.load('f0c.npy'); BD = [(500, 1000), (1000, 1700), (1700, 2600), (2600, 3800), (3800, 6000), (6000, 9000)]; best = {}
def con(x, t0, voiced=None):
    T = (len(x) - N) // 441; X = np.lib.stride_tricks.sliding_window_view(x, N)[::441][:T] * np.hanning(N); P = np.abs(np.fft.rfft(X, 2 * N)) ** 2; tb = t0 + (np.arange(T) * 441 + N / 2) / SR / SP; f0 = 440 * 2 ** ((np.interp(tb, R[:, 0], R[:, 1]) - 69) / 12) * 2 * N / SR; lv = P[:, :400].sum(1); o = np.full((T, 6), np.nan)
    for t in range(T):
        k = np.arange(1, int(9000 * 2 * N / SR / f0[t])); pos = k * f0[t]; w = max(1, int(.12 * f0[t])); C = np.cumsum(np.r_[0, P[t]]); pk = np.array([P[t, int(q) - w:int(q) + w + 1].max() for q in pos]); a, b = (pos + .32 * f0[t]).astype(int), (pos + .68 * f0[t]).astype(int) + 1; c = 10 * np.log10(pk / ((C[b] - C[a]) / (b - a)) + 1e-9); hz = pos * SR / 2 / N
        for i, (l, u) in enumerate(BD): m = (hz >= l) & (hz < u); o[t, i] = c[m].mean() if m.any() else np.nan
    ok = lv > np.percentile(lv, 97) * 10 ** -1.8; return np.array([np.nanmedian(o[ok, i]) if np.isfinite(o[ok, i]).any() else np.nan for i in range(6)])
for n, (s, e) in json.load(open('segments.json')).items():
    if n[0] == 'w': continue
    a = con(wavfile.read('org_%s.wav' % n)[1].astype(float), s - .031); r = {}
    for p in glob.glob('rough/%s_*.f32' % n): fv, j = p[:-4].split('_')[1:]; r[(int(fv), float(j))] = con(np.fromfile(p, np.float32).astype(float), s - .031)
    d = {k: np.nanmean(np.abs(v - a) * [1.5, 1.5, 1.2, 1, 1, .6]) for k, v in r.items()}; k = min(d, key=d.get); best[n] = k; now = d[(12000, .004)]; print('%-4s 元 %s | 選んだ %s %s 差 %.1f (今に近い形 %.1f)' % (n, ' '.join('%4.1f' % v for v in a), k, ' '.join('%4.1f' % v for v in r[k]), d[k], now))
json.dump(best, open('rough.json', 'w'))
