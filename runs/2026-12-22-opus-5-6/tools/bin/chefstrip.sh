#!/bin/zsh
# 料理人だけを、振り向く途中もふくめて並べる: chefstrip.sh 出力
cd /private/tmp/claude-501/s/787324840394/scratchpad; N=(940 968 974 978 981 984 988 994 1000 1004 1008 1012 1027 958); (SZ=1914x1076 shot/fr.sh $N) >/dev/null
uv run -q --with pillow python -I - $1 <<'P'
import sys; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; B={940:(1640,60),958:(1380,20),968:(1230,40),974:(1160,60),978:(1130,60),981:(1150,60),984:(1160,60),988:(1160,60),994:(1170,60),1000:(1190,40),1004:(1210,20),1008:(1250,0),1012:(1300,0),1027:(1400,0)}; T=[]
for n,(x,y) in B.items():
    x=min(x,1914-274); T.append([Image.open(f).convert('RGB').resize((1914,1076)).crop((x,y,x+274,y+400)) for f in (S+f'f30h/{n:04d}.jpg',S+f'frames/strip/n{n}.jpg')])
W=Image.new('RGB',(276*7,802*2+4))
for k,(a,b) in enumerate(T): c,r=k%7,k//7; W.paste(a,(c*276,r*804)); W.paste(b,(c*276,r*804+401))
W.save(S+sys.argv[1],quality=90)
P
