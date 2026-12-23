# 顔だけが写るカットのカメラを1コマずつ解く
import json,numpy as np
JT=np.array(json.load(open('joints.json'))); JN=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra','nose','le','re','lea','rea']
def proj(P,q,f):
    C,y,p=q[:3],q[3],q[4]; d=P-C; x=d[:,0]*np.cos(y)-d[:,2]*np.sin(y); z=d[:,0]*np.sin(y)+d[:,2]*np.cos(y); h=d[:,1]
    Y=h*np.cos(p)+z*np.sin(p); Z=-h*np.sin(p)+z*np.cos(p); return np.stack([640+f*x/-Z,360-f*Y/-Z],1)
def solve(name,who,t,f,pts,sky=None,yaw=0,d=1.,fixyaw=None):
    n=round(t*30)+1; J=JT[n-124,who]; K=[k for k in pts]; P=J[[JN.index(k) for k in K]]; uv=np.array([pts[k][:2] for k in K],float); w=np.array([.25 if k in('lel','rel','ls','rs') else 1. for k in K])
    pit=np.radians(-1.2)-np.arctan((360-sky)/f) if sky is not None else 0.
    y0=np.radians(yaw); N=J[12]; q=np.array([N[0]+d*np.sin(y0),N[1]-d*np.tan(pit)*0+.05,N[2]+d*np.cos(y0),y0,pit])
    def r(q): 
        e=((proj(P,q,f)-uv)*w[:,None]/8).ravel(); pr=[(q[4]-pit)/np.radians(.7)] if sky is not None else []
        return np.concatenate([e,pr,[(q[3]-y0)/np.radians(25 if fixyaw is None else fixyaw)]])
    lam=1.
    for _ in range(200):
        e=r(q); Jc=np.stack([(r(q+np.eye(5)[a]*1e-5)-e)/1e-5 for a in range(5)],1); s=np.linalg.solve(Jc.T@Jc+lam*np.eye(5),-Jc.T@e)
        if (r(q+s)**2).sum()<(e**2).sum(): q=q+s; lam=max(lam*.5,1e-6)
        else: lam*=3
    er=np.linalg.norm(proj(P,q,f)-uv,axis=1); print(f'{name} t={t:.2f} b={(t-4.189)*133/60:.2f} f={f} C={q[:3].round(3)} yaw={np.degrees(q[3]):.1f} pit={np.degrees(q[4]):.1f}  誤差',' '.join(f'{k}:{x:.0f}' for k,x in zip(K,er)))
F=lambda a,b,c,d,e:{'le':a,'re':b,'nose':c,'lea':d,'rea':e}
solve('A',2,4.20,1237,{**F((684,227),(601,227),(643,265),(738,242),(543,242)),'ls':(813,384),'rs':(474,381)},250)
solve('A',2,4.47,1237,{**F((690,226),(596,227),(643,272),(745,239),(533,236)),'ls':(820,385),'rs':(446,387)},243)
solve('A',2,4.60,1450,F((697,208),(584,208),(642,263),(771,222),(507,229)),215)
solve('A',2,4.73,1800,F((730,183),(563,183),(637,293),(863,225),(440,225)),180)
solve('A',2,4.87,2050,F((727,163),(543,163),(637,273),(870,205),(403,205)),150)
solve('A',2,5.20,2180,F((743,173),(533,173),(633,273),(893,215),(367,215)),130)
solve('A',2,5.90,2180,F((753,197),(547,197),(653,313),(930,235),(380,235)),130)
for t,p in((7.87,F((680,317),(549,317),(581,409),(948,350),None)),(8.2,F((655,246),(526,245),(552,346),(923,280),None)),(8.4,F((661,271),(532,269),(559,364),(938,292),None)),(8.5,F((652,237),(528,239),(550,334),(923,264),None))):
    p={k:v for k,v in p.items() if v}; solve('C',1,t,1800,p,150,yaw=48,d=.9)
for t,p in((8.57,F((742,148),(627,138),(705,214),None,(428,167))),(8.9,F((810,313),(643,307),(727,423),None,(350,407))),(9.33,F((830,242),(680,244),(796,344),None,(373,290)))):
    p={k:v for k,v in p.items() if v}; solve('D',3,t,1800,p,175,yaw=-50,d=.95)
for t,p in((16.83,{'nose':(887,327),'rea':(653,303)}),(16.97,{'nose':(940,153),'rea':(523,170)}),(17.17,{'nose':(927,153),'rea':(493,137)}),(17.30,{'nose':(813,337),'le':(847,253),'re':(697,253),'rea':(480,320)})):
    solve('H',2,t,1800,p,270,yaw=0,d=1.1,fixyaw=4)
