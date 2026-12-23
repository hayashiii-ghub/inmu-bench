# 動画(上)と再現(下)の同じ場所を並べる: crop3.py 出力 接頭辞(a|b) 秒:x0,y0,x1,y1 …
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,v,*K=sys.argv[1:]; W=1920//len(K); I=Image.new('RGB',(1920,2*W+6))
for i,k in enumerate(K):
    t,b=k.split(':'); bx=tuple(map(int,b.split(','))); n=round(float(t)*30)+1; h=int(W*(bx[3]-bx[1])/(bx[2]-bx[0]))
    for j,f in enumerate((f'f30h/{n:04d}.jpg',f'frames/full_{v}_{t}.jpg')): I.paste(Image.open(S+f).convert('RGB').resize((1914,1076)).crop(bx).resize((W-3,h),3),(i*W,j*(min(h,W)+6)))
    H=h
I.crop((0,0,1920,min(2*H+6,2*W+6))).save(out,quality=94)
