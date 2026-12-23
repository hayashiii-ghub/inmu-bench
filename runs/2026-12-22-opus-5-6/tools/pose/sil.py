"""顔の距離関数(face.js の mask/face の主な部分)を写して、正面から見た輪かくの半幅を高さごとに出す"""
import re,json,numpy as np
SRC=open('/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/face.js').read()
def params():
    base=dict(re.findall(r'(\w+): (-?[\d.]+)',re.search(r'const BASE = \{(.*?)\};',SRC,re.S)[1])); base={k:float(v) for k,v in base.items()}
    out=[]
    for l in re.search(r'const FACES = \[(.*?)\n\];',SRC,re.S)[1].strip().split('\n'):
        d=dict(base); d.update({k:float(v) for k,v in re.findall(r'(\w+): (-?[\d.]+)(?=[,\s}])',l)}); out.append(d)
    return out
V=lambda *a:np.array(a,float); L=lambda p:np.sqrt((p*p).sum(-1))
def el(p,c,r): p=p-c; a=L(p/r); b=L(p/(r*r)); return a*(a-1)/np.maximum(b,1e-4)
def sm(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def cone(p,a,b,ra,rb): d=b-a; t=np.clip(((p-a)@d)/(d@d),0,1); return L(p-a-d*t[...,None])-(ra+(rb-ra)*t)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mask(p,f):
    p=p.copy(); y=p[...,1]; t=np.clip((-.052-y)/(-.050-f['chinY']),0,1.2); w=.070*f['faceW']*(1-(f.get('taper',.20)-.9*(f['jawW']-1))*t*t*(1.6-.6*t)); fl=f.get('boxy',1); a0=3.4+(4-3.4)*fl; a1=2+(3-2)*fl; n=a0+(a1-a0)*ss(-.012,-.070,y)
    z=p[...,2]+.18*(y+.052); k=f['heel']*ss(0,1,t); zc=.010+.040*k; ry=np.where(y>-.052,.112,-.050-f['chinY']); rz=np.where(z>zc,.0925-zc,.045-.012*k)
    ux=p[...,0]/w; uy=(y+.052)/ry; uz=(z-zc)/rz; xn=np.maximum(np.abs(ux),1e-4)**n; a=np.sqrt(xn+uy*uy+uz*uz); g=np.sqrt((n*.5*xn/np.maximum(np.abs(ux),1e-4)/w)**2+(uy/ry)**2+(uz/rz)**2); return a*(a-1)/np.maximum(g,1e-3)
def face(p,f):
    q=p.copy(); q[...,0]=np.abs(q[...,0])
    d=el(q,V(0,.037,-.0165),V(.0765,.0755,.0825)); d=sm(d,el(q,V(0,.041,.0235),V(.0665,.052,.0705)),.03); d=sm(d,mask(q,f),.022)
    d=sm(d,cone(q,V(.0635*f['faceW'],-.004,.010),V(.0525*f['faceW'],-.017,.0535),.0085,.0098),.028)
    d=sm(d,cone(q,V(.0525*f['jawW'],-.056+f['jawY'],.004),V(.0205*f['chinW'],f['chinY']+.0165,.073+f['chinZ']),.0115,.0130),f.get('kJ',.018)+(.030-f.get('kJ',.018))*f.get('boxy',1))
    d=sm(d,el(q,V(0,f['chinY']+.0190,.0755+f['chinZ']),V(.0205*f['chinW'],.0190,.0205)),.012 if f['chinZ']>.003 else .022)
    d=sm(d,el(q,V(0,f['mouthY']+.002,.0675+f['mouthZ']),V(.0315,.0265,.0345)),f.get('kM',.012)+(.026-f.get('kM',.012))*f.get('boxy',1)); fl=f.get('boxy',1)
    d=sm(d,el(q,V(.0325,-.0235,f.get('mz',.056)-.02*fl),V(.0215,.0205,.0310)),.020); return d
YS=np.arange(.03,-.125,-.01)
def sil(f,ys=YS):
    x=np.linspace(0,.095,191); z=np.linspace(-.05,.115,84); X,Z=np.meshgrid(x,z,indexing='ij'); o=[]
    for y in ys:
        m=(face(np.stack([X,np.full_like(X,y),Z],-1),f)<0).any(1); o.append(x[m].max()*1000 if m.any() else 0)
    return np.array(o)
if __name__=='__main__':
    P=params(); print('高さ  ',' '.join('%4.0f'%(y*1000) for y in YS))
    for i,f in enumerate(P): print('人%d'%(i+1),'  ',' '.join('%4.0f'%v for v in sil(f)))
