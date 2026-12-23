# 最初の大写し(4.2〜6.0秒)のセンターの顔を頭の座標に広げて平均し、動画と描画の色の比を調べる: close1.py 出力 [コマ…]
import json, sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; out,mp,npy,norm=sys.argv[1:5]; D=json.load(open(S+'frames/'+mp)); FR=sys.argv[5:]; norm=norm=='norm'; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); enc=lambda a:(np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055)*255).clip(0,255).astype('uint8')
def img(f): return Image.open(f).convert('RGB').resize((1914,1076))
def blur(z,s):
    n=int(3*s)+1; k=np.exp(-np.arange(-n,n+1)**2/(2*s*s)); k/=k.sum(); f=lambda v:np.convolve(v,k,'same'); return np.apply_along_axis(f,0,np.apply_along_axis(f,1,z))
acc={k:[np.zeros((200,160,3)),np.zeros((200,160))] for k in 'vr'}
for n in FR:
    t=(int(n)-1)/30; P=np.array([p for p in D[n] if p[2]==12],float); x,y=P[:,0].astype(int),P[:,1].astype(int); X,Y,Z=P[:,3],P[:,4],P[:,5]
    a,b=img(S+f'f30h/{int(n):04d}.jpg'),img(S+f'frames/full_a_{t:.1f}.jpg'); la,lb=[np.log(np.asarray(i.convert('L').filter(ImageFilter.GaussianBlur(2)),float)+8) for i in (a,b)]
    w=(abs(X)<.052)&(Y>-.050)&(Y<.032)&(Z>.05); best=(-9,0,0); M=np.c_[np.ones(w.sum()),X[w]*10,Y[w]*10]; pr=lambda v:v-M@np.linalg.lstsq(M,v,rcond=None)[0]; T=pr(lb[y[w],x[w]])
    for dx in range(-30,31,2):
        for dy in range(-30,31,2):
            v=pr(la[np.clip(y[w]+dy,0,1075),np.clip(x[w]+dx,0,1913)]); c=v@T/np.sqrt((v@v)*(T@T))
            if c>best[0]: best=(c,dx,dy)
    c,dx,dy=best; print(n,'ずれ',(dx,dy),'一致',round(c,2))
    G=np.ones(3)
    if norm:
        c_=(abs(X)<.055)&(abs(X)>.012)&(Y>-.052)&(Y<-.012)|(abs(X)<.03)&(Y>.030)&(Y<.050); va,vb=[lin(np.asarray(i,float)/255)[np.clip(y[c_]+oy,0,1075),np.clip(x[c_]+ox,0,1913)] for i,ox,oy in ((a,dx,dy),(b,0,0))]; G=np.median(va,0)/np.median(vb,0); print('   肌の明るさの比(動画/描画)',np.round(G,2))
    for k,i,ox,oy in (('v',a,dx,dy),('r',b,0,0)):
        I=lin(np.asarray(i,float)/255)/(G if k=='v' else 1); ok=(x+ox>=0)&(x+ox<1914)&(y+oy>=0)&(y+oy<1076); u=np.clip(np.round(X*1000+80).astype(int),0,159)[ok]; r=np.clip(np.round(70-Y*1000).astype(int),0,199)[ok]; np.add.at(acc[k][0],(r,u),I[y[ok]+oy,x[ok]+ox]); np.add.at(acc[k][1],(r,u),1)
E_={}
for k in 'vr': n,w=acc[k]; w2=blur(w,.8); E_[k]=np.where((w2>.05)[...,None],np.stack([blur(n[...,c],.8) for c in range(3)],-1)/np.maximum(w2,1e-6)[...,None],np.nan)
np.save(S+'frames/'+npy+'',np.stack([E_['v'],E_['r']]))
R=np.log(np.stack([blur(np.nan_to_num(E_['v'][...,c]),2.5)/np.maximum(blur(np.nan_to_num(E_['r'][...,c]),2.5),1e-5) for c in range(3)],-1)); vis=np.where(np.isnan(E_['v'][...,:1]),0,np.clip(.5+R/2.4,0,1))
T=[Image.fromarray(enc(np.nan_to_num(E_['v']))),Image.fromarray(enc(np.nan_to_num(E_['r']))),Image.fromarray((vis*255).astype('uint8'))]; W=Image.new('RGB',(3*640+8,800))
for i,t in enumerate(T):
    t=t.resize((640,800),Image.BICUBIC); d=ImageDraw.Draw(t)
    for mm in range(-120,70,10): y=(70-mm)*4; d.line((0,y,10 if mm%50 else 24,y),fill='yellow'); (mm%50==0) and d.text((26,y-5),str(mm),fill='yellow')
    for mm in range(-70,80,10): x=(mm+80)*4; d.line((x,0,x,10 if mm%50 else 24),fill='yellow')
    W.paste(t,(i*644,0))
W.save(S+out,quality=93)
