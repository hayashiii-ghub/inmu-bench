# 料理人のえりの上端の輪 [前の高さ, 前の奥行き, 後ろの高さ, 後ろの奥行き, 横の半径] を、動画から読んだ縁の点に合わせる
import re,numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; H=open(S+'ver/hall.js').read(); i=H.index("{ face: 5,"); K=H[i:]; k=K.index('keys: ['); K=K[k:K.index('keys: [',k+5)]
exec(open(S+'bin/chefpose.py').read().split("def ear(v)")[0].split("D=np.pi/180")[1].join(["D=np.pi/180",""]))
C={}; b=None
for m in re.finditer(r'\[(\d{3,4}), \{([^}]*)\}\]',K):
    g=lambda q:re.search(r'\b'+q+r': \[([^\]]*)\]',m.group(2)); a=g('b'); b=[float(v) for v in a.group(1).split(',')] if a else b; C[int(m.group(1))]=([float(v) for v in g('c').group(1).split(',')],b)
V={958:[(1578,292),(1550,311),(1526,323),(1510,338)],964:[(1544.5,283.4),(1531,292),(1508,306.8),(1485.5,321),(1471.8,333)],1010:[(1570.5,251),(1546.7,252),(1522.9,267.6),(1499,286.7),(1475.2,307)],1015:[(1611.9,244.8),(1595.2,247.1),(1569,263.8),(1545,278),(1516.7,299.5)],1024:[(1677,239),(1650,248.7),(1625,266),(1600,282.5),(1580,297)]}
W=.92; TH=.070; Fr=list(V); t=np.linspace(0,np.pi,60)   # near = +x
def ring(n,q,du):
    (u,v,z),b=C[n]; c=px(n,u+du,v,z); a=np.arctan2(-c[0],dol(n)-c[2])/D; Q=R(b[0]+a,b[1],b[2]); CC=c-Q@np.array([0,.055,TH*W]); yf,zf,yb,zb,lift=q; ax=.060
    L=np.stack([ax*W*np.sin(t),(yf+yb)/2+(yf-yb)/2*np.cos(t)+lift*np.sin(t)**2,((zf+zb)/2+(zf-zb)/2*np.cos(t))*W],1); return pj(n,CC+L@Q.T)
def dist(P,q):
    A,B=P[:-1],P[1:]; d=B-A; s=np.clip(((q-A)*d).sum(1)/np.maximum((d*d).sum(1),1e-9),0,1); e=q-(A+d*s[:,None]); return e[np.argmin((e**2).sum(1))]
q0=np.array([.056,.058,.128,-.069,.0]); SD=np.array([.012,.012,.012,.012,.020])
def res(p):
    q=q0+p[:5]*SD; r=[]
    for j,n in enumerate(Fr):
        P=ring(n,q,p[5+j]*6); r+=[c/2 for v in V[n] for c in dist(P,np.array(v))]; r+=list((P[np.argmax(P[:,0])]-np.array(V[n][0]))/3)
    return np.concatenate([r,p[:5]*.5,p[5:]*.9])
p=np.zeros(5+len(Fr)); lam=1e-2; print('前',np.sqrt((res(p)[:-len(p)]**2).mean()).round(2))
for it in range(80):
    r=res(p); J=np.stack([(res(p+d)-r)/1e-4 for d in np.eye(len(p))*1e-4],1); A=J.T@J; st=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6),-J.T@r); q=p+st
    if (res(q)**2).sum()<(r**2).sum(): p=q; lam=max(lam/3,1e-6)
    else: lam*=4
    if lam>1e7: break
print('後',np.sqrt((res(p)[:-len(p)]**2).mean()).round(2),'輪',(q0+p[:5]*SD).round(4).tolist(),'左右のずらし',dict(zip(Fr,(p[5:]*6).round(1).tolist())))
for j,n in enumerate(Fr): P=ring(n,q0+p[:5]*SD,p[5+j]*6); print(n,[dist(P,np.array(v)).round(1).tolist() for v in V[n]],'右端',P[np.argmax(P[:,0])].round(1).tolist())
