"""2枚の同じ画面で点の色を比べる: pts.py 動画コマ 描画画像 "名前:x,y[,u,v]" …（座標は 1914×1076。u,v は描画側がちがうとき）"""
import sys, statistics as st; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; f,p,*P=sys.argv[1:]
med=lambda im,x,y,r=6: tuple(int(st.median(c)) for c in zip(*[im.getpixel((x+i,y+j)) for i in range(-r,r+1) for j in range(-r,r+1)]))
V=Image.open(S+f'f30h/{int(f):04d}.jpg').convert('RGB'); R=Image.open(S+p).convert('RGB')
for q in P:
    n,c=q.split(':'); c=list(map(int,c.split(','))); x,y=c[:2]; u,v=c[2:] or (x,y); a=med(V,x,y); b=med(R,u,v); print(n.ljust(8),a,b,' '.join(f'{((i/255)**2.2)/max((j/255)**2.2,1e-5):.2f}' for i,j in zip(a,b)))
