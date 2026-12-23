# 上着(青)の上の輪かくを、動画と描画で列ごとに比べる: shol.py コマ:描画jpg …
import sys; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def top(p):
    im=Image.open(S+p).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(2)); px=im.load(); r={}
    for x in list(range(20,620,40))+list(range(1140,1800,40)):
        for y in range(120,1070,2):
            a,b,c=px[x,y]
            if c>a*1.45 and c>b*1.18 and c>45 and all(px[x,min(1075,y+k)][2]>px[x,min(1075,y+k)][0]*1.35 for k in (8,16,24)): r[x]=y; break
    return r
for s in sys.argv[1:]:
    n,p=s.split(':'); v,d=top('f30h/%04d.jpg'%int(n)),top(p); print(n,' '.join('%d:%s/%s(%s)'%(x,v.get(x,'-'),d.get(x,'-'),'%+d'%(d[x]-v[x]) if x in v and x in d else '') for x in sorted(set(v)|set(d))))
