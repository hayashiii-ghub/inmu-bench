# 通しの一覧: both.py 出力 列数 秒…  (各組: 上=動画, 下=納品物)
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,c,*T=sys.argv[1:]; c=int(c); w=1880//c; h=round(w*1076/1914); r=(len(T)+c-1)//c; W=Image.new('RGB',(w*c,(2*h+6)*r)); d=ImageDraw.Draw(W)
for k,t in enumerate(T):
    x,y=k%c*w,k//c*(2*h+6)
    for j,f in enumerate((f'f30h/{round(float(t)*30)+1:04d}.jpg',f'frames/full_b_{t}.jpg')): W.paste(Image.open(S+f).convert('RGB').resize((w-3,h-1),Image.LANCZOS),(x,y+j*h))
    d.text((x+w-34,y+3),t,fill='red')
W.save(S+out,quality=92)
