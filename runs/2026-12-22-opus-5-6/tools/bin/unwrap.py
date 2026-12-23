# 食堂の顔を頭の座標に広げて、コマをまたいで平均する。上=動画 下=描画（1目盛り=1mm）。目印の型で各コマの位置ずれを探す: unwrap.py 出力 人:コマ,コマ… …
import json,sys,numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; L=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); D=json.load(open(S+'frames/map.json')); V=json.load(open(S+'frames/face5.json')); g=lambda x,w:np.exp(-(x/w)**2)
o,*A=sys.argv[1:]; tiles=[]; rep={}
for arg in A:
    i,f=arg.split(':'); i=int(i)-1; P=V[i]; acc={k:[np.zeros((190,150,3)),np.zeros((190,150))] for k in 'vr'}
    for n in f.split(','):
        G=[p for p in D[n] if p[2]==10+i and p[5]>.0]; x,y,X,Y=[np.array([p[k] for p in G]) for k in (0,1,3,4)]; q=np.abs(X); b=(P['brow0']+P['brow1'])/2
        im=Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB').resize((1914,1076)); vid=L(np.asarray(im,float)/255); ren=L(np.asarray(Image.open(S+f'frames/strip/n{n}.jpg').convert('RGB'),float)/255)
        lum=np.log(np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1)),float)+6); w=((q<.056)&(Y>-.085)&(Y<.040)); T=-(1.*g(np.hypot((q-.030)*.28,Y-b),.0050)+1.1*g(np.hypot((q-.032)*.34,Y),.0050)+.5*g(np.hypot((q-.009)*.8,Y-P['noseY']-.001),.0045)+.7*g(np.hypot(q*.22,Y-P['mouthY']),.0045))
        M=np.c_[np.ones(w.sum()),Y[w]*10,X[w]*10,Y[w]**2*100,X[w]**2*100,X[w]*Y[w]*100]; pr=lambda v:v-M@np.linalg.lstsq(M,v,rcond=None)[0]; t=pr(T[w]); best=(-9,0,0)
        for dx in range(-14,15):
            for dy in range(-14,15):
                v=pr(lum[np.clip(y[w]+dy,0,1075),np.clip(x[w]+dx,0,1913)]); c=float(v@t/np.sqrt((v@v)*(t@t)+1e-9))-.0006*np.hypot(dx,dy)
                if c>best[0]: best=(c,dx,dy)
        c,dx,dy=best; rep.setdefault(i+1,[]).append((int(n),dx,dy,round(c,2)))
        for k,src,ax,ay in (('v',vid,dx,dy),('r',ren,0,0)):
            u=np.clip(np.round(X*1000+75).astype(int),0,149); r=np.clip(np.round(60-Y*1000).astype(int),0,189); col=src[np.clip(y+ay,0,1075),np.clip(x+ax,0,1913)]
            for du in (-1,0,1):
                for dr in (-1,0,1): wt=1/(1+3*(du*du+dr*dr)); np.add.at(acc[k][0],(np.clip(r+dr,0,189),np.clip(u+du,0,149)),col*wt); np.add.at(acc[k][1],(np.clip(r+dr,0,189),np.clip(u+du,0,149)),wt)
    def E(k):
        n,w=acc[k]; kr=np.exp(-np.arange(-3,4)**2/(2*.9**2)); kr/=kr.sum(); bl=lambda z:np.apply_along_axis(lambda v:np.convolve(v,kr,'same'),0,np.apply_along_axis(lambda v:np.convolve(v,kr,'same'),1,z)); w2=bl(w); return np.where((w2>.02)[...,None],np.stack([bl(n[...,c]) for c in range(3)],-1)/np.maximum(w2,1e-6)[...,None],0)
    enc=lambda a:(np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055)*255).clip(0,255).astype('uint8'); tiles.append([Image.fromarray(enc(E(k))).resize((310,393),Image.BICUBIC) for k in 'vr']); np.save(S+f'frames/unwrap_{i+1}.npy',np.stack([E('v'),E('r')]))
Z=max(1,min(3,1880/(313*len(tiles)))); tiles=[[x.resize((int(310*Z),int(393*Z)),Image.BICUBIC) for x in t] for t in tiles]; from PIL import ImageDraw
W=Image.new('RGB',(int(313*Z)*len(tiles),int(396*Z)*2)); [W.paste(t[j],(k*int(313*Z),j*int(396*Z))) for k,t in enumerate(tiles) for j in (0,1)]; d=ImageDraw.Draw(W)
for k in range(len(tiles)):
    for j in (0,1):
        for mm in range(-120,60,10): yy=int(((60-mm)*393/190)*Z)+j*int(396*Z); d.line((k*int(313*Z),yy,k*int(313*Z)+(14 if mm%50 else 30),yy),fill='yellow')
W.save(S+o,quality=94)
for k,v in rep.items(): print('人',k,v)
