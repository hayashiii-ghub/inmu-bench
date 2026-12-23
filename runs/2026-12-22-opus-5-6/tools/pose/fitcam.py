# 決まった関節位置（joints.json）に合うカメラを、カットごとに解く。使い方: fitcam.py カット名...
import json,numpy as np,sys
sys.argv,want=[sys.argv[0]],sys.argv[1:]
JN=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra','nose','le','re','lea','rea']
SW=[1,0,3,2,5,4,7,6,9,8,11,10,12,14,13,16,15]
JT=np.array(json.load(open('joints.json')))      # コマ,人,関節,3
D={}
for l in open('all.jsonl'):
    j=json.loads(l); D[j['n']]=[np.array([p['d2'].get(k,[0,0,0]) for k in JN]) for p in j['p']]
Z=np.load('obs.npz',allow_pickle=True); OB=Z['obs']; OJ=list(Z['J']); OB=np.nan_to_num(OB[:,:,[OJ.index(k) for k in JN]])
SH={'A':(4.2,6.0,2),'B':(6.03,7.80,None),'C':(7.87,8.52,1),'D':(8.58,9.36,3),'E':(9.40,13.02,None),'F':(13.11,13.74,'F'),'G':(13.78,16.73,None),'H':(16.78,18.30,'H'),'I':(18.60,19.33,None),'J':(19.38,19.93,None),'K':(19.98,20.32,None),'M':(20.45,27.60,'M'),'N':(27.65,29.12,None),'O':(29.16,31.04,None),'P':(27.65,31.04,None)}
def data(s):
    a,b,who=SH[s]; ns=[n for n in range(124,935) if a-1e-3<=(n-1)/30<=b+1e-3]; O=np.zeros((len(ns),5,17,3))
    for k,n in enumerate(ns):
        if who is None or who=='M': O[k]=OB[n-124]
        if isinstance(who,int) or who=='H':
            g=[p for p in D[n] if (p[:,2]>.3).sum()>3]
            if g: O[k,2 if who=='H' else who]=max(g,key=lambda p:np.ptp(p[p[:,2]>.3][:,0])+np.ptp(p[p[:,2]>.3][:,1]))
        if who=='F':
            g=sorted([p for p in D[n] if (p[:,2]>.3).sum()>9],key=lambda p:p[0,0]+p[1,0])
            if len(g)>=2: O[k,0],O[k,1]=g[0],g[1]
        if s=='M' and n>=776:   # 寄り: 顔の横位置で D2, D3, D4 を割り当てる
            O[k]=0
            for p in D[n]:
                if p[12,2]>.3 or p[14,2]>.3:
                    x=p[12,0] if p[12,2]>.3 else p[14,0]; i=1 if x<330 else 3 if x>930 else 2; O[k,i]=p
        if s in 'OP' and n>=881:   # 倒立の静止: 左に D2、右に D4 だけが写る
            O[k]=0
            for p in D[n]:
                h=p[6:8]; 
                if h[:,2].min()>.3 and p[12,2]+p[13,2]>.3:
                    x=h[:,0].mean(); i=1 if 150<x<420 else 3 if 950<x<1180 else None
                    if i is not None and np.ptp(p[p[:,2]>.3][:,1])>330: O[k,i]=p
    for (i,j),q in HAND.get(s,{}).items():
        T=[v[0] for v in q]
        for k,n in enumerate(ns):
            t=(n-1)/30
            if T[0]-.02<=t<=T[-1]+.05: O[k,i,JN.index(j)]=[np.interp(t,T,[v[1] for v in q]),np.interp(t,T,[v[2] for v in q]),1]
    return np.array(ns),O
