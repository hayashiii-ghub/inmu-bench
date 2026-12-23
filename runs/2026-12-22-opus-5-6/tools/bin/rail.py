"""横顔のカットの手すりと街の高さを、行ごとの平均の明るさから読む"""
import sys, numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for a in sys.argv[1:]:
    f,x0,x1=a.split(':')[0],*map(int,a.split(':')[1].split(',')); im=np.asarray(Image.open(S+(f'f30h/{int(f):04d}.jpg' if f.isdigit() else f)).convert('RGB')).astype(float)[:,x0:x1]; r=im.mean(1); g=r.mean(1)
    print(f, ' '.join(f'{y}:{int(r[y:y+20,0].mean())},{int(r[y:y+20,1].mean())},{int(r[y:y+20,2].mean())}' for y in range(240,1060,40)))
    d=np.convolve(g,np.ones(9)/9,'same'); dd=d[8:]-d[:-8]; top=[y+4 for y in range(200,1050) if dd[y]==dd[max(0,y-25):y+26].max() and dd[y]>5]; bot=[y+4 for y in range(200,1050) if dd[y]==dd[max(0,y-25):y+26].min() and dd[y]<-5]; print('   明るくなる縁',top,' 暗くなる縁',bot)
