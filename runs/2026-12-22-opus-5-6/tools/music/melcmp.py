# 聞き取りに近い目の粗さ(25ミリ秒・80帯)で、いくつかの音を縦に並べる: melcmp.py 出力.png 名前.wav ...
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
out, fs = sys.argv[1], sys.argv[2:]; H = 1100 // len(fs) - 4; im = Image.new('RGB', (1800, 1100)); d = ImageDraw.Draw(im)
m = lambda v: 2595 * np.log10(1 + v / 700); e = 700 * (10 ** (np.linspace(m(60), m(8000), 82) / 2595) - 1)
for i, p in enumerate(fs):
    sr, x = (44100, np.fromfile(p, np.float32)) if p.endswith('.f32') else wavfile.read(p); x = x.astype(float); x = x.mean(1) if x.ndim > 1 else x; f, t, Z = stft(x, sr, nperseg=1102, noverlap=1102 - 220, nfft=4096, padded=False); P = np.abs(Z) ** 2; w = np.minimum((f[None] - e[:-2, None]) / (e[1:-1] - e[:-2])[:, None], (e[2:, None] - f[None]) / (e[2:] - e[1:-1])[:, None]).clip(0); L = 10 * np.log10(w @ P / w.sum(1, keepdims=True) + 1e-10); top = np.percentile(L, 99.7); G = ((L - top + 45) / 45).clip(0, 1)[::-1]; im.paste(Image.fromarray((G * 255).astype(np.uint8)).resize((1800, H)).convert('RGB'), (0, i * (H + 4))); d.text((4, i * (H + 4) + 2), p, fill=(255, 220, 90))
im.save(out)
