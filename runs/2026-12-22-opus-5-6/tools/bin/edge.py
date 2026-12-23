"""横線・縦線の位置を、動画と描画で比べる: edge.py コマ h|v 帯の始まり 終わり 線をさがす範囲の始まり 終わり … """
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def edge(im,ax,a,b,lo,hi,sign=0):
    px=im.load(); L=lambda p: .3*p[0]+.59*p[1]+.11*p[2]
    prof=[sum(L(px[(t,s) if ax=='h' else (s,t)]) for t in range(a,b))/(b-a) for s in range(lo-2,hi+3)]
    g=[prof[i+2]+prof[i+1]-prof[i-1]-prof[i-2] for i in range(2,len(prof)-2)]; k=max(range(len(g)),key=lambda i:abs(g[i])); 
    m=[abs(g[i])**2 for i in range(max(0,k-2),min(len(g),k+3))]; c=sum(w*(max(0,k-2)+i) for i,w in enumerate(m))/(sum(m) or 1); return lo+c,g[k]
a=sys.argv[1:]
for i in range(0,len(a),6):
    n,ax,p,q,lo,hi=a[i],a[i+1],*map(int,a[i+2:i+6]); r=[edge(Image.open(S+f).convert('RGB'),ax,p,q,lo,hi) for f in (f'f30h/{int(n):04d}.jpg',f'frames/mo_{n}.jpg')]
    print(n,ax,f'{p}-{q}','動画 %.1f (%.0f)  描画 %.1f (%.0f)  差 %.1f'%(*r[0],*r[1],r[0][0]-r[1][0]))
