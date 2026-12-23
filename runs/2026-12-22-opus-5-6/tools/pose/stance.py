import json,numpy as np
exec(open('perjoint.py').read().split("D=(O[")[0])
ok=O[...,2]>.3
for i in (1,3,0,4):
    print('人',i+1)
    for lo,hi in ((12,14.2),(16,18.2)):
        print('  ',' '.join(f"{B[n]:.2f}:{(O[n,i,10,0]-O[n,i,11,0])*K[n,i,10]*100 if ok[n,i,10] and ok[n,i,11] else float('nan'):.0f}/{(M[n,i,10,0]-M[n,i,11,0])*K[n,i,10]*100:.0f}|{(O[n,i,8,0]-O[n,i,9,0])*K[n,i,8]*100 if ok[n,i,8] and ok[n,i,9] else float('nan'):.0f}/{(M[n,i,8,0]-M[n,i,9,0])*K[n,i,8]*100:.0f}" for n in range(N) if lo<=B[n]<hi))
