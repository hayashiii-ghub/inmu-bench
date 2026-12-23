"""横顔のカットの肌の色を、顔の上の多数の点で動画に合わせる補正の式にする: colfit.py コマ:描画jpg …
頭の座標は shot/facefit.mjs の光線で求める。目・まゆ・口・鼻の穴・耳・髪は除く。結果は 自然対数の補正 = [1,y,z,y²,yz,z²]·係数 (y,z は 0.1m 単位)"""
import sys, os, subprocess, math, json, shutil
import numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; A=[a.split(':') for a in sys.argv[1:]]
box={534:(660,200,1240,1040),541:(680,0,1290,600),548:(740,150,1290,900),520:(760,150,1330,1030),527:(720,0,1310,560),513:(840,0,1400,520)}
P={int(n):[(x,y) for x in range(box[int(n)][0],box[int(n)][2],34) for y in range(box[int(n)][1]+6,box[int(n)][3],34)] for n,_ in A}
sh=S+'shot/'; shutil.copy(sh+'facefit.json',sh+'facefit_keep.json')
env=dict(os.environ,START='1',IT='0',APP=S+'verold/',RAYS=' '.join(f'{n}:'+';'.join(f'{x},{y}' for x,y in p) for n,p in P.items()))
out=subprocess.run(['node','facefit.mjs'],cwd=sh,env=env,capture_output=True,text=True).stdout; shutil.copy(sh+'facefit_keep.json',sh+'facefit.json')
H={}
for l in out.splitlines():
    t=l.split()
    if len(t)>=8 and t[1]=='角度' and t[5]=='座標': H.setdefault(int(t[0]),[]).append((float(t[6]),float(t[7]),float(t[8]),len(t)>9))
lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
J=json.load(open(sh+'facefit.json')); gap={int(e[0]):e[1]*1000 for e in J['expr']}; rows=[]
for n,p in A:
    n=int(n); a=np.asarray(Image.open(S+f'f30h/{n:04d}.jpg').convert('RGB').resize((1914,1076)),float)/255; b=np.asarray(Image.open(S+p).convert('RGB').resize((1914,1076)),float)/255
    for (x,y),(X,Y,Z,miss) in zip(P[n],H[n]):
        ax=abs(X); ang=math.degrees(math.atan2(ax,Z)); hair=np.interp(ang,[0,18,28,34,41,50,53,60,66],[69.5,69.5,62.5,47.5,33,25.5,6,-13.5,6])
        if miss or X>30 or Z<28 or Y>hair-9 or (ax-32)**2/24**2+Y**2/11**2<1 or (9<Y<31 and 8<ax<58) or (ax<36 and -62-20-gap[n]*1.25<Y<-52) or (ax<24 and -50<Y<-36) or Y<-118: continue
        q=lambda m:np.median(lin(m[y-4:y+5,x-4:x+5].reshape(-1,3)),0)
        v,w=q(a),q(b)
        if min(v.min(),w.min())<.01 or v[0]>.62: continue
        rows.append((n,x,y,X,Y,Z,*np.log(v/w)))
R=np.array(rows); y,z=R[:,4]/100,R[:,5]/100; B=np.stack([np.ones_like(y),y,z,y*y,y*z,z*z],1); D=R[:,6:]; W=np.ones(len(R))
for _ in range(20):
    C=np.linalg.solve((B*W[:,None]).T@B+np.diag([0,.02,.02,.3,.3,.3]),(B*W[:,None]).T@D); e=np.abs(D-B@C).max(1); W=1/(1+(e/.18)**2)
K=(np.array(json.load(open(sh+'tint.json'))) if os.path.exists(sh+'tint.json') else 0)+float(os.environ.get('GAIN','1'))*C; None if os.environ.get('DRY') else json.dump(K.tolist(),open(sh+'tint.json','w'))
print('点',len(R),' 補正前のずれ(中央の比) ',np.exp(np.median(D,0)).round(2),' 残り(標準偏差)',(D-B@C).std(0).round(3)); print('vec3 K[6] =',', '.join('vec3('+', '.join(f'{v:.3f}' for v in r)+')' for r in C))
for n in sorted(set(R[:,0])): m=R[:,0]==n; print(int(n),'比の中央',np.exp(np.median(D[m],0)).round(2),' 式のあと',np.exp(np.median((D-B@C)[m],0)).round(2))
if os.environ.get('MAP'):
    E=D-B@C; an=np.degrees(np.arctan2(abs(R[:,3]),R[:,5])); lum=E.mean(1)
    print('残りの比(明るさ)。横=顔の角度, 縦=高さmm'); print('      '+' '.join('%5d'%a for a in range(5,80,10)))
    for y0 in range(50,-120,-10): print('%5d '%y0+' '.join(('%5.2f'%np.exp(np.median(lum[m])) if (m:=(an>=a)&(an<a+10)&(abs(R[:,4]-y0)<5)&(R[:,3]<0)).sum()>1 else '    .') for a in range(0,75,10)))
if os.environ.get('LIST'): [print(int(r[0]),int(r[1]),int(r[2]),r[3:6].round(0),np.exp(r[6:]).round(2)) for r in R]
