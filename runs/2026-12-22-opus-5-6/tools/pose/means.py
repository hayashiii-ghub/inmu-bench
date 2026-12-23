import json,numpy as np
R=json.load(open('resid.json'))
for i in range(5):
    q=[o for o in R if o['i']==i and o['rms']<3 and o['sho'] and o['hip'] and 11.5<o['b']<51.9 and not 27.8<o['b']<31.9]
    f=lambda k:np.array([o[k] for o in q]).mean(0).round().astype(int).tolist(); print(i+1,len(q),'目',f('eye'),'肩',f('sho'),'腰',f('hip'))
