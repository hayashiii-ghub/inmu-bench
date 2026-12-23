# 測った頭の向き・位置・表情を、なめらかにして間引き、take.js の表にする: bake.py [書き出し先]
import json,sys,numpy as np
from headcmp import q2m,rx,ry,rz,SC,EY,KD,M,H,r
from resid import m2q,half
CUT=[0,4.05,8.04,9.67,11.51,19.57,21.19,27.84,31.83,33.61,35.75,51.93,60]; THR=[2.7,2.7,2.9,2.9,3.2]
def pchip(ks,vs,x):
    n=len(ks); h=np.diff(ks); d=np.diff(vs,axis=0)/h[:,None]; t=np.zeros_like(vs)
    if n==2: t[:]=d[0]
    else:
        t[0]=d[0]; t[-1]=d[-1]; a,b=d[:-1],d[1:]; h0,h1=h[:-1,None],h[1:,None]; ok=a*b>0
        with np.errstate(divide='ignore',invalid='ignore'): t[1:-1]=np.where(ok,3*(h0+h1)/((2*h1+h0)/np.where(ok,a,1)+(h1+2*h0)/np.where(ok,b,1)),0)
    i=np.clip(np.searchsorted(ks,x,side='right')-1,0,n-2); hh=h[i][:,None]; u=np.clip((x-ks[i])/h[i],0,1)[:,None]; u2,u3=u*u,u*u*u
    return (2*u3-3*u2+1)*vs[i]+(u3-2*u2+u)*hh*t[i]+(3*u2-2*u3)*vs[i+1]+(u3-u2)*hh*t[i+1]
def thin(x,v,tol):
    K=[0,len(x)-1]
    while True:
        ks=np.array(sorted(K)); e=(np.abs(pchip(x[ks],v[ks],x)-v)/tol).max(1); e[ks]=0; j=int(e.argmax())
        if e[j]<=1: return ks
        K.append(j)
def smooth(b,v,ok,sig,med=2):
    """飛び値を捨て、正規分布の重みでならす。ok のないコマは近くの値で埋める"""
    n=len(b); idx=np.where(ok)[0]; w=v[idx].copy()
    if med:
        for k in range(len(idx)):
            q=v[idx[max(0,k-med):k+med+1]]; m=np.median(q,0); mad=np.median(np.abs(q-m),0)+1e-6; w[k]=np.where(np.abs(v[idx[k]]-m)>3.5*mad+.6,m,v[idx[k]])
    f=np.arange(n)[:,None]; g=np.exp(-.5*((f-idx[None])/np.asarray(sig)[idx][None])**2)+1e-30*np.exp(-np.abs(f-idx[None])*.3); g/=g.sum(1,keepdims=True); return g@w
fr=np.array([m['n'] for m in json.load(open('model.json'))]); bs=((fr-1)/30-4.189)*133/60; by={(h['n'],h['i']):h for h in H}; cmpd={(o['n'],o['i']):o for o in json.load(open('headcmp.json'))}
# 笑顔の場面は点の動きだけでは読めないので、コマを見て決めた。[秒, 表情]
MANUAL=[(13.3,19.5,[(10.2,[18,14,3,3,1,0,0,0,16,8,60]),(10.3,[24,20,5,3,1,0,0,0,25,14,88]),(10.6,[33,20,6,3,2,0,0,0,35,16,96]),(10.8,[17,16,4,4,1,0,0,0,15,16,80]),(10.94,[3,4,1,0,0,0,0,0,2,14,40]),(11.05,[0,-2,-1,0,0,0,0,0,0,12,25]),(11.15,[12,12,3,2,1,0,0,0,12,14,60]),(11.3,[37,22,6,3,2,0,0,0,38,14,100]),(11.6,[37,22,6,3,2,0,0,0,38,14,100]),(11.9,[37,20,6,3,1,0,0,0,38,16,100]),(12.02,[24,14,4,5,1,0,0,0,22,20,85]),(12.1,[15,8,3,5,1,0,0,0,0,26,45]),(12.3,[15,-22,1,5,1,0,0,0,0,16,20]),(12.5,[17,22,5,5,1,0,0,0,1,18,55]),(12.7,[13,-18,1,5,1,0,0,0,0,16,20]),(12.97,[16,-8,1,4,1,0,0,0,10,10,20])]),
  (33.0,34.6,[(19.2,[28,16,5,3,1,0,0,0,28,12,88]),(19.32,[29,18,5,3,1,0,0,0,29,12,92]),(19.6,[14,12,3,4,1,0,0,0,0,18,50]),(19.75,[12,4,2,3,1,0,0,0,5,12,45])])]
