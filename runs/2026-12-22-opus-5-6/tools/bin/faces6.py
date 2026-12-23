# 食堂の顔を並べる: faces6.py 出力 倍率 "コマ:人(1-6),…"…  上=動画 下=描画
import sys,json; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; D=json.load(open(S+'frames/map.json')); o,z,*T=sys.argv[1:]; z=float(z); C=[]
for t in T:
    n,L=t.split(':')
    for i in L.split(','):
        P=[p for p in D[n] if p[2]==9+int(i) and abs(p[4])<.05]; x=sum(p[0] for p in P)/len(P); y=sum(p[1] for p in P)/len(P); w=66 if i!='6' else 92; C.append((n,int(x),int(y),w))
m=min(9,len(C)); w=int(1880/m); h=int(w*1.25); R=(len(C)+m-1)//m; W=Image.new('RGB',(m*w,R*2*h))
for k,(n,x,y,r) in enumerate(C):
    for j,f in enumerate((f'f30h/{int(n):04d}.jpg',f'frames/strip/n{n}.jpg')):
        im=Image.open(S+f).convert('RGB').resize((1914,1076)); q=int(r*1.25); W.paste(im.crop((x-r,y-q,x+r,y+q)).resize((w-3,h-3),Image.LANCZOS),(k%m*w,(k//m*2+j)*h))
W.save(S+o,quality=94)
