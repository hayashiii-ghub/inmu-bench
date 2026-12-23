"""同じ物の色を描画と動画で比べ、元の色に掛ける倍率(線形)を出す"""
import sys; from PIL import Image, ImageStat
F=lambda s:Image.open(s).convert('RGB'); lin=lambda v:((v/255+.055)/1.055)**2.4 if v/255>.04045 else v/255/12.92
def avg(im,b): 
    d=list(im.crop(b).getdata()); d.sort(key=sum); d=d[len(d)//5:len(d)*4//5]; return [sum(p[k] for p in d)/len(d) for k in range(3)]
tag=sys.argv[1]; rows=eval(open(sys.argv[2]).read()); cache={}
for name,i,n,mine,vid in rows:
    a=cache.setdefault(('m',i),None) or F(f'../frames/full_{tag}_{i}.jpg'); cache[('m',i)]=a
    v=cache.setdefault(('v',n),None) or F(f'../f30h/{n:04d}.jpg'); cache[('v',n)]=v
    p,q=avg(a,mine),avg(v,vid); print(f"{name:14s} 描画({p[0]:.0f},{p[1]:.0f},{p[2]:.0f}) 動画({q[0]:.0f},{q[1]:.0f},{q[2]:.0f}) 倍率 "+' '.join(f'{lin(y)/max(lin(x),1e-4):.2f}' for x,y in zip(p,q)))
