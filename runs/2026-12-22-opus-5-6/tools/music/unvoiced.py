# 要所ごとに、元の歌で声帯が鳴っているか(倍音があるか)を見る。鳴っていない所は子音なので、パルスを止めて息だけにする
import json, numpy as np
from scipy.io import wavfile
SR, SP, N = 44100, 60 / 133, 2048; R = np.load('f0c.npy'); o = {}
for n, (s, e) in json.load(open('segments.json')).items():
    x = np.pad(wavfile.read('org_%s.wav' % n)[1].astype(float), N); z = np.load('v6_%s.npz' % n); t = z['t']; f = []
    for q in t:
        v = []
        for off in (-.008, 0, .008):
            c = int(N + (q - t[0]) * SP * SR + off * SR); P = np.abs(np.fft.rfft(x[c - N // 2:c + N // 2] * np.hanning(N), 2 * N)) ** 2; f0 = 440 * 2 ** ((np.interp(q, R[:, 0], R[:, 1]) - 69) / 12) * 2 * N / SR; k = np.arange(1, 7); L = 10 * np.log10(P + 1e-9); w = max(1, int(.1 * f0)); pk = np.array([L[int(h) - w:int(h) + w + 1].max() for h in k * f0]); va = np.array([L[int(h) - w:int(h) + w + 1].mean() for h in (k + .5) * f0]); hz = np.arange(len(P)) * SR / 2 / N
            v.append((np.median(pk - va), 10 * np.log10(P[(hz > 200) & (hz < 3000)].sum() / (P[(hz > 4000) & (hz < 14000)].sum() + 1e-9))))
        h, b = np.median(np.array(v), 0); f.append(bool((h < 9 and b < 0) or b < -7))
    o[n] = f; print('%-4s 子音の要所 %d/%d  ' % (n, sum(f), len(f)) + ' '.join('%.2f' % q for q, u in zip(t, f) if u))
json.dump(o, open('unvoiced.json', 'w'))