FP={'K':(1330,.12),'F':(1100,.2),'B':(1220,.03)}
NOSE3=[(25.83,628,291),(25.90,628,322),(25.97,636,337),(26.03,652,341),(26.10,648,341),(26.17,640,349),(26.23,570,516),(26.30,601,531),(26.37,725,551),(26.43,815,551),(26.50,884,562),(26.57,853,574),(26.63,815,570),(26.70,659,543),(26.77,601,543),(26.83,531,543),(26.90,454,465),(26.97,454,446),(27.03,477,427),(27.10,524,419),(27.17,562,434),(27.23,628,357),(27.27,628,357),(27.30,631,286),(27.37,580,250),(27.43,558,247),(27.50,543,233),(27.53,531,279),(27.60,531,291)]
HAND={'M':{(2,'nose'):NOSE3,(2,'lea'):[(t,x+118,y-18) for t,x,y in NOSE3],(2,'rea'):[(t,x-118,y-18) for t,x,y in NOSE3]},
'F':{(2,'lh'):[(13.13,1010,215),(13.27,1075,225),(13.43,1115,265),(13.60,1155,300)],(2,'rh'):[(13.13,900,215),(13.27,945,225),(13.43,985,265),(13.60,1020,300)],(2,'rk'):[(13.13,725,430),(13.27,770,440),(13.43,830,450),(13.60,870,455)],(2,'ra'):[(13.27,735,680),(13.43,770,690),(13.60,800,700)],(2,'ls'):[(13.60,1190,30)],(2,'rs'):[(13.60,960,30)]}}
SKY={'P':[(27.6,-8.4),(28.4,-8.6),(28.77,-9.2),(28.97,-10.1),(29.1,-10.8),(29.17,-11),(29.37,-11.7),(31.1,-11.8)],'O':[(29.1,-11),(29.37,-11.7),(31.1,-11.8)],'B':[(6.0,-9.7),(6.07,-9.6),(6.5,-8.8),(6.93,-4.2),(7.4,1.35),(7.7,3.6),(7.8,4.2)],'F':[(13.1,1),(13.6,4.2),(13.75,5.2)],'I':[(18.6,2.6),(19.35,1.7)],'M':[(25.4,0),(25.7,0),(25.83,-.9),(26.03,-.5),(26.17,-.5),(26.3,3.6),(26.5,3.1),(26.77,3.4),(26.97,3.6),(27.17,4),(27.3,2.2),(27.43,3.1),(27.6,3.1)]}   # 遠くの木立の高さから読んだ仰角
def cam(P,C,y,p,f):
    d=P-C[:,None,None]; cy,sy,cp,sp=np.cos(y),np.sin(y),np.cos(p),np.sin(p)
    x=d[...,0]*cy[:,None,None]-d[...,2]*sy[:,None,None]; z=d[...,0]*sy[:,None,None]+d[...,2]*cy[:,None,None]; h=d[...,1]
    Y=h*cp[:,None,None]+z*sp[:,None,None]; Zc=-h*sp[:,None,None]+z*cp[:,None,None]; dd=np.maximum(-Zc,.15)
    return np.stack([640+f*x/dd,360-f*Y/dd],-1),dd
