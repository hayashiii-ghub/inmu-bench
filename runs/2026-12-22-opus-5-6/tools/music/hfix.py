# 歌の高い帯(4-16kHz)の強さの差を、区切りごとに測る
import sys, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
o = {}; q1 = butter(3, [3800, 7000], 'band', fs=44100, output='sos'); q2 = butter(3, [7000, 16000], 'band', fs=44100, output='sos')
for n in sys.argv[1:]:
    a = wavfile.read('org_%s.wav' % n)[1].astype(float); y = np.fromfile('js_%s.f32' % n, np.float32).astype(float); L = min(len(a), len(y)); o[n] = [round(10 * np.log10(np.mean(sosfiltfilt(q, a[:L]) ** 2) / np.mean(sosfiltfilt(q, y[:L]) ** 2)), 1) for q in (q1, q2)]
print(o); json.dump(o, open('hfix.json', 'w'))
