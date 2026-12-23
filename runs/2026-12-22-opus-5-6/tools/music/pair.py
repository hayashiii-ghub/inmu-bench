# 元と再現を上下に並べた絵: pair.py 名前 始め拍 終わり拍
import sys, subprocess
n, a, b = sys.argv[1:4]
from PIL import Image
for k in ('org', 'fit'): subprocess.run([sys.executable, '-I', 'zoom.py', '%s_%s.wav' % (k, n), '%s_%s.png' % (k, n), a, b, '1', '90', '9000', str(-float(a) * 60 / 133)], check=True)
A, B = Image.open('org_%s.png' % n), Image.open('fit_%s.png' % n); h = 540; im = Image.new('RGB', (1800, 2 * h)); im.paste(A.resize((1800, h)), (0, 0)); im.paste(B.resize((1800, h)), (0, h)); im.save('pair_%s.png' % n)
