# 頭の向きを測った値に替えたとして、目・肩・腰の位置が動画とどれだけずれているか（体の前後左右の面で mm）
import json,numpy as np
from headcmp import q2m,rx,ry,rz,SC,EY,M,H,r
O=np.array(json.load(open('obs.json'))); C=json.load(open('headcmp.json')); print('obs',O.shape)
def m2q(m):
    w=np.sqrt(max(0,1+m[0,0]+m[1,1]+m[2,2]))/2; return np.array([(m[2,1]-m[1,2])/(4*w),(m[0,2]-m[2,0])/(4*w),(m[1,0]-m[0,1])/(4*w),w])
def half(a,b):
    s=1 if a@b>=0 else -1; q=a+b*s; return q/np.linalg.norm(q)
def proj(c,p):
    R=ry(r(c[3]))@rx(r(c[4])); v=R.T@(np.array(p)-np.array(c[:3])); t=np.tan(r(c[5])/2); return np.array([957+538*v[0]/-v[2]/t,538-538*v[1]/-v[2]/t]),-v[2]*t/538
if __name__=='__main__':
    out=[]
    for o in C:
        m=M[o['n']]; p=m['p'][o['i']]; c=m['cam']; y,x,z=r(np.array(o['meas'])); R=ry(y)@rx(x)@rz(z); q=m2q(R); hh=q2m(half(np.array(p['qC']),q)); i=o['i']
        HC=np.array(p['N'])+hh@np.array([0,.062,.012])+R@np.array([0,.115,.012]); eye=HC+R@np.array([0,EY[i],.0872*SC[i]])
        h=next(h for h in H if h['n']==o['n'] and h['i']==i); e,s=proj(c,eye); d=(np.array([h['x'],h['y']])-e)*[1,-1]*s*1000
        k=O[o['n']-124,i] if 0<=o['n']-124<len(O) else None; rs=[None,None]
        if k is not None:
            for a,(js,mod) in enumerate((((0,1),'S'),((6,7),'J'))):
                ok=[j for j in js if k[j,2]>.35]
                if len(ok)==2:
                    mm=proj(c,np.mean(p[mod],0)); rs[a]=((k[list(js),:2].mean(0)*1914/1280-mm[0])*[1,-1]*mm[1]*1000).round().tolist()
        out.append(dict(n=o['n'],b=o['b'],i=i,rms=o['rms'],d=o['d'],eye=d.round(1).tolist(),sho=rs[0],hip=rs[1]))
    json.dump(out,open('resid.json','w'))
    for i in range(5):
        q=[o for o in out if o['i']==i and o['rms']<3 and o['sho'] and o['hip'] and not 27.8<o['b']<31.9]
        if len(q)<20: print(i+1,'少ない',len(q)); continue
        E,S,Hh=(np.array([o[k] for o in q]) for k in ('eye','sho','hip')); 
        for a,n in ((0,'横'),(1,'縦')): print(i+1,n,len(q),'目 平均',E[:,a].mean().round(),'散らばり',E[:,a].std().round(),'| 肩',S[:,a].mean().round(),S[:,a].std().round(),'相関',np.corrcoef(E[:,a],S[:,a])[0,1].round(2),'傾き',np.polyfit(E[:,a],S[:,a],1)[0].round(2),'| 腰',Hh[:,a].mean().round(),Hh[:,a].std().round(),'相関',np.corrcoef(E[:,a],Hh[:,a])[0,1].round(2),'傾き',np.polyfit(E[:,a],Hh[:,a],1)[0].round(2))
