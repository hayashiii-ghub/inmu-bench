"""動画と描画を、同じコマで上下に並べる: mont.py 出力 幅 列数 描画のひな形 コマ… （ひな形の {i} は並び順）"""
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,W,C,tpl,*F=sys.argv[1:]; W=int(W); C=int(C); H=round(W*1076/1914); R=(len(F)+C-1)//C
o=Image.new('RGB',(C*(W+4),R*(2*H+6)))
for k,f in enumerate(F):
    x=k%C*(W+4); y=k//C*(2*H+6)
    for j,p in enumerate((f'f30h/{int(f):04d}.jpg',tpl.replace('{i}',f'{k:03d}'))): o.paste(Image.open(S+p).convert('RGB').resize((W,H),Image.LANCZOS),(x,y+j*(H+1)))
    ImageDraw.Draw(o).text((x+4,y+2),f,fill=(255,255,0))
o.save(S+out,quality=92); print(o.size)
