# 場面ごとに、描画を何画素(1076行の画面で、正規分布の幅)ぼかすと動画の細かさに合うか: softfit.py a|b 秒…
import sys,numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; v=sys.argv[1]; G=np.arange(0,3.6,.2)
def E(im,box):
    p=im.crop(box).convert('L'); g=lambda s:np.asarray(p.filter(ImageFilter.GaussianBlur(s)),float); a=np.asarray(p,float); L=[a,g(.6),g(1.2),g(2.4),g(4.8)]; return np.array([np.sqrt(((L[k]-L[k+1])**2).mean()) for k in range(4)])
for t in sys.argv[2:]:
    n=round(float(t)*30)+1; A=Image.open(S+f'f30h/{n:04d}.jpg').convert('RGB').resize((1914,1076)); B=Image.open(S+f'frames/full_{v}_{t}.jpg').convert('RGB').resize((1914,1076)); o=[]
    C=[B.filter(ImageFilter.GaussianBlur(float(k))) if k else B for k in G]
    for box in ((100,60,1860,1040),(560,150,1360,900)):
        a=E(A,box); e=[np.abs(np.log(a/np.maximum(E(c,box),.02)))@[.5,1,1,.5] for c in C]; k=int(np.argmin(e)); o.append((round(float(G[k]),1),(a/E(B,box)).round(2).tolist()))
    print(t,'全体',o[0][0],o[0][1],' 中央',o[1][0],o[1][1])
