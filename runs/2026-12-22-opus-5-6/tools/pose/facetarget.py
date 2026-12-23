# 動画の目印の点から、人ごとの「まっすぐ前・口を閉じた顔」の目標を作る。単位は 両目の間=64 の mm、原点は両目の中点
import json,numpy as np
O=np.array(json.load(open('obs.json'))); K=['face','le','re','lb','rb','nose','ol']; got={i:[] for i in range(5)}
def norm(f):
    P={k:np.array(f[k],float) for k in K}
    if any(len(P[k])==0 for k in K): return None
    el,er=P['le'].mean(0),P['re'].mean(0); a,c=(el,er) if el[0]<er[0] else (er,el); d=np.linalg.norm(c-a); m=(a+c)/2; ux=(c-a)/d; uy=np.array([-ux[1],ux[0]])
    return m,d,{k:np.stack([(P[k]-m)@ux/d,-(P[k]-m)@uy/d],1)*64 for k in K}
for l in open('lm.jsonl'):
    j=json.loads(l); n=j['n']-124
    if not 0<=n<811: continue
    b=((j['n']-1)/30-4.189)*133/60
    for f in j['f']:
        r=norm(f)
        if r is None or r[1]<18 or b>51.9: continue
        m,d,N=r; best=None
        for i in range(5):
            o=O[n,i,[12,13,14]]
            if (o[:,2]>.3).sum()<2: continue
            q=o[o[:,2]>.3][:,:2].mean(0)*1914/1280; e=np.linalg.norm(q-m)/d
            if e<1.2 and (best is None or e<best[0]): best=(e,i)
        i=best[1] if best else (2 if b<4.05 else 1 if 8.04<=b<9.67 else 3 if 9.67<=b<11.51 else None)
        if i is None: continue
        il=np.array(f['il']); gap=np.ptp(il[:,1])/d*64 if len(il) else 9; got[i].append((d,abs(N['face'][0,0]+N['face'][-1,0])/2,N['nose'][:,0].mean(),b,N,gap,j['n']))
out=[]
for i in range(5):
    g=sorted([x for x in got[i] if x[1]<7 and abs(x[2])<4 and x[5]<4.5],key=lambda x:-x[0])[:40]
    if len(g)<12: g=sorted([x for x in got[i] if x[5]<4.5 and x[0]>=20],key=lambda x:x[1]/7+abs(x[2])/4-x[0]/40)[:24]
    M={k:np.median([x[4][k] for x in g],0) for k in K}
    # 左右をならす
    S=dict(M); S['face']=(M['face']+M['face'][::-1]*[-1,1])/2
    a=dict(n=len(g),d=[round(g[0][0]),round(g[-1][0])],frames=[x[6] for x in g][:12],pts={k:np.round(S[k],2).tolist() for k in K}); s=None
    if i in (1,3):   # 大写しは斜め45度。奥行きを合わせる手がかりになる
        h=[x for x in got[i] if (8.1<x[3]<9.6 if i==1 else 10.2<x[3]<11.45) and x[5]<4.5]; a['side']={k:np.round(np.median([x[4][k] for x in h],0),2).tolist() for k in K}; a['sn']=len(h)
    out.append(a); print(i+1,a['n'],a['d'],a['frames'][:6],a.get('sn'))
json.dump(out,open('facetarget.json','w'))
