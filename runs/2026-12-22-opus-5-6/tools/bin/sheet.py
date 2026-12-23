# 納品用の比較画像（上=動画 下=再現）を作る
from PIL import Image, ImageDraw, ImageFont
S='/private/tmp/claude-501/s/787324840394/scratchpad/frames/'; T='5.0 7.7 8.3 9.0 11.5 14.2 17.9 20.2 25.4 27.2 31.9 33.6'.split(); W,H=640,360; G=8; L=30
ft=ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc',18); C=Image.new('RGB',(W*3+G*4,(2*H+L+G)*4+G),(24,24,26)); d=ImageDraw.Draw(C)
for i,t in enumerate(T):
    x=G+(i%3)*(W+G); y=G+(i//3)*(2*H+L+G); n=round(float(t)*30)+1
    d.text((x+2,y+3),f'{t}秒   上: 元の動画   下: コードで描いた再現',font=ft,fill=(225,225,225))
    C.paste(Image.open(S+f'../f30h/{n:04d}.jpg').convert('RGB').resize((W,H),3),(x,y+L)); C.paste(Image.open(S+f'full_b_{t}.jpg').convert('RGB').resize((W,H),3),(x,y+L+H))
C.save(S+'比較_動画と再現.jpg',quality=92); print(C.size)
