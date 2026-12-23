# 低い太鼓の鳴り始めから、拍の速さと位置を測る
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks
sr, x = wavfile.read('src.wav'); x = x.mean(1)
def env(lo, hi, win=.004):
    s = butter(4, [lo, hi], 'band', fs=sr, output='sos') if lo else butter(4, hi, 'low', fs=sr, output='sos'); y = np.abs(sosfiltfilt(s, x)); n = int(win * sr); return np.convolve(y, np.ones(n) / n, 'same')
H = 48; click = env(2000, 7000)[::H]; low = env(0, 120, .008)[::H]; fs = sr / H
flux = np.maximum(0, np.diff(np.log(low + 1e-3), prepend=np.log(low[0] + 1e-3))); flux = np.convolve(flux, np.ones(9) / 9, 'same')
pk, _ = find_peaks(flux, height=np.percentile(flux, 97), distance=int(.2 * fs)); t = pk / fs
best = None
for bpm in np.arange(130, 136, .02):
    sp = 60 / bpm; ph = np.exp(2j * np.pi * t / sp); r = abs(ph.mean()); best = max(best or (0,), (r, bpm, (np.angle(ph.mean()) / 2 / np.pi) % 1 * sp))
r, bpm, off = best; print('そろい具合 %.3f  BPM %.2f  位相 %.4f' % best); k = round((4.189 - off) / (60 / bpm)); print('4.189秒に近い拍の時刻: %.4f' % (off + k * 60 / bpm))
b = (t - 4.189) * 133 / 60; print('鳴り始め(拍, 133BPM・4.189秒を0とする):'); print(' '.join('%.2f' % v for v in b if -8 < v < 68))
