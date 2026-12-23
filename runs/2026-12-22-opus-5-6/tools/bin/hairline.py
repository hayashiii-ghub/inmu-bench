# 料理人のこめかみの明るさを、角度×高さの表にして動画と描画を比べる。地図の1点 = [u, v, 部品, x, y, z]
import json, numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; D=json.load(open(S+'frames/map_line.json')); A=[36,42,48,54,60,66,72,78]; YS=range(56,-26,-6); T={}
for nm in ('動画','描画'):
    acc={}
    for n in D:
        P=np.array([p[:6] for p in D[n]],float); k=P[:,2]==15; u,v,X,Y,Z=P[k,0],P[k,1],P[k,3],P[k,4]*1000,P[k,5]
        I=np.asarray(Image.open(S+(f'f30h/{int(n):04d}.jpg' if nm=='動画' else f'frames/strip/n{int(n)}.jpg')).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(1)),float)[...,1]
        g=I[np.clip(v.round().astype(int),0,1075),np.clip(u.round().astype(int),0,1913)]; ang=np.degrees(np.arctan2(X,Z))
        for a in A:
            for y in YS:
                m=(abs(ang-a)<3)&(abs(Y-y)<3)
                if m.sum()>3: acc.setdefault((a,y),[]).append(np.median(g[m]))
    T[nm]=acc
print('高さmm  '+' '.join(f'{a:4d}' for a in A)+'   |  '+' '.join(f'{a:4d}' for a in A)+'   (左=動画 右=描画, 列=角度)')
for y in YS: print(f'{y:5d}   '+' '.join(f'{np.median(T["動画"][(a,y)]):4.0f}' if (a,y) in T['動画'] else '   .' for a in A)+'   |  '+' '.join(f'{np.median(T["描画"][(a,y)]):4.0f}' if (a,y) in T['描画'] else '   .' for a in A))
