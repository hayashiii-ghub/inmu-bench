# 柵の柱の間隔(px): python -I pitch.py 画像:x0,y0,x1,y1 …
import sys; from PIL import Image; import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for a in sys.argv[1:]:
    f,b=a.split(':'); b=list(map(int,b.split(','))); m=np.asarray(Image.open(S+f).convert('L').crop(b),float).mean(0)
    k=np.ones(61)/61; m=m-np.convolve(np.pad(m,30,'edge'),k,'valid'); m-=m.mean(); n=len(m); w=m*np.hanning(n); F=np.abs(np.fft.rfft(w,8192)); fr=np.fft.rfftfreq(8192); ok=(fr>1/90)&(fr<1/14); i=np.argmax(F*ok); print(f'{a:60s} 間隔 {1/fr[i]:.1f}px  強さ {F[i]/n:.2f}')
