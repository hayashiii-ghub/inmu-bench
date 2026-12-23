"""同じ範囲を、上=動画 下=描画 で並べる: strip2.py 出力 "x0,y0,x1,y1" 幅 列数 コマ…"""
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,b,w,cols=sys.argv[1],tuple(map(int,sys.argv[2].split(','))),int(sys.argv[3]),int(sys.argv[4]); fr=sys.argv[5:]; h=round(w*(b[3]-b[1])/(b[2]-b[0])); rows=-(-len(fr)//cols); o=Image.new('RGB',(cols*(w+4),rows*(2*h+8)))
for i,f in enumerate(fr):
    x,y=(i%cols)*(w+4),(i//cols)*(2*h+8)
    for k,p in enumerate((f'f30h/{int(f):04d}.jpg',f'frames/mo_{f}.jpg')): o.paste(Image.open(S+p).convert('RGB').crop(b).resize((w,h),Image.LANCZOS),(x,y+k*h))
    ImageDraw.Draw(o).text((x+4,y+2),f,fill=(255,80,80))
o.save(S+out,quality=92); print(o.size)
