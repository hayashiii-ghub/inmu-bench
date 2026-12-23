# pick.py 画像名 秒 "名前:x,y,r[,描画x,描画y]" … → 描画と動画の中央の色(sRGB)と、線形での倍率
import sys; from PIL import Image, ImageStat
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; n,t,*P=sys.argv[1:]
a=Image.open(S+f'frames/{n}.jpg').convert('RGB'); b=Image.open(S+f'f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB')
L=lambda c:((c/255+.055)/1.055)**2.4
for p in P:
    k,v=p.split(':'); v=[int(float(q)) for q in v.split(',')]; x,y,r=v[:3]; u,w=v[3:5] if len(v)>3 else (x,y)
    A=ImageStat.Stat(a.crop((u-r,w-r,u+r+1,w+r+1))).median; B=ImageStat.Stat(b.crop((x-r,y-r,x+r+1,y+r+1))).median
    print(f'{t:>6} {k:10s} 描画{A} 動画{B} ×{[round(L(q)/max(L(p),1e-4),2) for p,q in zip(A,B)]}')
