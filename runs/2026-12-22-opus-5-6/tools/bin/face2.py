# 顔の拡大を 左=描画 右=動画 で並べ、10画素ごとの目盛りを付ける: face2.py 出力 "画像名:コマ:中心u,v,半分の幅[,動画の中心u,v]" …
import sys; from PIL import Image, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,*a=sys.argv[1:]; W=470; rows=[]
for s in a:
    f,n,b=s.split(':'); b=[float(q) for q in b.split(',')]; h=b[2]; c=[b[:2], b[3:5] if len(b)>3 else b[:2]]; row=Image.new('RGB',(W*2+4,W))
    for i,p in enumerate((f'frames/{f}.jpg',f'f30h/{int(n):04d}.jpg')):
        x0,y0=c[i][0]-h,c[i][1]-h; k=W/(2*h); im=Image.open(S+p).convert('RGB').crop((round(x0),round(y0),round(x0+2*h),round(y0+2*h))).resize((W,W),Image.LANCZOS); d=ImageDraw.Draw(im); x0,y0=round(x0),round(y0)
        for x in range(-(-x0//10)*10,int(x0+2*h),10): d.line([((x-x0)*k,0),((x-x0)*k,5 if x%50 else 14)],fill=(255,255,0)); x%50==0 and d.text(((x-x0)*k+2,2),str(x),fill=(255,80,80))
        for y in range(-(-y0//10)*10,int(y0+2*h),10): d.line([(0,(y-y0)*k),(5 if y%50 else 14,(y-y0)*k)],fill=(255,255,0)); y%50==0 and d.text((2,(y-y0)*k+1),str(y),fill=(255,80,80))
        row.paste(im,(i*(W+4),0))
    rows.append(row)
N=2; o=Image.new('RGB',((W*2+12)*N,(W+6)*((len(rows)+N-1)//N)))
for i,r in enumerate(rows): o.paste(r,((i%N)*(W*2+12),(i//N)*(W+6)))
o.save(S+out,quality=93)
