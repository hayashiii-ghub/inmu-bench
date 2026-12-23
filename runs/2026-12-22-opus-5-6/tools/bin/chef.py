# 料理人の大写し比較（上=動画 下=描画）
import sys,json; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; D=json.load(open(S+'frames/map.json')); T=[]
for n in sys.argv[2:]:
    P=[p for p in D[n] if p[2]==15]; cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P); r=max(max(p[0] for p in P)-min(p[0] for p in P),max(p[1] for p in P)-min(p[1] for p in P))*.72; b=(int(cx-r),int(cy-r*.95),int(cx+r),int(cy+r*1.05))
    a=Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB').resize((1914,1076)).crop(b).resize((620,620),Image.LANCZOS); c=Image.open(S+f'frames/strip/n{n}.jpg').convert('RGB').crop(b).resize((620,620),Image.LANCZOS); T.append((a,c))
W=Image.new('RGB',(622*len(T),1242)); [ (W.paste(a,(k*622,0)),W.paste(c,(k*622,622))) for k,(a,c) in enumerate(T)]; W.save(S+sys.argv[1],quality=92)
