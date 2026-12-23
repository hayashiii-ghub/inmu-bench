# 帽子の下のふちの高さ(画素)を、縦の線ごとに動画と描画で比べる
import numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; R={952:(1590,1690),958:(1450,1550),964:(1410,1510),1015:(1430,1530),1020:(1470,1580),1024:(1500,1610)}
def L(f): return np.asarray(Image.open(f).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(1)),float)[...,2]
for n,(x0,x1) in R.items():
    a=L(S+f'f30h/{n:04d}.jpg'); b=L(S+f'frames/strip/n{n}.jpg'); o=[]
    for x in range(x0,x1+1,10):
        r=[]
        for I in (a,b):
            c=I[30:290,x]; t=[y for y in range(4,len(c)) if c[y-4]>140 and c[y]<115]; r.append(30+t[0] if t else None)
        o.append(f'{x}:{r[0]}/{r[1]}')
    print(n,'動画/描画',' '.join(o))