SKEW=lambda b: 8 if 27.84<=b<31.83 else 0   # 横顔のカットだけ、口とあごを寄せる
heads,face=[],[None]*5
for i in range(5):
    rows=[]
    for s,e in zip(CUT[:-1],CUT[1:]):
        ix=[k for k in range(len(fr)) if s<=bs[k]<e-1e-6]; b=bs[ix]; n=len(ix); prof=s==27.84; close=s in (0,8.04,9.67,27.84); ok=np.zeros(n,bool); eu=np.zeros((n,3)); d=np.full(n,30.)
        for k,j in enumerate(ix):
            h=by.get((int(fr[j]),i)); o=cmpd.get((int(fr[j]),i))
            if h and h['rms']<(6.6 if prof else THR[i]) and not (i==2 and s==51.93) and not (i==3 and s==33.61): ok[k]=1; eu[k]=o['meas']; d[k]=h['d']; eu[k][1]-=4.5*min(1,max(0,(h['d']-70)/40)) if i==2 and s!=27.84 else 0; eu[k]+=np.array([-5.3,-10,.8]) if (i==1 and s==8.04) else np.array([3.8,-6.5,3.9]) if (i==3 and s==9.67) else 0   # 大写しでは耳の位置から測ると 4.5 度上を向いている
        if ok.sum()<4 and not (i==2 and s==4.05): rows+=[[s+.001]+[0]*8,[e-.001]+[0]*8]; continue
        sig=np.clip(70/d,1.1,2.6)*(1.6 if prof else 1); E=smooth(b,eu,ok,sig); near=np.array([np.abs(np.where(ok)[0]-k).min() for k in range(n)]); on=np.clip(1-(near-3)/4,0,1)
        P=np.zeros((n,3)); far=np.zeros((n,1)); Zs=None
        for turn in (0,1):   # 1回目で奥行きの差を集めてならし、2回目で位置のずれを出す
            for k,j in enumerate(ix):
                if not ok[k]: continue
                h=by[(int(fr[j]),i)]; m=M[int(fr[j])]; c=m['cam']; p=m['p'][i]; y,x,z=r(E[k]); R=ry(y)@rx(x)@rz(z); hh=q2m(half(np.array(p['qC']),m2q(R))); eye=np.array(p['N'])+hh@np.array([0,.085,.012])+R@np.array([0,.115,.012])+R@np.array([0,EY[i],.0872*SC[i]])
                Rc=ry(r(c[3]))@rx(r(c[4])); v=Rc.T@(eye-np.array(c[:3])); t=np.tan(r(c[5])/2); z=-v[2]
                if turn==0: far[k]=0 if prof else np.clip(.064*SC[i]*KD[i]*np.cos(r(E[k][0]-c[3] if s in (8.04,9.67) else h['yaw']))/(h['d']/538*t)-z,-.4,.4); continue
                zz=z+Zs[k]; w=np.array([(h['x']-957)/538*t*zz,-(h['y']-538)/538*t*zz,-zz]); P[k]=Rc@(w-v)*1000
            if turn==0: Zs=smooth(b,far,ok,np.clip(700/d,2,13))[:,0]
        P=smooth(b,np.clip(P,-420,420),ok,np.clip(60/d,1.,2.2)*(1.4 if prof else 1)); P*=on[:,None]
        if i==2 and prof: Q=np.array(json.load(open('side.json'))); w=pchip(Q[:,0],Q[:,1:],np.clip(b,Q[0,0],Q[-1,0])); E,P,on=w[:,:3],w[:,3:],np.ones(n)   # 横顔のカットは目で読んだ点から(fitside.py)
        if i==2 and s==4.05: P[:,1]+=np.interp(b,[4.05,4.24,4.9,5.34,5.8,6.23,6.9,7.34,7.6],[8,8,35,62,35,23,36,40,0])   # 顔が画面の外。ベルトと目の高さを画像から読んだ
        if close or (s==35.75): f=np.ones(n) if close else np.clip((b-46)/1.2,0,1)
        else: f=np.zeros(n)
        T=np.column_stack([on*100,E,P[:,0]*(1-f),P[:,1],P[:,0]*f,P[:,2]]); big=np.median(d[ok])>70; ks=thin(b,T,np.array([12]+[1.3 if big else 2.6]*3+([4]*2 if big else [11]*2)+[4 if big else 11,8 if big else 25])); bb=b.copy(); bb[0]=s+.001; bb[-1]=e-.001
        rows+=[[round(float(bb[k]),3)]+np.round(T[k]).astype(int).tolist() for k in ks]
    heads.append(rows); print(i+1,'頭のキー',len(rows),end='  ')
