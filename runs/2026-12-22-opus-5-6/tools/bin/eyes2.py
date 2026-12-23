# 大写しの2人の目と口の拡大。左=動画、右=描画: eyes2.py [秒1 秒2]
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def c(src,b,k): return src.crop(b).resize((round((b[2]-b[0])*k),round((b[3]-b[1])*k)),Image.LANCZOS)
v=lambda t: Image.open(S+f'f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB').resize((1914,1076)); r=lambda t: Image.open(S+f'frames/full_a_{t}.jpg').convert('RGB').resize((1914,1076))
a,b=(sys.argv[1:]+['8.3','9.0'])[:2]; R=[(a,(750,370,1090,520),2.7),(b,(840,260,1260,450),2.2)]; M=[(a,(800,690,1010,850),2.15),(b,(930,600,1200,800),1.72)]
o=Image.new('RGB',(1866,1180)); y=0
for t,q,k in R: A,B=c(v(t),q,k),c(r(t),q,k); o.paste(A,(0,y)); o.paste(B,(936,y)); y+=A.height+4
x=0
for t,q,k in M:
    A,B=c(v(t),q,k),c(r(t),q,k); o.paste(A,(x,y)); o.paste(B,(x+A.width+2,y)); x+=A.width*2+8
o.crop((0,0,1866,y+346)).save(S+'frames/z.jpg',quality=93)
