"""動画と描画を丸ごと上下に並べる: pairs.py 出力 幅 コマ… （横に並べる。上=動画、下=描画）"""
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
out,w=sys.argv[1],int(sys.argv[2]); fr=sys.argv[3:]; h=round(w*1076/1914)
im=Image.new('RGB',(w*len(fr),h*2+4))
for i,n in enumerate(fr):
    for j,f in enumerate((f'f30h/{int(n):04d}.jpg',f'frames/mo_{n}.jpg')):
        im.paste(Image.open(S+f).convert('RGB').resize((w,h),Image.LANCZOS),(i*w,j*(h+4)))
    ImageDraw.Draw(im).text((i*w+6,4),n,fill=(255,255,0))
im.save(out,quality=90); print(im.size)
