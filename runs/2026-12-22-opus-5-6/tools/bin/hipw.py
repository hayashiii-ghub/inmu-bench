# 青いズボンの、ベルトの下での幅: hipw.py 画像:中心x …
import sys; from PIL import Image; import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for a in sys.argv[1:]:
    f,cx=a.split(':'); cx=int(cx); im=np.asarray(Image.open(S+f).convert('RGB').resize((1914,1076)),float); r,g,b=im[...,0],im[...,1],im[...,2]; white=(r>120)&(b>110); blue=(b>38)&(b>1.7*r)&(b>1.15*g)
    col=white[:,cx-14:cx+15].mean(1)>.5; ys=[y for y in range(100,1060) if col[y-6:y].all() and not col[y:y+4].any()]; y0=None
    for y in ys:
        if blue[y+14:y+60,cx-14:cx+15].mean()>.55: y0=y
    if y0 is None: print(f,'なし'); continue
    y1=y0
    while blue[y1,cx-10:cx+11].mean()<.6 and y1<1070: y1+=1
    o=[]
    for d in (14,28,45,65,90):
        y=min(1070,y1+d); row=blue[y-1:y+2].mean(0)>.3; l=q=cx
        while row[max(0,l-5):l].any(): l-=1
        while row[q+1:q+6].any(): q+=1
        o.append(f'{q-l}')
    print(f'{f:28s} シャツの下端 {y0}  ズボンの上端 {y1} (太さ {y1-y0})  幅 {" ".join(o)}')
