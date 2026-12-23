# 5人共通の姿勢X・立ち位置M・カメラCを、2D関節の再投影誤差が最小になるように解く
import numpy as np,sys
z=np.load('obs.npz',allow_pickle=True); T,OBS,JN=z['T'],z['obs'],list(z['J'])
S=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra']; I={k:i for i,k in enumerate(S)}
RG={'B':(6.03,7.79),'E':(9.40,12.95),'G':(13.79,16.72),'I':(18.62,19.33),'J':(19.38,19.93),'K':(19.99,20.32),'M':(20.50,26.10),'N':(27.66,29.11),'O':(29.20,31.03)}
# 腕の奥行きの目安（前が+）。場面ごとの [開始, 終了, 肘z, 手首z]
ARMZ=[(0,9.40,-.05,-.12),(9.40,9.55,.05,.1),(9.58,12.80,.25,.48),(12.9,16.45,-.03,-.12),(18.5,20.40,.25,.48),(20.4,31.1,.03,.12)]
JUMP=[(9.40,9.58),(14.62,14.88),(16.36,16.74),(18.6,19.4),(22.08,22.30),(23.38,23.56),(12.8,13.0)]
def Ry(a): c,s=np.cos(a),np.sin(a); o=np.zeros_like(c); i=np.ones_like(c); return np.stack([np.stack([c,o,s],-1),np.stack([o,i,o],-1),np.stack([-s,o,c],-1)],-2)
def Rx(a): c,s=np.cos(a),np.sin(a); o=np.zeros_like(c); i=np.ones_like(c); return np.stack([np.stack([i,o,o],-1),np.stack([o,c,-s],-1),np.stack([o,s,c],-1)],-2)
def dRy(a): c,s=np.cos(a),np.sin(a); o=np.zeros_like(c); return np.stack([np.stack([-s,o,c],-1),np.stack([o,o,o],-1),np.stack([-c,o,-s],-1)],-2)
def dRx(a): c,s=np.cos(a),np.sin(a); o=np.zeros_like(c); return np.stack([np.stack([o,o,o],-1),np.stack([o,-s,-c],-1),np.stack([o,c,-s],-1)],-2)
BONE=[('ls','rs',.38),('lh','rh',.27),('ls','lel',.29),('rs','rel',.29),('lel','lw',.27),('rel','rw',.27),('lh','lk',.44),('rh','rk',.44),('lk','la',.42),('rk','ra',.42),('ls','lh',.473),('rs','rh',.473),('ls','rh',.574),('rs','lh',.574)]
Bi=np.array([(I[a],I[b]) for a,b,_ in BONE]); Bl=np.array([l for *_,l in BONE]); Bw=np.array([1]*10+[.5]*4,float)
REST=np.array([[.19,1.40,0],[-.19,1.40,0],[.24,1.12,0],[-.24,1.12,0],[.24,.86,.08],[-.24,.86,.08],[.135,.93,0],[-.135,.93,0],[.14,.5,.04],[-.14,.5,.04],[.14,.09,0],[-.14,.09,0]])
def solve(s,f0=1150.,fixf=False,iters=2500,back=None):
    a,b=RG[s]; m=(T>=a)&(T<=b); t=T[m]; n=len(t)
    o=np.stack([OBS[m][:,:,JN.index(k)] for k in S],2)      # n,5,12,3
    w=np.nan_to_num(o[...,2]); w=np.where(w>.2,w,0); uv=np.nan_to_num(o[...,:2])
    bk=np.array([(back is not None and back[0]<=q<=back[1]) for q in t]); PERM=[1,0,3,2,5,4,7,6,9,8,11,10]; ns=0
    for k in range(n):
        for i in range(5):
            dx=[uv[k,i,a_,0]-uv[k,i,b_,0] for a_,b_ in ((0,1),(6,7)) if w[k,i,a_]>0 and w[k,i,b_]>0]
            if dx and abs(sum(dx))>8 and (sum(dx)<0)!=bk[k]: uv[k,i]=uv[k,i,PERM]; w[k,i]=w[k,i,PERM]; ns+=1
    # 首の後ろで手を組む間は、腕の検出が乱れるので使わない
    hb=np.array([(q<9.40 or 13.0<=q<=16.42) for q in t]); w[hb]*=np.array([1,1,.0,.0,0,0,1,1,1,1,1,1])
    # 初期値: 大きさから奥行き
    f=f0; size=np.array([np.nanpercentile([np.nanmax(uv[k,i,:,1][w[k,i]>0])-np.nanmin(uv[k,i,:,1][w[k,i]>0]) if (w[k,i]>0).sum()>5 else np.nan for k in range(n)],80) for i in range(5)])
    dep=f*1.30/size; cx=np.array([np.nanmedian(np.where(w[:,i,6]>0,uv[:,i,6,0],np.nan)+np.where(w[:,i,7]>0,uv[:,i,7,0],np.nan))/2 for i in range(5)])
    MP=np.array([[-1.90,-2.36],[-.87,-1.40],[0,0],[.84,-1.40],[1.87,-2.30]]); M=MP.copy()   # 広い場面3つで一致した並び
    g=[i for i in (1,3,0,4) if np.isfinite(dep[i])]; z0=np.median([dep[i]+MP[i,1] for i in g]); xc=np.nanmedian([(cx[i]-640)/f*dep[i]-MP[i,0] for i in g])
    C=np.tile([-xc,1.35,z0],(n,1)).astype(float); yaw=np.zeros(n); pit=np.full(n,-.03); X=np.tile(REST,(n,1,1)); hs=np.ones(5); lf=np.log(f)
    faceback=np.array([(back is not None and back[0]<=q<=back[1]) for q in t])
    zE=np.zeros(n); zW=np.zeros(n)
    for q0,q1,e,wr in ARMZ:
        g=(t>=q0)&(t<=q1); zE[g]=e; zW[g]=wr
    if back is not None: zE[faceback]*=-1; zW[faceback]*=-1   # 後ろ向きのときは前後が逆
    jm=np.array([any(p<=q<=r for p,r in JUMP) for q in t])
    P={'X':X,'M':M,'C':C,'yaw':yaw,'pit':pit,'lf':np.array([lf]),'hs':hs}
    LR={'X':.012,'M':.02,'C':.02,'yaw':.002,'pit':.002,'lf':0. if fixf else .004,'hs':.002}
    mo={k:np.zeros_like(v) for k,v in P.items()}; ve={k:np.zeros_like(v) for k,v in P.items()}
    sig=7.
    for it in range(iters):
        X,M,C,yaw,pit,hs=(P[k] for k in ('X','M','C','yaw','pit','hs')); f=np.exp(P['lf'][0]); G={k:np.zeros_like(v) for k,v in P.items()}
        th=.8*np.arctan2(C[:,None,0]-M[None,:,0],C[:,None,2]-M[None,:,1])     # n,5
        R=Ry(th); RX=np.einsum('niab,njb->nija',R,X)
        W=RX*hs[None,:,None,None]; W=W+np.stack([M[:,0],np.zeros(5),M[:,1]],-1)[None,:,None]
        Dv=W-C[:,None,None]; A,Bm=Ry(yaw),Rx(pit)
        q1=np.einsum('nba,nijb->nija',A,Dv); q=np.einsum('nba,nijb->nija',Bm,q1)
        d=np.maximum(-q[...,2],.3); u=640+f*q[...,0]/d; v=360-f*q[...,1]/d
        e=np.stack([u-uv[...,0],v-uv[...,1]],-1)/sig; r2=(e**2).sum(-1); rob=1/(1+r2/9)**2    # Geman-McClure
        g=2*e*(w*rob)[...,None]/sig
        gq=np.stack([g[...,0]*f/d,-g[...,1]*f/d,g[...,0]*f*q[...,0]/d**2-g[...,1]*f*q[...,1]/d**2],-1)
        g1=np.einsum('nab,nijb->nija',Bm,gq); gW=np.einsum('nab,nijb->nija',A,g1)
        G['X']+=np.einsum('niba,nijb->nja',R,gW*hs[None,:,None,None]); G['M']+=gW.sum((0,2))[:,[0,2]]; G['C']-=gW.sum((1,2)); G['hs']+=(gW*RX).sum((0,2,3))
        G['yaw']+=(gq*np.einsum('nba,nijb->nija',Bm,np.einsum('nba,nijb->nija',dRy(yaw),Dv))).sum((1,2,3))
        G['pit']+=(gq*np.einsum('nba,nijb->nija',dRx(pit),q1)).sum((1,2,3))
        G['lf']+=((g[...,0]*(u-640)+g[...,1]*(v-360))).sum()
        loss=(w*r2/(1+r2/9)).sum()
        # 骨の長さ
        dd=X[:,Bi[:,0]]-X[:,Bi[:,1]]; L=np.linalg.norm(dd,axis=-1)+1e-9; k=Bw*(L-Bl)/.012**2*2; gg=(k/L)[...,None]*dd
        np.add.at(G['X'],(slice(None),Bi[:,0]),gg); np.add.at(G['X'],(slice(None),Bi[:,1]),-gg)
        # なめらかさ（加速度）
        def acc(x,sg):
            if len(x)<3: return np.zeros_like(x)
            q=(x[2:]-2*x[1:-1]+x[:-2])*2/sg**2; h=np.zeros_like(x); h[2:]+=q; h[1:-1]-=2*q; h[:-2]+=q; return h
        G['X']+=acc(X,.05); G['C']+=acc(C,.004); G['yaw']+=acc(yaw,.0015); G['pit']+=acc(pit,.0015)
        # 奥行きの目安
        def zp(j,tar,sg): G['X'][:,I[j],2]+=2*(X[:,I[j],2]-tar)/sg**2
        fw=np.where(faceback,-1,1)
        zp('lel',zE,.12);zp('rel',zE,.12);zp('lw',zW,.12);zp('rw',zW,.12)
        hipz=(X[:,I['lh'],2]+X[:,I['rh'],2])/2
        for h in ('lh','rh'): zp(h,0*fw,.08)
        for h in ('ls','rs'): zp(h,.03*fw,.10)
        for kn,an in (('lk','la'),('rk','ra')): zp(kn,.14*fw,.15); zp(an,0*fw,.15)
        # 足は床より下に行かない／低いほうの足は床
        ya=X[:,[I['la'],I['ra']],1]; lo=ya.argmin(1); G['X'][np.arange(n),[ [I['la'],I['ra']][z_] for z_ in lo],1]+=np.where(jm,0,1)*2*(ya.min(1)-.09)/.015**2
        for an in ('la','ra'): G['X'][:,I[an],1]+=np.where(X[:,I[an],1]<.09,2*(X[:,I[an],1]-.09)/.01**2,0)
        # 位置の基準: センターの立ち位置は原点、カメラは平均で正面
        G['M']+=2*(M-MP)/.08**2*10; G['lf']+=2*(np.log(f)-np.log(1270))/.05**2*20; G['yaw']+=2*yaw.mean()/n/.01**2*50; G['hs']+=2*(hs-1)/.03**2*3
        lr=min(1,(it+1)/50)*(1 if it<iters*.6 else .3 if it<iters*.85 else .1)
        for k in P:
            mo[k]=.9*mo[k]+.1*G[k]; ve[k]=.995*ve[k]+.005*G[k]**2
            P[k]=P[k]-LR[k]*lr*(mo[k]/(1-.9**(it+1)))/(np.sqrt(ve[k]/(1-.995**(it+1)))+1e-9)
    px=np.sqrt(r2)*sig; ok=(w>.3)&(rob>.3)
    print(f"{s}: swap={ns} n={n} f={f:.0f} fov={np.degrees(2*np.arctan(360/f)):.1f} med_err={np.median(px[ok]):.1f}px inlier={ok.sum()/max(1,(w>.3).sum()):.2f} bone_err={np.abs(L-Bl).mean()*1000:.0f}mm")
    print('  marks',P['M'].round(2).tolist(),'h',P['hs'].round(2).tolist()); 
    for q in (0,n//2,n-1): print('  cam t=%.2f'%t[q],P['C'][q].round(2),'yaw %.1f pit %.1f'%(np.degrees(P['yaw'][q]),np.degrees(P['pit'][q])))
    np.savez(f'sol_{s}.npz',t=t,f=f,uv=uv,w=w,proj=np.stack([u,v],-1),**{k:v_ for k,v_ in P.items()})
if __name__=='__main__':
    s=sys.argv[1]; solve(s,f0=float(sys.argv[2]) if len(sys.argv)>2 else 1150.,fixf=len(sys.argv)>3,back=(14.72,16.5) if s=='G' else None)
