"""横一線の色を動画と描画で並べる: cross.py コマ:描画jpg y x0 x1 刻み"""
import sys; import numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; n,p=sys.argv[1].split(':'); y,x0,x1,d=map(int,sys.argv[2:6]); L=lambda m:np.asarray(Image.open(S+m).convert('RGB').resize((1914,1076)),float); a,b=L('f30h/%04d.jpg'%int(n)),L(p)
for x in range(x0,x1,d): f=lambda m:np.median(m[y-5:y+6,x-5:x+6].reshape(-1,3),0).astype(int); print(x,f(a),f(b), '明るさ',int(f(a).sum()/3),int(f(b).sum()/3))
