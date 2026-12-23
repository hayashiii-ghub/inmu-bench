# 大写しの2人: 動画と描画の肌の色の比(線形)を、頭の座標のゆるやかな面に当てはめる
import json,sys,numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; L=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
res={}
for i,t in ((1,8.3),(3,9.0)):
    d=json.load(open(S+f'frames/solo_grid_{i}.json')); P=d['P']; sd=d['side']; A=L(np.asarray(Image.open(S+f'f30h/{round(t*30)+1:04d}.jpg').convert('RGB').resize((1914,1076)),float)/255); B=L(np.asarray(Image.open(S+f'frames/full_a_{t}.jpg').convert('RGB').resize((1914,1076)),float)/255); R=[]
    for x,y,X,Y,Z in d['G']:
        q=abs(X); s=X*sd
        if Y>.052 or Z<.012 or q>.068: continue                                             # 髪・耳のまわり
        if q<.062 and .004<Y+.0*q<.032: continue                                            # まゆ
        if .010<q<.053 and -.010<Y<.012: continue                                           # 目
        if q<.036 and P['mouthY']-.016<Y<P['noseY']+.004: continue                           # くちびる・口ひげ・鼻の下
        if Y<P['chinY']+.004: continue
        a=np.median(A[y-6:y+7,x-6:x+7].reshape(-1,3),0); b=np.median(B[y-6:y+7,x-6:x+7].reshape(-1,3),0)
        if a.min()<.004 or b.min()<.004 or b[0]<b[2]: continue
        R.append([Y*10,s*10,*np.log(a/b)])
    R=np.array(R); Y,s=R[:,0],R[:,1]; M=np.c_[np.ones(len(R)),Y,s,Y*Y,Y*s,s*s]; W=np.ones(len(R))
    for _ in range(12):
        C=np.linalg.solve((M*W[:,None]).T@M+np.diag([0,.2,.2,.6,.6,.6]),(M*W[:,None]).T@R[:,2:]); e=np.abs(R[:,2:]-M@C).mean(1); W=1/(1+(e/.18)**2)
    print('人',i+1,'点',len(R),'前の比(中央)',np.exp(np.median(R[:,2:],0)).round(2),'ずれ 前',np.abs(R[:,2:]).mean().round(3),'後',np.abs(R[:,2:]-M@C).mean().round(3)); res[i]=C
    for n,c in zip('1 Y s YY Ys ss'.split(),C): print('  ',n,c.round(3).tolist())
json.dump({k:v.tolist() for k,v in res.items()},open(S+'frames/solo_tone.json','w'))
