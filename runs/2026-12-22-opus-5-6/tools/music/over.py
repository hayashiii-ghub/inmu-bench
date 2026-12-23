# 元の歌の絵(縦は等間隔のHz)に、読み取った高さの倍音を点で重ねる: over.py 出力.png 始め拍 終わり拍 上Hz 段 ...  赤=前の読み 緑=新しい読み
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
out, b0, b1, hi, rows = sys.argv[1], *map(float, sys.argv[2:5]), int(sys.argv[5]); SR, T0, SP = 44100, 4.2031, 60 / 133; x = wavfile.read('vocals.wav')[1].mean(1).astype(float); A, B = np.load('f0.npy'), np.load(sys.argv[6] if len(sys.argv) > 6 else 'f0b.npy'); W, H = 1800, 1100 // rows - 14; im = Image.new('RGB', (W, 1100)); d = ImageDraw.Draw(im); N = 4096
for r in range(rows):
    s, e = b0 + (b1 - b0) * r / rows, b0 + (b1 - b0) * (r + 1) / rows; a = int((T0 + s * SP) * SR); L = int((e - s) * SP * SR); hop = max(1, L // 900); f, t, Z = stft(x[a - N // 2:a + L + N // 2], SR, nperseg=N, noverlap=N - hop, nfft=4 * N, padded=False, boundary=None); n = int(hi / f[1]); G = 20 * np.log10(np.abs(Z[:n]) + 1e-7) + 6 * np.log2(f[:n, None] / 300 + .5); G = ((G - np.percentile(G, 99.7) + 42) / 42).clip(0, 1); Y0 = r * (H + 14)
    im.paste(Image.fromarray((G[::-1] * 255).astype(np.uint8)).resize((W, H)).convert('RGB'), (0, Y0))
    for q in np.arange(np.ceil(s * 4) / 4, e, .25): X = (q - s) / (e - s) * W; d.line([X, Y0, X, Y0 + H], fill=(200, 200, 255) if q % 1 == 0 else (60, 70, 110)); d.text((X + 2, Y0 + H + 1), '%g' % q, fill=(255, 220, 90))
    for k, col, sh in ((A, (255, 60, 60), 0), (B, (60, 255, 90), 8)):
        for q in np.arange(s, e, (e - s) / 110):
            p = np.interp(q, k[:, 0], k[:, 1]); g = 440 * 2 ** ((p - 69) / 12); X = (q - s) / (e - s) * W + sh
            for h in range(1, 40):
                if g * h < hi: Y = Y0 + H - g * h / hi * H; d.line([X, Y, X + 4, Y], fill=col)
    for m in (41, 53, 60, 65, 72, 77, 84): g = 440 * 2 ** ((m - 69) / 12); g < hi and d.text((2, Y0 + H - g / hi * H - 6), '%s%d' % ('C' if m % 12 == 0 else 'F', m // 12 - 1), fill=(255, 180, 60))
im.save(out)
