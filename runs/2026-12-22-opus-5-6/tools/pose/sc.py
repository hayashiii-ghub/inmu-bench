import json,numpy as np
exec(open('chk.py').read().split("SC=[1.03")[0])
P=[(1.13,12.6,'閉'),(1.13,12.6,'開'),(1.13,18,'閉'),(1.13,18,'開'),(1.13,30,'閉'),(2.2,12,'閉'),(.94,29.8,'閉'),(2.2,30,'閉')]
for l,(z,f,t) in zip(open('sc.jsonl'),P):
    j=json.loads(l); 
    if not j['f']: print(z,f,t,'なし'); continue
    D,q=meas(j['f'][0]); p=.064*1.03/(z-.0872*1.03)*538/np.tan(np.radians(f/2)); print(z,f,t,round(D,1),round(p,1),'比',round(D/p,3),{k:round(float(v),1) for k,v in q.items()})
