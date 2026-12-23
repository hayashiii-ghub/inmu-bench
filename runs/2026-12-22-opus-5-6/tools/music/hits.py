# 太鼓の一打を、くり返しの平均から取り出して数値にする
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
SR, T0, SP = 44100, 4.2031, 60 / 133; _, D = wavfile.read('drums.wav'); d = D.mean(1).astype(float)
def cut(b, w, pre=.02, x=d): a = int(round((T0 + b * SP - pre) * SR)); return x[a:a + int(w * SR)]
def align(bs, w): # 低音の波形で細かく位置を合わせてから平均する
    ref = np.mean([cut(b, w) for b in bs], 0); lp = butter(3, 400, 'low', fs=SR, output='sos')
    for _ in range(3):
        o, sh = [], []
        for b in bs:
            y = cut(b, w + .01, .025); c = np.correlate(sosfiltfilt(lp, y), sosfiltfilt(lp, ref), 'valid'); k = int(c.argmax()); o.append(y[k:k + len(ref)]); sh.append((k / SR - .005) * 1000)
        ref = np.median(o, 0)
    return ref, sh
odd = [b for b in range(4, 57, 2) if b not in (56,)]; even = [b for b in range(5, 57, 2)]
K, s1 = align(odd, .44); C, s2 = align(even, .44); print('位置のずれ(ms) 表拍 %.1f±%.1f  裏拍 %.1f±%.1f' % (np.mean(s1), np.std(s1), np.mean(s2), np.std(s2)))
wavfile.write('hit_kick.wav', SR, K.astype(np.float32)); wavfile.write('hit_clap.wav', SR, C.astype(np.float32))
l = sosfiltfilt(butter(4, 700, 'low', fs=SR, output='sos'), K); z = np.where((l[:-1] < 0) != (l[1:] < 0))[0]; z = z + l[z] / (l[z] - l[z + 1]); pk = [np.abs(l[int(a):int(b) + 1]).max() for a, b in zip(z, z[1:])]
print('低い太鼓: 時刻ms 高さHz 山の大きさ'); print(' '.join('%.1f:%.0f:%.3f' % (((a + b) / 2 / SR - .02) * 1000, SR / 2 / (b - a), p) for a, b, p in zip(z, z[1:], pk) if p > .004))
bp = lambda x, lo, hi: sosfiltfilt(butter(3, [lo, min(hi, 21000)], 'band', fs=SR, output='sos'), x); BD = [(200, 400), (400, 800), (800, 1600), (1600, 3200), (3200, 6400), (6400, 12000), (12000, 20000)]
def tab(y, n, st): 
    for lo, hi in BD: q = bp(y, lo, hi); print('%5d-%5d ' % (lo, hi) + ' '.join('%4.0f' % (20 * np.log10(np.sqrt(np.mean(q[int((.015 + i * st) * SR):int((.015 + (i + 1) * st) * SR)] ** 2)) + 1e-6)) for i in range(n)))
print('低い太鼓の高い帯 (-5ms から 10ms ごと)'); tab(K, 14, .01); print('2・4拍目から低い太鼓を引いた残り'); tab(C - K, 24, .01)
print('一打ごとの強さ: 低い太鼓(40-120Hz) と 手拍子(2-6kHz) dB'); lo, hi = bp(d, 40, 120), bp(d, 2000, 6000); r = lambda x, b, w: 20 * np.log10(np.sqrt(np.mean(cut(b, w, 0, x) ** 2)) + 1e-6)
print(' '.join('%d:%.0f/%.0f' % (b, r(lo, b, .15), r(hi, b, .05)) for b in range(4, 67)))
print('16分ごとの金物(6-16kHz) dB, 1行4拍'); hh = bp(d, 6000, 16000)
for bar in range(0, 68, 4): print('%2d ' % bar + ' | '.join(' '.join('%3.0f' % r(hh, bar + q / 4, .045) for q in range(i, i + 4)) for i in range(0, 16, 4)))
