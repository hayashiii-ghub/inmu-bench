# 動画・直す前(納品物)・直したあと(ver)を縦に並べる: tri.py 出力 セル幅 "秒:x0,y0,x1,y1" …（範囲を省くと全体）
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,w,*P=sys.argv[1:]; w=int(w); L=[]; H=0
for p in P:
    t,_,b=p.partition(':'); b=tuple(int(v) for v in (b or '0,0,1914,1076').split(',')); n=round(float(t)*30)+1; h=round(w*(b[3]-b[1])/(b[2]-b[0])); H=max(H,h)
    L.append([Image.open(S+q).convert('RGB').resize((1914,1076)).crop(b).resize((w,h),Image.LANCZOS) for q in (f'f30h/{n:04d}.jpg',f'frames/full_b_{t}.jpg',f'frames/full_a_{t}.jpg')])
o=Image.new('RGB',(len(L)*(w+4),3*(H+4)))
for i,c in enumerate(L):
    for k,m in enumerate(c): o.paste(m,(i*(w+4),k*(H+4)))
o.save(S+out,quality=93); print(o.size)
