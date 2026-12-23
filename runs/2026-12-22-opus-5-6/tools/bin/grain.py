import numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for t,box,k in (('14.2',(700,70,1200,220),'空'),('20.1',(300,40,700,90),'空'),('14.2',(700,960,1100,1050),'床'),('20.1',(1100,950,1500,1050),'床'),('27.2',(300,60,900,300),'空'),('33.6',(560,470,640,520),'壁'),('5.0',(860,300,960,360),'顔')):
    n=round(float(t)*30)+1; r=[]
    for f in (f'f30h/{n:04d}.jpg',f'frames/full_a_{t}.jpg'):
        p=Image.open(S+f).convert('L').resize((1914,1076)).crop(box); a=np.asarray(p,float); b=np.asarray(p.filter(ImageFilter.GaussianBlur(1.2)),float); r.append((a-b)[3:-3,3:-3].std())
    print(t,k,'動画',round(r[0],2),'描画',round(r[1],2))
