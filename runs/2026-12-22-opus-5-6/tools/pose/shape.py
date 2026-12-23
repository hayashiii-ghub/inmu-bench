# 正面に近い顔だけを集め、両目の間=1 にそろえた目印の中央値を人ごとに出す
import json,numpy as np
JN=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra','nose','le','re','lea','rea']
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
        if d<14: continue
        m=(a+c)/2; best=None
        for i in range(5):
            o=O[n,i,[12,13,14]]
            if (o[:,2]>.3).sum()<2: continue
            q=o[o[:,2]>.3][:,:2].mean(0)*1914/1280; e=np.linalg.norm(q-m)/d
            if e<1.2 and (best is None or e<best[0]): best=(e,i)
        if best is None:
            if b<4: best=(0,2)
            else: continue
        ux=(c-a)/d; uy=np.array([-ux[1],ux[0]]); N={k:np.stack([(P[k]-m)@ux/d,-(P[k]-m)@uy/d],1) for k in K}
        fc=N['face']; asym=abs(fc[0,0]+fc[-1,0])/2; ns=N['nose'][:,0].mean()
        got[best[1]].append((d,asym,ns,b,N))
out={}
for i in range(5):
    g=[x for x in got[i] if x[1]<.12 and abs(x[2])<.09]; g.sort(key=lambda x:-x[0]); g=g[:60 if i==2 else 40]
    if not g: print(i+1,'なし'); continue
    M={k:np.median([x[4][k] for x in g],0) for k in K}; out[i]={k:M[k].round(3).tolist() for k in K}
    fc=M['face']; sy=lambda k,q:M[k][q]
    print(f"人{i+1} コマ{len(g)} 目の間{g[0][0]:.0f}〜{g[-1][0]:.0f}px 拍{min(x[3] for x in g):.0f}〜{max(x[3] for x in g):.0f}")
    print('   輪郭',' '.join(f'({x:.2f},{y:.2f})' for x,y in fc))
    print('   左目',' '.join(f'({x:.2f},{y:.2f})' for x,y in M['le']),' 眉',' '.join(f'({x:.2f},{y:.2f})' for x,y in M['lb']))
    print('   鼻',' '.join(f'({x:.2f},{y:.2f})' for x,y in M['nose']),' 口',' '.join(f'({x:.2f},{y:.2f})' for x,y in M['ol']))
json.dump(out,open('shape.json','w'))
