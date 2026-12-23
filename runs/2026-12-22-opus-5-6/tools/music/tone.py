# 太鼓と低音の音色を測る
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
T0, SP = 4.2031, 60 / 133; D = 'stems/htdemucs_ft/src/'
sr, d = wavfile.read(D + 'drums.wav'); d = d.mean(1).astype(float); _, bs = wavfile.read(D + 'bass.wav'); bs = bs.mean(1).astype(float)
cut = lambda x, b, w, pre=.02: x[int((T0 + b * SP - pre) * sr):int((T0 + b * SP - pre) * sr) + int(w * sr)]
bp = lambda x, lo, hi: sosfiltfilt(butter(3, [lo, hi], 'band', fs=sr, output='sos'), x)
db = lambda v: 20 * np.log10(v + 1e-9)
def mean(beats, w): return np.mean([cut(d, b, w) for b in beats], 0)
k = mean([8, 12, 16, 20, 24, 28, 40, 44], .45); l = bp(k, 25, 900); z = np.where((l[:-1] < 0) & (l[1:] >= 0))[0]; z = z + (-l[z]) / (l[z + 1] - l[z])
print('低い太鼓: 時刻ms:高さHz'); print(' '.join('%d:%d' % ((a / sr - .02) * 1000, sr / (b - a)) for a, b in zip(z, z[1:]) if b - a > sr / 900))
print('大きさ(10ms毎 dB)'); print(' '.join('%.0f' % db(np.abs(k[int((.01 + i * .01) * sr):int((.02 + i * .01) * sr)]).max()) for i in range(42)))
s = mean([5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], .45) - k; print('手拍子(2・4拍目から低い太鼓を引いた残り) 帯ごとの大きさ dB: 時刻0,20,40,..200ms')
B = [(120, 300), (300, 700), (700, 1400), (1400, 2800), (2800, 5600), (5600, 10000), (10000, 18000)]
def bands(y): return '\n'.join('%6d-%5d ' % b + ' '.join('%4.0f' % db(np.sqrt(np.mean(bp(y, *b)[int((.02 + i * .02) * sr):int((.04 + i * .02) * sr)] ** 2))) for i in range(11)) for b in B)
print(bands(s)); print('裏拍の金物(.5拍)'); print(bands(mean([b + .5 for b in (4, 6, 7, 8, 11, 12, 15, 16, 19, 20, 22, 23, 24, 28)], .3))); print('.75拍の小さい音'); print(bands(mean([4.75, 8.75, 12.75, 16.75, 20.75, 24.75, 28.75, 32.75], .1 + .16)[:int(.26 * sr)] if 0 else np.mean([cut(d, b, .3) for b in (4.75, 8.75, 12.75, 16.75, 20.75, 24.75, 28.75, 32.75)], 0)))
N = 1 << 17; f = np.fft.rfftfreq(N, 1 / sr)
print('低音の倍音(基音を0dB)');
for b, w, n in ((4.25, .7, 29), (16.2, 1.6, 37), (17.2, .7, 37), (30.2, .7, 34), (44.2, .7, 29), (54.2, 1.4, 25)):
    y = cut(bs, b, w * SP, 0); P = np.abs(np.fft.rfft(y * np.hanning(len(y)), N)); f0 = 440 * 2 ** ((n - 69) / 12); g = (f > f0 * .94) & (f < f0 * 1.06); f0 = f[g][P[g].argmax()]
    H = [P[(f > f0 * (h - .3)) & (f < f0 * (h + .3))].max() for h in range(1, 17)]; print('拍%.1f %.1fHz(%.2f) ' % (b, f0, 69 + 12 * np.log2(f0 / 440)) + ' '.join('%.0f' % db(h / H[0]) for h in H))
print('低音の大きさ(1/8拍毎 dB, 1行4拍)'); e = np.abs(bs)
for bar in range(4, 68, 4): print('%2d ' % bar + ' | '.join(' '.join('%3.0f' % max(-60, db(np.sqrt(np.mean(cut(bs, bar + q + i / 8, SP / 8, 0) ** 2)))) for i in range(8)) for q in range(4)))
