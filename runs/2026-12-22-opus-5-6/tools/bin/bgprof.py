# 横顔のカットの背景: 人のいない列で、空→街→手すり→すき間 の明るさを縦に読む。bgprof.py コマ:x0-x1[:描画jpg] …
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def prof(p,x0,x1):
    im=Image.open(S+p).convert('RGB').resize((1914,1076)).crop((x0,0,x1,1076)).resize((1,1076),Image.BOX); return [im.getpixel((0,y)) for y in range(1076)]
for s in sys.argv[1:]:
    q=s.split(':'); x0,x1=map(int,q[1].split('-'))
    for tag,p in [('動画','f30h/%04d.jpg'%int(q[0]))]+([('描画',q[2])] if len(q)>2 else []):
        P=prof(p,x0,x1); print(q[0],tag,q[1],' '.join('%d:%d,%d,%d'%(y,*P[y]) for y in range(20,1076,48)))
        L=[sum(v)/3 for v in P]; g=[L[min(1075,y+12)]-L[max(0,y-12)] for y in range(1076)]
        up=sorted(range(40,1050),key=lambda y:g[y])[:1]; dn=[y for y in range(40,1050) if g[y]>6 and g[y]==max(g[max(0,y-40):y+40])]
        print('    空→街',up,round(g[up[0]]),' 暗→明',[(y,round(g[y])) for y in dn])
