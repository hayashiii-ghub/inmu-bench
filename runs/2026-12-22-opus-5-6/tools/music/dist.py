# 元と再現の違いを dB で出す: dist.py 名前...  (js_名前.f32 と org_名前.wav)
import sys, math, numpy as np, torch
from scipy.io import wavfile
src = open('vox2.py').read(); SR = 44100; ns = {'torch': torch, 'math': math, 'SR': SR}; exec(src[src.index('def mel('):src.index('X = feats(x)')], ns)
for n in sys.argv[1:]:
    a = torch.tensor(wavfile.read('org_%s.wav' % n)[1].copy()); y = torch.tensor(np.fromfile('js_%s.f32' % n, np.float32)); L = min(len(a), len(y)); X, Y = ns['feats'](a[:L]), ns['feats'](y[:L])
    m = [(p - q) for p, q in zip(Y, X)]; b = m[0].mean(1); print('%s 差 %.2f dB  帯ごとの偏り(低→高) %s' % (n, sum(q.abs().mean() * w for q, w in zip(m, [1, .4, 1, 1])) / 3.4, ' '.join('%+.1f' % v for v in b.reshape(8, 12).mean(1))))
    wavfile.write('fit_%s.wav' % n, SR, y.numpy())
