#!/bin/zsh
# 食堂の全員の顔を 上=描画 下=動画 で並べる（31.3秒と33.3秒）: hf.sh out.jpg
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; ./full.sh hf 31.3 33.3 || exit 1; /usr/bin/python3 - $1 <<'P'
import sys; from PIL import Image
R=[(0,940,(470,520),(466,515),75),(0,940,(705,500),(690,515),65),(0,940,(1185,500),(1185,500),65),(0,940,(1570,485),(1562,485),75),(0,940,(1815,240),(1812,250),90),(1,1000,(290,500),(290,500),80),(1,1000,(610,480),(630,480),65),(1,1000,(935,455),(938,460),65),(1,1000,(1250,480),(1240,480),65),(1,1000,(1715,480),(1710,480),75)]
W=384; s=Image.new('RGB',(5*W,4*W))
for i,(k,n,a,b,r) in enumerate(R):
    for j,(im,c) in enumerate(((f'../frames/full_hf_{k}.jpg',a),(f'../f30h/{n:04d}.jpg',b))):
        s.paste(Image.open(im).convert('RGB').crop((c[0]-r,c[1]-r,c[0]+r,c[1]+r)).resize((W,W),Image.LANCZOS),((i%5)*W,((i//5)*2+j)*W))
s.save(sys.argv[1],quality=92)
P
