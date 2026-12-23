# 口を閉じた正面のコマだけで、顔の寸法を測り直す（両目の間 = 64mm 換算の mm）
import json,numpy as np
O=np.array(json.load(open('obs.json'))); K=['face','le','re','lb','rb','nose','crest','ol','il']; got={i:[] for i in range(5)}
for l in open('lm.jsonl'):
    j=json.loads(l); n=j['n']-124
    if not 0<=n<811: continue
    b=((j['n']-1)/30-4.189)*133/60
    if 51.9<b: continue
    for f in j['f']:
        P={k:np.array(f[k]) for k in K}
        if any(len(P[k])==0 for k in K): continue
        el,er=P['le'].mean(0),P['re'].mean(0); a,c=(el,er) if el[0]<er[0] else (er,el); d=np.linalg.norm(c-a)
        if d<18: continue
        m=(a+c)/2; best=None
        for i in range(5):
            o=O[n,i,[12,13,14]]
            if (o[:,2]>.3).sum()<2: continue
            q=o[o[:,2]>.3][:,:2].mean(0)*1914/1280; e=np.linalg.norm(q-m)/d
            if e<1.2 and (best is None or e<best[0]): best=(e,i)
        if best is None:
            if b<4: best=(0,2)
            else: continue
        ux=(c-a)/d; uy=np.array([-ux[1],ux[0]]); N={k:np.stack([(P[k]-m)@ux/d,-(P[k]-m)@uy/d],1)*64 for k in K}
        fc=N['face']; asym=abs(fc[0,0]+fc[-1,0])/2; ns=N['nose'][:,0].mean(); gap=np.ptp(N['il'][:,1])
        got[best[1]].append((d,asym,ns,b,N,gap))
for i in range(5):
    g=[x for x in got[i] if x[1]<9 and abs(x[2])<6 and x[5]<4.5]; g.sort(key=lambda x:-x[0]); g=g[:50]
    if len(g)<3: print(i+1,'少ない',len(g)); continue
    M={k:np.median([x[4][k] for x in g],0) for k in K}; fc=M['face']; w=lambda q:(np.interp(-q,-np.minimum.accumulate(fc[:9,1]),np.abs(fc[:9,0]))+np.interp(-q,-np.minimum.accumulate(fc[:7:-1,1]),np.abs(fc[:7:-1,0])))/2
    eye=lambda e:(np.ptp(M[e][:,0]),np.ptp(M[e][:,1])); br=[np.interp(x,*[np.r_[v] for v in zip(*sorted(zip(np.abs(M[s][:3,0]) if s=='lb' else np.abs(M[s][:3,0]),M[s][:3,1])))]) for s in('lb','rb') for x in (20,38,55)]
    lo=M['ol']; print(f"人{i+1} n{len(g)} 目の間{g[0][0]:.0f}〜{g[-1][0]:.0f}px  あご{fc[:,1].min():.0f} 口{(lo[:,1].max()+lo[:,1].min())/2:.0f}(上{lo[:,1].max():.0f} 下{lo[:,1].min():.0f} 幅{np.ptp(lo[:,0]):.0f}) 鼻先下{M['nose'][:,1].min():.0f} 鼻幅{np.ptp(M['nose'][:,0]):.0f} 目 幅{eye('le')[0]:.0f}/{eye('re')[0]:.0f} 高{eye('le')[1]:.1f}/{eye('re')[1]:.1f} 眉 {[round(float(x),1) for x in br]}")
    print('    半幅: 目',*(f'{w(y):.0f}@{y}' for y in (0,-20,-40,-55,-65,-75,-85,-95,-105)))
