# 動画と描画(KEEP した番号)の同じ範囲を左右に並べて拡大: duo.py 出力 コマ:描画jpg:x0,y0,x1,y1 … 片側の幅
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*a,w=sys.argv[1:]; w=int(w); rows=[]
for s in a:
    n,p,b=s.split(':'); b=tuple(map(int,b.split(','))); h=round(w*(b[3]-b[1])/(b[2]-b[0])); r=Image.new('RGB',(w*2+6,h))
    r.paste(Image.open(S+'f30h/%04d.jpg'%int(n)).convert('RGB').resize((1914,1076)).crop(b).resize((w,h),Image.LANCZOS),(0,0)); r.paste(Image.open(S+p).convert('RGB').resize((1914,1076)).crop(b).resize((w,h),Image.LANCZOS),(w+6,0)); rows.append(r)
o=Image.new('RGB',(w*2+6,sum(r.height for r in rows)+6*len(rows))); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+6
o.save(S+out,quality=92); print(o.size)
