import numpy as np, importlib.util as I
s=I.spec_from_file_location('sil','/private/tmp/claude-501/s/787324840394/scratchpad/pose/sil.py'); S=I.module_from_spec(s); s.loader.exec_module(S)
H=np.array([-40,-55,-70,-80,-90,-100,-108])/1000
T={0:[71,69,64,58,51,39,24],1:[71,68,62,55,47,34,17],3:[75,72,68,63,56,44,29],4:[74,71,66,60,52,40,25]}; CH={0:-.114,1:-.112,3:-.114,4:-.115}
P=S.params(); NEW={}; W=np.array([.5,.8,1,1,1,1,.7])
def cost(f,t):
    v=S.sil(f,H); return float((W*(v-t)**2).sum())
for i,t in T.items():
    f=dict(P[i]); t=np.array(t,float); K=['faceW','jawW','chinW','chinY']; st=dict(faceW=.02,jawW=.06,chinW=.12,chinY=.003); best=cost(f,t); b0=best
    for r in range(4):
        for k in K:
            for sgn in (1,-1):
                while True:
                    g=dict(f); g[k]+=sgn*st[k]; lo,hi={'faceW':(.9,1.06),'jawW':(.7,1.15),'chinW':(.35,1.3),'chinY':(-.118,-.100)}[k]
                    if not lo<=g[k]<=hi: break
                    c=cost(g,t)
                    if c<best-1e-6: f,best=g,c
                    else: break
        for k in K: st[k]/=2
    NEW[i]=f; print('人%d %.0f→%.0f'%(i+1,b0,best),{k:round(f[k],4) for k in K}); print('   目標',t.astype(int),'\n   いま',S.sil(f,H).round().astype(int), '底', [round(v) for v in S.sil(f,np.array([-.112,-.116,-.120]))])
# 目の下の面の奥行き(mm)。人3を手本に比べる
def zat(f,x,y):
    a,b=.0,.13
    for _ in range(40):
        m=(a+b)/2
        if S.face(np.array([[x,y,m]]),f)[0]<0: a=m
        else: b=m
    return a*1000
for i,f in [(2,P[2]),*NEW.items()]: print('人%d'%(i+1),' '.join('(%d,%d)%.0f'%(x,y,zat(f,x/1000,y/1000)) for x,y in ((20,-20),(32,-15),(32,-25),(32,-35),(45,-20),(45,-35),(50,-50),(30,-60),(40,-75))))
