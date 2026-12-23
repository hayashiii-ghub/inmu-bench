# 左右の広がり(帯ごとの 差/和 dB)と、音が切れたあとの響きの減り方を測る
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
SR, T0, SP = 44100, 4.189, 60 / 133; BD = [(100, 300), (300, 700), (700, 1500), (1500, 3000), (3000, 6000), (6000, 12000)]
for s, segs in (('vocals', [('p1', .4, 4.7), ('掛け声1', 4.9, 7.1), ('叫び', 7.4, 8.8), ('掛け声2', 8.9, 11.1), ('落ちる声', 11.4, 12.3), ('p2', 12.5, 17.6), ('p2後', 18, 20.6), ('p3', 28.5, 33.7), ('p4', 37, 47.4), ('p5', 52, 60.8), ('きざみ', 61.3, 66.4)]), ('drums', [('全体', 4, 56), ('頭の余韻', 0, 1)]), ('other', [('前', 4, 36), ('後', 36, 52)]), ('bass', [('全体', 4, 52)])):
    _, D = wavfile.read(s + '.wav'); M, S = (D[:, 0] + D[:, 1]) / 2, (D[:, 0] - D[:, 1]) / 2
    for n, a, b in segs:
        i, j = int((T0 + a * SP) * SR), int((T0 + b * SP) * SR); o = []
        for lo, hi in BD: q = butter(3, [lo, hi], 'band', fs=SR, output='sos'); m, d = (np.sqrt(np.mean(sosfiltfilt(q, x[i:j]) ** 2)) + 1e-9 for x in (M, S)); o.append('%+.0f' % (20 * np.log10(d / m)))
        print('%-7s %-6s 差/和 dB %s' % (s, n, ' '.join(o)))
_, D = wavfile.read('vocals.wav'); q = butter(3, [250, 3000], 'band', fs=SR, output='sos'); x = sosfiltfilt(q, D.mean(1)); y = sosfiltfilt(q, (D[:, 0] - D[:, 1]) / 2)
for n, b in (('17.6拍で切れたあと', 17.55), ('47.5拍', 47.45), ('11.05拍', 11.0), ('2.75拍', 2.7)):
    print(n, '和', ' '.join('%.0f' % (20 * np.log10(np.sqrt(np.mean(x[int((T0 + b * SP + k * .02) * SR):int((T0 + b * SP + k * .02 + .02) * SR)] ** 2)) + 1e-6)) for k in range(16)), ' 差', ' '.join('%.0f' % (20 * np.log10(np.sqrt(np.mean(y[int((T0 + b * SP + k * .02) * SR):int((T0 + b * SP + k * .02 + .02) * SR)] ** 2)) + 1e-6)) for k in range(16)))