def fit(s,W=None,init=None,iters=1500,f0=1200.,knots=None):
    ns,O=data(s); P=JT[ns-124]; w=np.where(O[...,2]>.25,O[...,2],0)*(W if W is not None else 1); uv=O[...,:2]
    n=len(ns); f=f0
    # 左右の入れ替わりを直す（投影の肩の並びと比べる）
    fr=np.sign(P[:,:,0,0]-P[:,:,1,0])
    for k in range(n):
        for i in range(5):
            dx=uv[k,i,0,0]-uv[k,i,1,0]
            if w[k,i,0]>0 and w[k,i,1]>0 and abs(dx)>10 and np.sign(dx)!=fr[k,i] and abs(P[k,i,0,0]-P[k,i,1,0])>.12: uv[k,i]=uv[k,i,SW]; w[k,i]=w[k,i,SW]
    C,y,p=[np.array(v,float) for v in (init if init else ([[0,1.3,3.5]]*n,[0.]*n,[-.05]*n))]
    if len(C)!=n: C=np.repeat(C[:1],n,0);y=np.repeat(y[:1],n);p=np.repeat(p[:1],n)
    th=np.concatenate([C.ravel(),y,p,[np.log(f)]]); un=lambda t:(t[:3*n].reshape(n,3),t[3*n:4*n],t[4*n:5*n],np.exp(t[-1]))
    lr=np.concatenate([np.full(3*n,.02),np.full(2*n,.003),[.004]]); m=np.zeros_like(th); v=np.zeros_like(th); sig=9.
    def res(t):
        C,y,p,f=un(t); q,dd=cam(P,C,y,p,f); return q,dd
    tt=(ns-1)/30; Q=SKY.get(s); sel=(tt>=Q[0][0]) if Q else None
    def sky(p): return np.where(sel,(p-np.radians(np.interp(tt,[q[0] for q in Q],[q[1] for q in Q])))*2/np.radians(.5)**2,0) if Q else 0
    for it in range(iters):
        C,y,p,f=un(th); q,dd=res(th); e=(q-uv)/sig; r2=(e**2).sum(-1); rob=w/(1+r2/9)**2; g=2*e*rob[...,None]/sig
        G=np.zeros_like(th)
        # 位置・向きの勾配は数値微分（パラメータごとに全コマまとめて）
        for a in range(5):
            h=1e-4; t2=th.copy(); (slice(a,3*n,3) if a<3 else slice(a*n,(a+1)*n)); sl=slice(a,3*n,3) if a<3 else slice(a*n,(a+1)*n); t2[sl]+=h; G[sl]=((res(t2)[0]-q)*g).sum((1,2,3))/h
        t2=th.copy(); t2[-1]+=1e-4; G[-1]=((res(t2)[0]-q)*g).sum()/1e-4+2*(th[-1]-np.log(FP.get(s,(1230,.01))[0]))/FP.get(s,(1230,.01))[1]**2*20
        def acc(x,sg):
            h=np.zeros_like(x)
            if len(x)>2: z=(x[2:]-2*x[1:-1]+x[:-2])*2/sg**2; h[2:]+=z; h[1:-1]-=2*z; h[:-2]+=z
            return h
        G[:3*n]+=acc(C,.012 if s in 'OKEMP' else .005).ravel(); G[3*n:4*n]+=acc(y,(.003 if s in 'OKM' else .0015)); G[4*n:5*n]+=sky(p)+acc(p,.003 if s in 'OKM' else .0015)
        m=.9*m+.1*G; v=.995*v+.005*G*G; k=min(1,(it+1)/40)*(1 if it<iters*.6 else .3 if it<iters*.85 else .1)
        th=th-lr*k*(m/(1-.9**(it+1)))/(np.sqrt(v/(1-.995**(it+1)))+1e-9)
    C,y,p,f=un(th); q,_=res(th); er=np.sqrt(((q-uv)**2).sum(-1)); ok=w>0
    print(f'{s}: コマ{n} f={f:.0f} 中央誤差={np.median(er[ok]):.1f}px  30px以内={np.mean(er[ok]<30):.2f}')
    print('  関節別', ' '.join(f'{JN[j]}:{np.median(er[:,:,j][ok[:,:,j]]):.0f}' for j in range(17) if ok[:,:,j].any()))
    for k in sorted({0,n//4,n//2,3*n//4,n-1}): print('   t=%.2f b=%.2f C=%s yaw=%.1f pit=%.1f'%((ns[k]-1)/30,((ns[k]-1)/30-4.189)*133/60,C[k].round(2),np.degrees(y[k]),np.degrees(p[k])))
    np.savez(f'cam_{s}.npz',n=ns,C=C,yaw=y,pit=p,f=f,uv=uv,w=w,proj=q)

# 手で置いた初期カメラ [(秒,[x,y,z],yaw度,pit度)...]
INIT={'E':[(9.4,[0,1.45,3.6],0,-6),(10.5,[0,1.45,2.9],0,-6),(11.8,[0,1.45,2.1],0,-6),(12.9,[-.05,1.45,1.75],0,-5)],
'B':[(6.03,[0,.62,2.7],0,-7),(6.9,[0,.95,2.4],0,-3),(7.8,[0,1.4,2.0],0,1)],
'F':[(13.11,[.29,.46,1.76],24,4),(13.74,[-.07,.48,1.65],13,9)],
'G':[(13.8,[.05,1.45,4.2],0,-6),(15.3,[.08,1.45,3.1],0,-7),(16.4,[.1,1.4,2.4],0,-7),(16.75,[.2,1.4,2.2],0,-6)],
'I':[(18.6,[0,.88,3.2],0,4),(19.35,[0,.95,3.6],0,2)],'J':[(19.4,[.05,1.45,4.1],0,-6)],'K':[(20.0,[.1,1.4,2.9],0,-7)],
'M':[(20.45,[0,1.45,4.4],0,-6),(22.2,[0,1.45,3.9],0,-6),(24.0,[0,1.5,2.6],0,-5),(25.4,[0,1.55,1.6],0,0),(25.8,[0,1.5,1.2],0,0),(25.9,[0,1.5,.95],0,-.5),(26.17,[0,1.5,.92],0,-.5),(26.3,[0,1.42,.95],0,3.5),(27.0,[0,1.42,.95],0,3.6),(27.6,[0,1.42,1.0],0,3)],
'N':[(27.67,[.02,1.43,3.85],0,-8),(29.0,[0,1.4,3.6],0,-8),(29.13,[0,1.36,3.2],0,-8)],
'P':[(27.65,[.02,1.5,4.17],1.2,-8.4),(28.7,[.05,1.52,4.1],0,-9),(28.97,[.05,1.5,3.75],0,-10),(29.17,[.05,1.52,2.95],0,-11),(29.37,[-.05,1.47,2.3],-1,-11.6),(29.6,[-.05,1.47,1.95],-.6,-11.6),(31.04,[-.05,1.47,1.92],-.5,-11.7)],
'O':[(29.16,[0,1.5,2.9],0,-9.5),(29.28,[0,1.35,2.4],0,-8),(29.5,[0,1.45,1.8],0,-11),(31.04,[0,1.45,1.75],0,-11)]}
if __name__=='__main__':
    for s in want:
        W=np.ones((1,5,17)); W[:,:,2:6]=.35; W[:,2]*=3 if s in 'BEFKM' else 1
        if s=='J' or s=='K': W[:,3]=0
        if s in 'NOP': W[:,2]=0
        k=INIT[s]; ns=[n for n in range(124,935) if SH[s][0]-1e-3<=(n-1)/30<=SH[s][1]+1e-3]; t=[(n-1)/30 for n in ns]; T=[q[0] for q in k]
        C=np.stack([np.interp(t,T,[q[1][a] for q in k]) for a in range(3)],-1); y=np.radians(np.interp(t,T,[q[2] for q in k])); p=np.radians(np.interp(t,T,[q[3] for q in k]))
        fit(s,W,init=(C,y,p),f0=1230.)
