import json,numpy as np,sys
sys.path.insert(0,'.')
import fitcam as F
out=[[[[0,0,0]]*17 for _ in range(5)] for n in range(811)]
for s in ['A','B','C','D','E','F','G','H','I','J','K','M','P']:
    ns,O=F.data(s)
    for k,n in enumerate(ns): out[n-124]=np.round(O[k],2).tolist()
json.dump(out,open('obs.json','w'))
O=np.array(out); 
for a,b in [(0,4),(4.05,8),(8.04,9.6),(9.7,11.5),(11.5,19.5),(19.6,21.1),(21.2,27.8),(27.9,31.8),(31.9,33.6),(33.7,35.7),(35.8,51.9),(52,60)]:
    B=((np.arange(124,935)-1)/30-4.189)*133/60; m=(B>=a)&(B<b); print(a,b,'コマ',m.sum(),'人ごとの見えている関節の平均',(O[m][...,2]>.3).sum(-1).mean(0).round(1))
