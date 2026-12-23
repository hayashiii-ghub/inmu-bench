# うなじの髪の外がわの線を行ごとに読む: nape.py コマ:描画jpg:y0:y1 … → 表示と shot/nape.json {コマ:{v:[[x,y]],r:[[x,y]]}}
import sys,json; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; R={}
def rows(p,y0,y1):
    im=Image.open(S+p).convert('L').resize((1914,1076)).filter(ImageFilter.GaussianBlur(2)); px=im.load(); o=[]
    for y in range(y0,y1,15):
        x=next((x for x in range(200,900) if px[x,y]<62),None)
        if x: 
            e=x
            while e<900 and px[e,y]<62: e+=1
            o.append([x,y,e])
    return o
for s in sys.argv[1:]:
    n,p,a,b=s.split(':'); v=rows('f30h/%04d.jpg'%int(n),int(a),int(b)); r=rows(p,int(a),int(b)); R[n]={'v':v,'r':r}; r={y:(x,e) for x,y,e in r}
    print(n,'  '.join(f'{y}:{x}-{e}|{r[y][0]}-{r[y][1]}' if y in r else f'{y}:{x}-{e}|なし' for x,y,e in v))
json.dump(R,open(S+'shot/nape.json','w'))
