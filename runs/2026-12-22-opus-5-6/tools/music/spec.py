# 音の高さと時間の絵を作る: spec.py 入力.wav 出力.png [始め拍 終わり拍] 。横は拍、縦は半音。白い縦線は4拍ごと
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
src, out = sys.argv[1:3]; b0, b1 = (float(v) for v in (sys.argv[3:5] or (0, 66.5)))
sr, x = wavfile.read(src); x = x.astype(np.float32); x = x.mean(1) if x.ndim > 1 else x
T0, SP = 4.189, 60 / 133
a, b = int((T0 + b0 * SP) * sr), int((T0 + b1 * SP) * sr); x = x[max(0, a - 8192):b + 8192]
f, t, Z = stft(x, sr, nperseg=8192, noverlap=8192 - 480, boundary=None); P = np.abs(Z) ** 2; t = t - 8192 / sr
lo, hi = 28, 120; rows = []
for m in np.arange(lo, hi, .5):
    c = 440 * 2 ** ((m - 69) / 12); w = np.exp(-.5 * ((f - c) / max(c * .012, 4)) ** 2); rows.append((P * w[:, None]).sum(0) / w.sum())
D = 10 * np.log10(np.array(rows) + 1e-12); D = D - np.percentile(D, 99.7); D = np.clip((D + 55) / 55, 0, 1)
n = 3; W = 1800; H = 368; im = Image.new('RGB', (W, n * (H + 14)))
for i in range(n):
    s, e = b0 + (b1 - b0) * i / n, b0 + (b1 - b0) * (i + 1) / n; k = (t >= (s - b0) * SP) & (t < (e - b0) * SP)
    g = Image.fromarray((D[::-1][:, k] * 255).astype(np.uint8)).resize((W, H)); im.paste(g.convert('RGB'), (0, i * (H + 14))); d = ImageDraw.Draw(im)
    for q in range(int(np.ceil(s)), int(e) + 1):
        X = (q - s) / (e - s) * W; d.line([X, i * (H + 14), X, i * (H + 14) + H], fill=(255, 255, 255) if q % 4 == 0 else (70, 90, 150)); d.text((X + 2, i * (H + 14) + H), str(q), fill=(255, 220, 90))
    for m in range(36, hi, 12): Y = i * (H + 14) + H - (m - lo) / (hi - lo) * H; d.line([0, Y, W, Y], fill=(120, 60, 60)); d.text((2, Y - 11), 'C' + str(m // 12 - 1), fill=(255, 140, 140))
im.save(out)
