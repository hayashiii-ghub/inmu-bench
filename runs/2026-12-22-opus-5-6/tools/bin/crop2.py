"""コマごとに範囲を変えて、上=動画 下=描画: crop2.py 出力 幅 列数 "コマ:中心u,v,半幅" …"""
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); it=sys.argv[4:]; rows=-(-len(it)//cols); o=Image.new('RGB',(cols*(w+4),rows*(2*w+8)))
for i,q in enumerate(it):
    f,c=q.split(':'); u,v,r=map(float,c.split(',')); b=tuple(map(round,(u-r,v-r,u+r,v+r))); x,y=(i%cols)*(w+4),(i//cols)*(2*w+8)
    for k,p in enumerate((f'f30h/{int(f):04d}.jpg',f'frames/mo_{f}.jpg')): o.paste(Image.open(S+p).convert('RGB').crop(b).resize((w,w),Image.LANCZOS),(x,y+k*w))
    ImageDraw.Draw(o).text((x+4,y+2),f,fill=(255,80,80))
o.save(S+out,quality=92); print(o.size)
