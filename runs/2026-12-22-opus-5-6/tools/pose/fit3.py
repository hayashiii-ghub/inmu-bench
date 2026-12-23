exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/pose/fitjaw.py').read().split("for i,t in T.items():")[0])
# センター: 今の描画と動画の差(目印で測った値)を、式の輪かくへ足した目標に合わせる
f0=P[2]; now=S.sil(f0,H); vid=np.array([72,69,64,60,53,44,35.]); ren=np.array([73,71,68,64,59,52,44.]); t=now+(vid-ren); print('式',now.round(),'目標',t.round())
f=dict(f0); f.update(flat=.15,heel=1.,chinZ=.006,chinY=-.1175,jawW=1.0,chinW=.95); K=['faceW','jawW','chinW','chinY']; st=dict(faceW=.02,jawW=.06,chinW=.12,chinY=.003); best=cost(f,t); b0=best
for r in range(5):
    for k in K:
        for sgn in (1,-1):
            while True:
                g=dict(f); g[k]+=sgn*st[k]; lo,hi={'faceW':(.9,1.06),'jawW':(.7,1.2),'chinW':(.35,1.4),'chinY':(-.125,-.108)}[k]
                if not lo<=g[k]<=hi: break
                c=cost(g,t)
                if c<best-1e-6: f,best=g,c
                else: break
    for k in K: st[k]/=2
print('%.0f→%.0f'%(b0,best),{k:round(f[k],4) for k in K}); print(S.sil(f,H).round(),'底',S.sil(f,np.array([-.112,-.116,-.120,-.124])).round())
