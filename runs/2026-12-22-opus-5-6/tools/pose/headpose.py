# 動画の顔の目印 → 頭の向き（カメラから見た左右・上下・かしげ）と位置。自分の顔を各向きで描いた見本と照らして逆算する
import json,numpy as np
from collections import defaultdict
O=np.array(json.load(open('obs.json'))); K=['face','le','re','lb','rb','nose','ol']
def norm(f):
    P={k:np.array(f[k],float) for k in K}
    if any(len(P[k])==0 for k in K): return None
    a,c=P['le'].mean(0),P['re'].mean(0)
    if a[0]>c[0]: a,c=c,a
    d=np.linalg.norm(c-a); m=(a+c)/2; ux=(c-a)/d; uy=np.array([-ux[1],ux[0]])
    return m,d,np.arctan2(c[1]-a[1],c[0]-a[0]),np.concatenate([np.stack([(P[k]-m)@ux/d,-(P[k]-m)@uy/d],1)*64 for k in K])
W=np.concatenate([np.full(n,w) for n,w in ((17,.45),(6,.8),(6,.8),(6,.35),(6,.35),(8,1.6),(14,.25))]); W[4:13]=.12   # あごと口は表情で動くので軽く
W=np.repeat(W[:,None],2,1); W[17:29,1]*=.5; W[29:41,1]*=.6
T={}
for i in range(5):
    g=json.load(open(f'grid{i}.json')); Y,X=np.array(g['Y'],float),np.array(g['X'],float); A=np.full((len(Y),len(X),63,2),np.nan); R=np.full((len(Y),len(X)),np.nan); S=R.copy()
    for (y,x),f in zip(g['list'],g['f']):
        r=norm(f) if f else None
        if r is None: continue
        a,b=list(Y).index(y),list(X).index(x); A[a,b]=r[3]; R[a,b]=r[2]; S[a,b]=r[1]
    fy,fx=np.arange(-64,65,2.),np.arange(-30,31,2.); iy=np.clip(np.searchsorted(Y,fy,side='right')-1,0,len(Y)-2); ix=np.clip(np.searchsorted(X,fx,side='right')-1,0,len(X)-2); ty=(fy-Y[iy])/(Y[iy+1]-Y[iy]); tx=(fx-X[ix])/(X[ix+1]-X[ix])
    def up(A):
        s=(None,)*(A.ndim-2); u=lambda t,ax:t.reshape([-1 if k==ax else 1 for k in range(A.ndim)]); a=A[iy]*(1-u(ty,0))+A[iy+1]*u(ty,0); return a[:,ix]*(1-u(tx,1))+a[:,ix+1]*u(tx,1)
    T[i]=(fy,fx,up(A),up(R),up(S))
M={m['n']:m for m in json.load(open('model.json'))}
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
res=[]
for l in open('lm.jsonl'):
    j=json.loads(l); n=j['n']-124; b=((j['n']-1)/30-4.189)*133/60
    if not 0<=n<811 or b<-.05 or b>=60: continue
    for f in j['f']:
        r=norm(f)
        if r is None or r[1]<15: continue
        m,d,ang,v=r; mo=M.get(j['n'])
        if not mo: continue
        c=mo['cam']; t=np.tan(np.radians(c[5])/2); Rc=ry(np.radians(c[3]))@rx(np.radians(c[4])); best=None
        for i in range(5):
            w=Rc.T@(np.array(mo['p'][i]['HC'])-np.array(c[:3]))
            if w[2]>-.2: continue
            px=np.array([957+538*w[0]/-w[2]/t,538-538*w[1]/-w[2]/t]); de=.064*538/t/-w[2]; e=np.linalg.norm(px-m)/de+1.5*abs(np.log(d/de))
            if best is None or e<best[0]: best=(e,i)
        i=2 if b<4.05 else 1 if 8.04<=b<9.67 else 3 if 9.67<=b<11.51 else (2 if d>90 else None) if 27.84<=b<31.83 else best[1] if best and best[0]<3.2 else None
        if i is None: continue
        fy,fx,A,R,S=T[i]; E=(((A-v)*W)**2).sum((2,3)); E=np.where(np.isnan(E),1e9,E); a,c=np.unravel_index(E.argmin(),E.shape)
        def ref(e,k,s):
            if not 0<k<len(e)-1 or max(e[k-1],e[k+1])>1e8: return 0
            den=e[k-1]-2*e[k]+e[k+1]; return 0 if den<=0 else float(np.clip(.5*(e[k-1]-e[k+1])/den,-.5,.5))*s
        yaw=fy[a]+ref(E[:,c],a,2); pit=fx[c]+ref(E[a],c,2); rms=float(np.sqrt(E[a,c]/(W**2).sum())); t0=A[a,c]; il=np.array(f['il'],float); u=np.array([np.cos(ang),np.sin(ang)]); up=np.array([u[1],-u[0]]); g=il@up; o=v[49:63]; o0=t0[49:63]; mid=lambda q:(np.argmin(q[:,0]),np.argmax(q[:,0]))
        lt,rt=mid(o); l0,r0=mid(o0); eh=lambda q:(np.ptp(q[17:23,1])+np.ptp(q[23:29,1]))/2; br=lambda q:(q[29:35,1].mean()+q[35:41,1].mean())/2
        ex=dict(gap=round(float((g.max()-g.min())/d*64),1),w=round(float(np.ptp(o[:,0])/max(np.ptp(o0[:,0]),1)),2),top=round(float(o[:,1].max()-o0[:,1].max()),1),bot=round(float(o[:,1].min()-o0[:,1].min()),1),cor=round(float((o[lt,1]+o[rt,1])/2-(o0[l0,1]+o0[r0,1])/2),1),eye=round(float(eh(v)/max(eh(t0),1)),2),brow=round(float(br(v)-br(t0)),1),chin=round(float(v[:17,1].min()-t0[:17,1].min()),1))
        if d>90 and f.get('lp') and f.get('rp'):
            pu=[]
            for q,es in ((f['lp'][0],f['le']),(f['rp'][0],f['re'])):
                es=np.array(es,float); cc=(es[es[:,0].argmin()]+es[es[:,0].argmax()])/2; w=np.array(q)-cc; pu.append([w@u/d*64,w@up/d*64])
            pu=np.mean(pu,0); ex.update(px=round(float(pu[0]),2),py=round(float(pu[1]),2))
        res.append(dict(ex=ex,n=j['n'],b=round(b,3),i=i,yaw=round(yaw,1),pitch=round(pit,1),roll=round(float(np.degrees(ang-R[a,c])),1),x=round(float(m[0]),1),y=round(float(m[1]),1),d=round(float(d),1),rms=round(rms,2)))
json.dump(res,open('heads.json','w')); print(len(res)); 
for i in range(5):
    q=[r for r in res if r['i']==i]; print(i+1,len(q),'残り',np.round(np.percentile([r['rms'] for r in q],[10,50,90]),2))
