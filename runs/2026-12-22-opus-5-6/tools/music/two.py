# 混ぜた音(または楽器ごと)を、元と再現で上下に並べた絵にする: two.py 名前 始め拍 終わり拍 出力.png [下Hz 上Hz]
import sys, subprocess, numpy as np
from scipy.io import wavfile
from PIL import Image
w, a, b, out = sys.argv[1:5]; lo, hi = sys.argv[5:7] if len(sys.argv) > 6 else ('50', '12000'); NAME = dict(drums='drums', bass='bass', stabs='other', singers='vocals', all='mix'); SR = 44100; y = np.fromfile('out_%s.f32' % w, np.float32).reshape(-1, 2); x = wavfile.read(NAME[w] + '.wav')[1]; s = int(4.189 * SR); x = x[s:s + len(y)]
if w == 'all': y = y * np.sqrt((x ** 2).mean() / (y ** 2).mean())
im = Image.new('RGB', (1800, 1100))
for i, z in enumerate((x, y)): wavfile.write('two_%d.wav' % i, SR, z.astype(np.float32)); subprocess.run([sys.executable, '-I', 'zoom.py', 'two_%d.wav' % i, 'two_%d.png' % i, a, b, '1', lo, hi, '0'], check=True); im.paste(Image.open('two_%d.png' % i).resize((1800, 550)), (0, 550 * i))
im.save(out)
