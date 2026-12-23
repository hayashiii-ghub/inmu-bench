# 横顔のカット: カメラの近さ(遠近の強さ)を変えて、目で読んだ点との残りを比べる
import json,numpy as np,sys
sys.path.insert(0,'.')
r=np.radians
def R(y,x,z):
    cy,sy,cx,sx,cz,sz=np.cos(r(y)),np.sin(r(y)),np.cos(r(x)),np.sin(r(x)),np.cos(r(z)),np.sin(r(z))
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
P={'trag':[-73,-14,2],'lobe':[-72,-44,-2],'eR':[-32,0,86],'eL':[32,0,86],'tip':[0,-37,115],'ala':[-19,-42,95],'mR':[-36,-64,80],'mL':[36,-64,80]}
cheek=np.array([[30,-32,84],[38,-32,81],[45,-32,77],[50,-32,71],[55,-32,64],[60,-32,55]],float)
# 533コマ(1914px換算)。表示 966/800
s=800/966; o=lambda x,y:[500+(x-966)*s,276+(y-966)*s]
obs={'trag':o(1120,1262),'lobe':o(1110,1420),'eR':o(1618,1216),'eL':o(1803,1215),'tip':o(1806,1390),'ala':o(1650,1410),'mR':o(1565,1580),'mL':o(1790,1545),'cheek':o(1862,1385)}
w={'cheek':1,'mR':.7,'mL':.7,'lobe':.7}
def proj(v,f,dist):
    A=R(*v[:3]); t=np.array([v[3],v[4],-dist])
    q=lambda p:A@np.array(p,float)+t
    pr=lambda p:(lambda c:np.array([957+f*c[0]/-c[2],538-f*c[1]/-c[2]]))(q(p))
    out={k:pr(p) for k,p in P.items()}; c=np.array([pr(p) for p in cheek]); out['cheek']=c[c[:,0].argmax()]
    return out
def res(v,dist,fix=None):
    f=v[5]*1000; o_=proj(v,f,dist); e=[]
    for k in obs:
        d=(o_[k]-np.array(obs[k]))*w.get(k,1)
        e+=[d[0]] if k=='cheek' else list(d)
    e+=[(v[1]-5)*.3,(v[2]-0)*.3]
    return np.array(e)
for dist in (250,300,350,400,500,700,1200):
    best=None
    for y0 in (30,45,60):
        v=np.array([y0,5.,0.,0.,0.,4.5*dist/1000]); lam=1.
        for _ in range(400):
            e=res(v,dist); J=np.array([(res(v+np.eye(6)[j]*1e-4,dist)-e)/1e-4 for j in range(6)]).T
            dv=-np.linalg.solve(J.T@J+lam*np.diag(np.diag(J.T@J)+1e-6),J.T@e); 
            if (res(v+dv,dist)**2).sum()<(e**2).sum(): v=v+dv; lam=max(lam*.5,1e-6)
            else: lam=min(lam*3,1e6)
        c=(res(v,dist)**2).sum()
        if best is None or c<best[0]: best=(c,v)
    c,v=best; p=proj(v,v[5]*1000,dist)
    print('距離',dist,'f',round(v[5]*1000),'向き',v[:3].round(1).tolist(),'残り',round(np.sqrt(c/17),1),{k:(p[k]-np.array(obs[k])).round().astype(int).tolist() for k in obs})
