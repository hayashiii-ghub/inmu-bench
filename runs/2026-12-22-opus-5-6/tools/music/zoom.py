# 細かい絵: zoom.py 入力.wav 出力.png 始め拍 終わり拍 [段数] [下のHz 上のHz]。縦は対数の高さ、右端に音名、横は拍(曲の拍0=4.2031秒)
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
src, out, b0, b1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); n = int(sys.argv[5]) if len(sys.argv) > 5 else 2; lo, hi = (float(v) for v in sys.argv[6:8]) if len(sys.argv) > 7 else (90, 6000)
T0, SP = float(sys.argv[8]) if len(sys.argv) > 8 else 4.2031, 60 / 133
sr, x = wavfile.read(src); x = x.astype(np.float32); x = x.mean(1) if x.ndim > 1 else x
W, H = 1800, 1100 // n - 14; im = Image.new('RGB', (W, n * (H + 14)))
for i in range(n):
    s, e = b0 + (b1 - b0) * i / n, b0 + (b1 - b0) * (i + 1) / n; N = 4096; a = int((T0 + s * SP) * sr) - N // 2; L = int((e - s) * SP * sr); hop = max(1, L // W); seg = np.zeros(L + N, np.float32); src_ = x[max(0, a):a + L + N]; seg[max(0, -a):max(0, -a) + len(src_)] = src_
    f, t, Z = stft(seg, sr, window='hann', nperseg=N, noverlap=N - hop, nfft=N * 2, boundary=None, padded=False); P = np.abs(Z); ys = np.geomspace(hi, lo, H); idx = np.interp(ys, f, np.arange(len(f))); i0 = idx.astype(int); fr = (idx - i0)[:, None]; G = P[i0] * (1 - fr) + P[np.minimum(i0 + 1, len(f) - 1)] * fr
    G = G * (ys[:, None] / 300) ** .5; D = 20 * np.log10(G + 1e-9); D = np.clip((D - np.percentile(D, 99.8) + 50) / 50, 0, 1); g = Image.fromarray((D * 255).astype(np.uint8)).resize((W, H)); im.paste(g.convert('RGB'), (0, i * (H + 14))); d = ImageDraw.Draw(im); Y0 = i * (H + 14)
    for q in np.arange(np.ceil(s * 4) / 4, e, .25):
        X = (q - s) / (e - s) * W; d.line([X, Y0, X, Y0 + H], fill=(255, 255, 255) if q % 4 == 0 else (90, 120, 220) if q % 1 == 0 else (50, 60, 90)); 
        if q % .5 == 0: d.text((X + 2, Y0 + H + 1), '%g' % q, fill=(255, 220, 90))
    for m in range(24, 120):
        fr_ = 440 * 2 ** ((m - 69) / 12)
        if lo < fr_ < hi and m % 12 in (0, 5):
            Y = Y0 + np.log(hi / fr_) / np.log(hi / lo) * H; d.line([0, Y, W, Y], fill=(130, 60, 60) if m % 12 == 0 else (90, 70, 40)); d.text((2, Y - 11), ('C' if m % 12 == 0 else 'F') + str(m // 12 - 1), fill=(255, 140, 140))
im.save(out)
