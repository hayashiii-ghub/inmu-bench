# 料理人の顔を目盛りつきで大きく並べる（左=動画 右=描画）。目盛りは画面の画素
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; n=int(sys.argv[2]); x0,y0,x1,y1=map(int,sys.argv[3].split(',')); k=float(sys.argv[4]) if len(sys.argv)>4 else 5; T=[]
for f in (S+f'f30h/{n:04d}.jpg',S+f'frames/strip/n{n}.jpg'):
    im=Image.open(f).convert('RGB').resize((1914,1076)).crop((x0,y0,x1,y1)); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range(x0-x0%10+10,x1,10): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,255,0) if x%50==0 else (110,110,60),width=1); (x%50==0) and d.text(((x-x0)*k+2,2),str(x),fill=(255,255,0))
    for y in range(y0-y0%10+10,y1,10): d.line([(0,(y-y0)*k),(im.width,(y-y0)*k)],fill=(255,255,0) if y%50==0 else (110,110,60),width=1); (y%50==0) and d.text((2,(y-y0)*k+2),str(y),fill=(255,255,0))
    T.append(im)
W=Image.new('RGB',(T[0].width*2+6,T[0].height)); W.paste(T[0],(0,0)); W.paste(T[1],(T[0].width+6,0)); W.save(S+sys.argv[1],quality=90)
