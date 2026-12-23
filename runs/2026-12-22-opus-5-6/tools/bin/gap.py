# センターのシャツの見える幅(上着の前の開き)を、あごからベルトまでの高さごとに測る: gap.py 画像:中心x:あごy:ベルトy …
import sys; from PIL import Image; import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for a in sys.argv[1:]:
    f,cx,y0,y1=a.split(':'); cx,y0,y1=int(cx),int(y0),int(y1); im=np.asarray(Image.open(S+f).convert('RGB').resize((1914,1076)),float); r,g,b=im[...,0],im[...,1],im[...,2]
    ok=((r>62)&(b<1.55*r)); o=[]
    for k in (.25,.4,.55,.7,.85):
        y=int(y0+k*(y1-y0)); row=ok[max(0,y-1):y+2].mean(0)>.5; l=q=cx
        while l>200 and row[max(0,l-6):l].any(): l-=1
        while q<1700 and row[q+1:q+7].any(): q+=1
        o.append(f'{q-l:4d}')
    print(f'{f:28s}', ' '.join(o))
