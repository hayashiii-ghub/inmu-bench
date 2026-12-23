# 並べた画像の上で、描画の点と動画の点の色を比べる: sheetpick.py 画像 "名前:x,y,X,Y[,r]" ...
import sys; from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); lin=lambda v:((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92
for a in sys.argv[2:]:
    n,p=a.split(':'); p=[int(k) for k in p.split(',')]; r=p[4] if len(p)>4 else 6
    def avg(x,y):
        c=im.crop((x-r,y-r,x+r+1,y+r+1)); d=list(c.getdata()); return [sum(q[k] for q in d)/len(d) for k in range(3)]
    A,B=avg(p[0],p[1]),avg(p[2],p[3]); print(f'{n:14s} 描画{[round(v) for v in A]} 動画{[round(v) for v in B]} x{[round(lin(b)/max(lin(a),1e-4),2) for a,b in zip(A,B)]}')