# 表情: センターだけ。縦の長さは、横を向くと縮む両目の間で割ってあるので戻す
rows=[]
for s,e in zip(CUT[:-1],CUT[1:]):
    ix=[k for k in range(len(fr)) if s<=bs[k]<e-1e-6]; b=bs[ix]; n=len(ix); ok=np.zeros(n,bool); V=np.zeros((n,11)); d=np.full(n,30.)
    for k,j in enumerate(ix):
        h=by.get((int(fr[j]),2))
        if not h or h['rms']>(6.6 if s==27.84 else 5.5) or s==51.93: continue
        x=h['ex']; c=max(.45,np.cos(r(h['yaw']))); ok[k]=1; d[k]=h['d']; gap=max(0,x['gap']-1.3*min(1,max(0,1-(x['gap']-1.6)/4))+max(0,.86-x['w'])*14*(x['gap']>3))*c; V[k]=[gap,(x['w']-1)*100,x['cor']*c,x['top']*c,x['brow']*c,0,x.get('gx',0),x.get('gy',0),max(0,-x['chin']*c*2.5) if h['d']>90 else -1,(1-x['eye'])*100 if h['d']>90 else 0,0]
    if ok.sum()<4 and not (i==2 and s==4.05): rows+=[[s+.001]+[0]*11,[e-.001]+[0]*11]; continue
    if s==27.84:
        hand={505:[5,-30,0,0,0,0,0,0,3,10,0],506:[8,-32,-1,0,0,0,0,0,5,10,0],508:[10,-34,-2,0,0,0,0,0,7,10,0],512:[10,-34,-2,0,0,0,0,0,8,15,0],515:[7,-32,-1,0,0,0,0,0,5,20,0],518:[20,12,1,1,1,0,0,0,15,35,25],521:[30,30,2,2,1,0,0,0,23,50,65],524:[26,34,4,3,1,0,0,0,19,45,80],527:[19,38,5,3,1,0,0,0,14,35,90],530:[9,40,5,3,1,0,0,0,6,45,95],533:[24,34,4,3,1,0,0,0,18,28,85],536:[0,14,2,0,0,0,0,0,0,40,50],539:[13,36,5,3,1,0,0,0,9,38,90],542:[17,32,4,3,1,0,0,0,12,38,85],545:[7,24,4,1,1,0,0,0,4,40,70],548:[0,14,3,0,0,0,0,0,0,45,55],552:[0,12,3,0,0,0,0,0,0,40,55]}
        q=[[((k-1)/30-4.189)*133/60,*v] for k,v in hand.items()]; rows+=[[round(x,3)]+v for x,*v in [[s+.001,*q[0][1:]],*q,[e-.001,*q[-1][1:]]]]; continue
    big=np.median(d[ok])>70; J=V[:,8]>=0; V[:,8]=np.maximum(V[:,8],0); W=smooth(b,V,ok,np.full(n,.42 if s==0 else .75 if big else 1.0),0 if s==0 else 1)
    if s==27.84: W[:,1]*=.35; W[:,2]=np.clip(W[:,2],-9,4); W[:,8]=np.minimum(W[:,8],38)
    W[:,0]=np.clip(W[:,0],0,40); W[:,1]=np.clip(W[:,1],-34,16); W[:,2]=np.clip(W[:,2],-11,5); W[:,3]=np.clip(W[:,3],-6,6); W[:,2]=np.clip(W[:,2]-.11*np.maximum(W[:,0]-3,0),-11,5); W[:,8]=np.where(J,np.clip(W[:,8],0,30),W[:,0]*.55/75*100-1); W[:,8]=np.maximum(W[:,8],0); W[:,4]=np.clip(W[:,4],-3,5); W[:,9]=np.where(np.abs(W[:,9])<9,0,np.clip(W[:,9],-35,100))
    if s==0: g=np.clip((W[:,1]+10)/10,0,1); W[:,2]+=1.5*g; W[:,10]=np.maximum(W[:,10],35*g)   # 最初の大写し: 「お」の形以外は、口角が上がった笑顔で歌う
    if s not in (0,27.84):   # 引きの場面: 横へ広く開いた口は笑い（上の歯が見え、口角とほおが上がる）。目はまぶしさで細い
        lau=np.clip((W[:,0]-8)/8,0,1)*np.clip((W[:,1]+3)/8,0,1)
        for c,v in ((2,5),(3,3)): W[:,c]=W[:,c]*(1-lau)+v*lau
        W[:,10]=np.maximum(W[:,10],88*lau); W[:,9]=np.where(d>90,np.maximum(W[:,9],14),30-14*lau)
    ks=thin(b,W,np.array([1.4,5,1.4,1.3,1.2,20,14,14,3.2,14,20])*(.6 if s==0 else 1 if big else 1.35)); bb=b.copy(); bb[0]=s+.001; bb[-1]=e-.001; rows+=[[round(float(bb[k]),3)]+np.round(W[k]).astype(int).tolist() for k in ks]
