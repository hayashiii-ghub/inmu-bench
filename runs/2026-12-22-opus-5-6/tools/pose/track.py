import json,numpy as np
J=['nose','le','re','lea','rea','neck','ls','rs','lel','rel','lw','rw','root','lh','rh','lk','rk','la','ra']
SH=[('A',4.175,6.016),('B',6.016,7.80),('C',7.84,8.54),('D',8.55,9.37),('E',9.383,13.05),('F',13.10,13.75),('G',13.758,16.75),('H',16.758,18.55),('I',18.60,19.345),('J',19.35,19.96),('K',19.966,20.335),('L',20.341,20.435),('M',20.441,27.62),('N',27.633,29.135),('O',29.141,31.05)]
D={}
for l in open('all.jsonl'):
    j=json.loads(l); D[j['n']]=j['p']
def shot(t):
    for s,a,b in SH:
        if a-1e-3<=t<=b: return s
    return None
N0,N1=124,934
T=np.array([(n-1)/30 for n in range(N0,N1+1)])
obs=np.full((len(T),5,len(J),3),np.nan)
def arr(p): return np.array([p['d2'].get(k,[np.nan,np.nan,0]) for k in J])
def key(a):  # 首か腰の横位置
    for k in ('neck','root','nose'):
        v=a[J.index(k)]
        if v[2]>.2: return v[0]
    g=a[:,2]>.2
    return np.nanmean(a[g,0]) if g.any() else np.nan
def height(a):
    g=a[:,2]>.2
    return (np.nanmax(a[g,1])-np.nanmin(a[g,1])) if g.sum()>3 else 0
for s,a,b in SH:
    if s in 'ACDH': continue
    idx=[i for i,t in enumerate(T) if shot(t)==s]
    # 5人そろったコマを種にして前後へ伝える
    pp={i:[arr(p) for p in D[N0+i]] for i in idx}
    for i in idx: pp[i]=[q for q in pp[i] if np.isfinite(key(q)) and height(q)>60]
    seed=[i for i in idx if len(pp[i])==5]
    if not seed: print(s,'no seed',[len(pp[i]) for i in idx]); continue
    mid=seed[len(seed)//2]
    def assign(i,ref):
        q=pp[i]; xs=np.array([key(z) for z in q]); out={}
        pairs=sorted([(abs(xs[m]-ref[d]),m,d) for m in range(len(q)) for d in range(5) if np.isfinite(ref[d])])
        um,ud=set(),set()
        for c,m,d in pairs:
            if m in um or d in ud or c>70: continue
            um.add(m);ud.add(d);out[d]=m
        nr=ref.copy()
        for d,m in out.items(): obs[i,d]=q[m]; nr[d]=xs[m]
        return nr
    q=sorted(pp[mid],key=key); ref0=np.array([key(z) for z in q])
    for d in range(5): obs[mid,d]=q[d]
    for rng in ([i for i in idx if i>mid],[i for i in idx if i<mid][::-1]):
        ref=ref0.copy()
        for i in rng: ref=assign(i,ref)
    print(s,len(idx),'seed',T[mid].round(2),'found per dancer',[int(np.isfinite(obs[idx,d,5,0]).sum()) for d in range(5)])
np.savez('obs.npz',T=T,obs=obs,J=J)
