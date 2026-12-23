# 動画と骨格の差を m で表にする: diff.py 拍0 拍1 [人...]   （先に node dumpc.js）
import json,sys,numpy as np
b0,b1=float(sys.argv[1]),float(sys.argv[2]); who=[int(x) for x in sys.argv[3:]] or [0,1,2,3,4]
JN=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra','nose','le','re','lea','rea']; I={k:i for i,k in enumerate(JN)}
J=np.array(json.load(open('joints.json'))); S=json.load(open('shots.json')); Z=np.load('obs.npz',allow_pickle=True); OJ=list(Z['J']); O=np.nan_to_num(Z['obs'][:,:,[OJ.index(k) for k in JN]])
print('  拍    手首(外,上)動画/骨格        ひじ(外,上)動画/骨格       腰の高さ 動/骨    足幅 動/骨   ひざ幅 動/骨  頭の高さ(腰から) 動/骨')
for n in range(124,935):
    b=((n-1)/30-4.189)*133/60
    if not b0<=b<=b1: continue
    c=S[n-124]; C=np.array(c[:3]); y,p,f=np.radians(c[3]),np.radians(c[4]),360/np.tan(np.radians(c[5])/2)
    q=J[n-124]-C; x=q[...,0]*np.cos(y)-q[...,2]*np.sin(y); z=q[...,0]*np.sin(y)+q[...,2]*np.cos(y); Y=q[...,1]*np.cos(p)+z*np.sin(p); dd=np.maximum(q[...,1]*np.sin(p)-z*np.cos(p),.1); M=np.stack([640+f*x/dd,360-f*Y/dd],-1)
    R={k:[] for k in 'wx wy ex ey hip foot knee head'.split()}
    for i in who:
        o=O[n-124,i]; ok=o[:,2]>.35; k=dd[i,[0,1]].mean()/f
        if not ok[[0,1]].all(): continue
        so,sm=o[[0,1],:2].mean(0),M[i,[0,1]].mean(0); sg=np.sign(M[i,0,0]-M[i,1,0])
        for a,(l,r) in (('w',(4,5)),('e',(2,3))):
            for j,g in ((l,1),(r,-1)):
                if ok[j]: R[a+'x'].append((g*sg*(o[j,0]-so[0])*k,g*sg*(M[i,j,0]-sm[0])*k)); R[a+'y'].append(((so[1]-o[j,1])*k,(sm[1]-M[i,j,1])*k))
        if ok[[6,7,10,11]].all(): R['hip'].append(((o[[10,11],1].mean()-o[[6,7],1].mean())*k,(M[i,[10,11],1].mean()-M[i,[6,7],1].mean())*k)); R['foot'].append((sg*(o[10,0]-o[11,0])*k,sg*(M[i,10,0]-M[i,11,0])*k))
        if ok[[8,9]].all(): R['knee'].append((sg*(o[8,0]-o[9,0])*k,sg*(M[i,8,0]-M[i,9,0])*k))
        if ok[[6,7]].all(): R['head'].append(((o[[6,7],1].mean()-so[1])*k,(M[i,[6,7],1].mean()-sm[1])*k))
    m={k:(np.median(np.array(v),0) if v else (np.nan,np.nan)) for k,v in R.items()}
    print(f'{b:6.2f}  '+'   '.join(f"{m[a+'x'][0]:5.2f},{m[a+'y'][0]:5.2f} / {m[a+'x'][1]:5.2f},{m[a+'y'][1]:5.2f}" for a in 'we')+'   '+'   '.join(f'{m[a][0]:5.2f} /{m[a][1]:5.2f}' for a in ('hip','foot','knee','head')))
