# 食堂の顔と首: 動画と描画の色の比(線形)を、頭の座標のゆるやかな面に当てはめる。halltone.py [前の係数.json] → frames/hall_tone.json
import json,sys,numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; L=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); D=json.load(open(S+'frames/map.json')); res={}; F={i:[] for i in range(6)}; N={i:[] for i in range(6)}
for n,G in D.items():
    A=L(np.asarray(Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB').resize((1914,1076)),float)/255); B=L(np.asarray(Image.open(S+f'frames/strip/n{n}.jpg').convert('RGB'),float)/255); ID={(x,y):k for x,y,k,*_ in G}
    for x,y,k,X,Y,Z in G:
        i=k%10; q=abs(X)
        if any(ID.get((x+dx,y+dy))!=k for dx,dy in ((6,0),(-6,0),(0,6),(0,-6))): continue        # 輪かくのきわ
        if k<20:
            if Y>.045 or Z<.005 or q>.066: continue
            if q<.056 and .006<Y<.032: continue
            if .012<q<.050 and -.012<Y<.012: continue
            if q<.036 and -.092<Y<-.050: continue
            if i==4 and Y<-.050: continue                                                       # 口のまわりのたれ
        r=3; a=np.median(A[y-r:y+r+1,x-r:x+r+1].reshape(-1,3),0); b=np.median(B[y-r:y+r+1,x-r:x+r+1].reshape(-1,3),0)
        if a.min()<.002 or b.min()<.002: continue
        (F if k<20 else N)[i].append([int(n),Y*10,X*10,*np.log(a/b)] if k<20 else [int(n),X,Y,*np.log(a/b)])
for i in range(6):
    R=np.array(F[i]); 
    if len(R)<50: print('人',i+1,'点が足りない',len(R)); continue
    fr,Y,s=R[:,0],R[:,1],R[:,2]; M=np.c_[np.ones(len(R)),Y,s,Y*Y,Y*s,s*s]; W=np.ones(len(R)); reg=np.diag([0,.4,.4,1.2,1.2,1.2])*len(R)/400
    for _ in range(14):
        C=np.linalg.solve((M*W[:,None]).T@M+reg,(M*W[:,None]).T@R[:,3:]); e=np.abs(R[:,3:]-M@C).mean(1); W=1/(1+(e/.22)**2)
    print(f'人{i+1} 点{len(R)} 比の中央',np.exp(np.median(R[:,3:],0)).round(2),'ずれ 前',np.abs(R[:,3:]).mean().round(3),'後',np.abs(R[:,3:]-M@C).mean().round(3),'コマごとの比',{int(n):float(np.exp(np.median(R[fr==n][:,4]))) .__round__(2) for n in np.unique(fr) if (fr==n).sum()>15})
    for t,c in zip('1 y x yy yx xx'.split(),C): print('  ',t,c.round(3).tolist())
    res[i]=C.round(3).tolist(); 
    if N[i]: Q=np.array(N[i]); print('   首 点',len(Q),'比',np.exp(np.median(Q[:,3:],0)).round(2)); res[f'n{i}']=np.exp(np.median(Q[:,3:],0)).round(3).tolist()
json.dump(res,open(S+'frames/hall_tone.json','w'))
