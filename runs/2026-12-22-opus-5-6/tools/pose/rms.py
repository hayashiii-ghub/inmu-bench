# 区間ごとの差の大きさ（cm、二乗平均）と、いちばん合う時間のずれ（拍、＋は骨格が早い）
import json,numpy as np
JN=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra','nose','le','re','lea','rea']
J=np.array(json.load(open('joints.json'))); S=json.load(open('shots.json')); Z=np.load('obs.npz',allow_pickle=True); OJ=list(Z['J']); O=np.nan_to_num(Z['obs'][:,:,[OJ.index(k) for k in JN]])
N=len(J); B=((np.arange(124,124+N)-1)/30-4.189)*133/60; keys=['wx','wy','ex','ey','hip','foot','knee','head']
def feats(M,ok,k,sg):
    sc=M[[0,1]].mean(0); v={}
    v['wx']=[(g*sg*(M[j,0]-sc[0])*k if ok[j] else np.nan) for j,g in((4,1),(5,-1))]; v['wy']=[((sc[1]-M[j,1])*k if ok[j] else np.nan) for j in(4,5)]
    v['ex']=[(g*sg*(M[j,0]-sc[0])*k if ok[j] else np.nan) for j,g in((2,1),(3,-1))]; v['ey']=[((sc[1]-M[j,1])*k if ok[j] else np.nan) for j in(2,3)]
    a=ok[[6,7,10,11]].all(); v['hip']=[(M[[10,11],1].mean()-M[[6,7],1].mean())*k if a else np.nan]; v['foot']=[sg*(M[10,0]-M[11,0])*k if a else np.nan]
    v['knee']=[sg*(M[8,0]-M[9,0])*k if ok[[8,9]].all() else np.nan]; v['head']=[(M[[6,7],1].mean()-sc[1])*k if ok[[6,7]].all() else np.nan]; return np.concatenate([v[q] for q in keys])
IDX=np.concatenate([[i]*(2 if q in('wx','wy','ex','ey') else 1) for i,q in enumerate(keys)])
FO=np.full((N,5,len(IDX)),np.nan); FM=FO.copy()
for n in range(N):
    c=S[n]; y,p,f=np.radians(c[3]),np.radians(c[4]),360/np.tan(np.radians(c[5])/2); q=J[n]-np.array(c[:3]); x=q[...,0]*np.cos(y)-q[...,2]*np.sin(y); z=q[...,0]*np.sin(y)+q[...,2]*np.cos(y); Y=q[...,1]*np.cos(p)+z*np.sin(p); dd=np.maximum(q[...,1]*np.sin(p)-z*np.cos(p),.1); M=np.stack([640+f*x/dd,360-f*Y/dd],-1)
    for i in range(5):
        ok=O[n,i,:,2]>.35
        if not ok[[0,1]].all() or (i==3 and 33.4<B[n]<35.8) or (i==2 and B[n]>51.9): continue
        k=dd[i,[0,1]].mean()/f; sg=np.sign(M[i,0,0]-M[i,1,0]); FO[n,i]=feats(O[n,i,:,:2],ok,k,sg); FM[n,i]=feats(M[i],ok,k,sg)
sec=[(0,4,'ゆれる'),(4,8,'交差キック'),(11.5,19.3,'親指スクワット'),(19.3,22.7,'ウェーブ'),(22.7,24,'回転'),(24,27,'うしろ向き'),(27,27.8,'蹴り入り'),(32,33.6,'行進'),(33.6,35.7,'決め'),(35.8,39.6,'横ステップ1'),(39.6,43.5,'傾く1'),(43.5,47.5,'横ステップ2'),(47.5,51,'傾く2'),(51,52,'払う'),(52,60,'見守る')]
print('区間             '+' '.join(f'{k:>5}' for k in keys)+'   ずれ')
for a,b,nm in sec:
    m=(B>=a)&(B<b); d=np.clip(FM[m]-FO[m],-.4,.4); r=[np.sqrt(np.nanmean(d[...,IDX==i]**2))*100 if np.isfinite(d[...,IDX==i]).any() else np.nan for i in range(8)]
    best=[]
    for s in range(-7,8):
        idx=np.where(m)[0]; j=np.clip(idx+s,0,N-1); e=np.clip(FM[j]-FO[idx],-.4,.4)[...,IDX<7]; best.append((np.sqrt(np.nanmean(e**2))*100,s*133/1800))
    q=min(best); print(f'{a:5.1f}-{b:4.1f} {nm:<8}'+' '.join(f'{v:5.1f}' for v in r)+f'   {-q[1]:+.2f}拍で {q[0]:.1f}（今 {best[7][0]:.1f}）')