rows=[k for k in rows if not any(a<k[0]<z for a,z,_ in MANUAL)]+[[round((t-4.189)*133/60,3)]+v for *_,m in MANUAL for t,v in m]; rows.sort(key=lambda k:k[0]); rows=[k+[0]*(12-len(k))+[SKEW(k[0])] for k in rows]; face[2]=rows; print('\n表情のキー',len(rows))
js=lambda t:'['+','.join('['+','.join(str(v).replace('0.','.',1) if isinstance(v,float) and 0<v<1 else (str(int(v)) if v==int(v) else str(v)) for v in k)+']' for k in t)+']'
out="""// 動画のコマごとに顔の目印の点から測った表（自動で書き出したもの）。時間は拍、角度は度、長さは mm。
// head: 5人分の [拍, 効き%, 左右, 上下, かしげ, 腰の横ずれ, 腰の縦ずれ, 立ち位置x, 立ち位置z]。効き 0 は顔が見えず、振り付けの向きのまま
// face: センターの [拍, 口の開き, 幅の増減%, 口角の上下, 上くちびるの上下, まゆの上下, まゆを寄せる%, 視線x%, 視線y%, あごの角度(rad)%, まぶた%, 笑い%, 口とあごの寄せ]
(typeof window === 'undefined' ? globalThis : window).TAKE = {
  head: [
"""+',\n'.join('    '+js(t) for t in heads)+"],\n  face: [null, null,\n    "+js(face[2])+",\n    null, null],\n};\nif (typeof module !== 'undefined') module.exports = globalThis.TAKE;\n"
p=sys.argv[1] if len(sys.argv)>1 else '/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/take.js'; open(p,'w').write(out); print(len(out),'bytes')
