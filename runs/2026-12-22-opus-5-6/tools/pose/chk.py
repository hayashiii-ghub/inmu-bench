import json,numpy as np,sys
def meas(f):
    a,c=np.mean(f['le'],0),np.mean(f['re'],0)
    if a[0]>c[0]: a,c=c,a
    D=np.linalg.norm(c-a); u=(c-a)/D; v=np.array([-u[1],u[0]]); m=(a+c)/2; k=64/D; Y=lambda q:-(np.array(f[q])-m)@v*k; X=lambda q:(np.array(f[q])-m)@u*k
    return D,dict(chin=Y('face').min(),nose=Y('nose').min(),lipT=Y('ol').max(),lipB=Y('ol').min(),brow=(Y('lb').max()+Y('rb').max())/2,W=np.ptp(X('face')))
SC=[1.03,1.06,1.03,1.08,1.04]
for i in range(5):
    g=json.load(open(f'grid{i}.json'))
    for (y,x),f in zip(g['list'],g['f']):
        if y==0 and x in(-10,0,10) and f:
            D,q=meas(f); pred=.064*SC[i]/(2.2-.0872*SC[i])*269/np.tan(np.radians(9.5/2)); print(i+1,'上下',x,'両目px',round(D,1),'計算',round(pred,1),'比',round(D/pred,3),{k:round(float(v),1) for k,v in q.items()})
t=json.load(open('facetarget.json')); print(json.dumps(t)[:900])
