# 足の開き・腰・手首・ひじの時間変化を cm で並べる（動画/骨格）: tl.py 開始拍 終了拍 人0-4
import json,sys,numpy as np
a,b,who=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3])
J=np.array(json.load(open('joints.json'))); O=np.array(json.load(open('obs.json'))); S=json.load(open('shots.json')); N=len(J)
for n in range(N):
    B=((n+124-1)/30-4.189)*133/60
    if not a<=B<b: continue
    c=S[n]; y,p,f=np.radians(c[3]),np.radians(c[4]),360/np.tan(np.radians(c[5])/2); q=J[n,who]-np.array(c[:3]); x=q[:,0]*np.cos(y)-q[:,2]*np.sin(y); z=q[:,0]*np.sin(y)+q[:,2]*np.cos(y); Y=q[:,1]*np.cos(p)+z*np.sin(p); dd=np.maximum(q[:,1]*np.sin(p)-z*np.cos(p),.1); M=np.stack([640+f*x/dd,360-f*Y/dd],1); k=dd[[6,7]].mean()/f*100; o=O[n,who]
    sg=np.sign(M[0,0]-M[1,0]) or 1
    def F(P):
        c0=P[[0,1],:2].mean(0); return [sg*(P[10,0]-c0[0])*k,-sg*(P[11,0]-c0[0])*k,(P[[10,11],1].mean()-P[[6,7],1].mean())*k,(P[[6,7],1].mean()-c0[1])*k,sg*(P[4,0]-P[0,0])*k,-sg*(P[5,0]-P[1,0])*k,(P[0,1]-P[4,1])*k,(P[1,1]-P[5,1])*k,sg*(P[2,0]-P[0,0])*k,-sg*(P[3,0]-P[1,0])*k,(P[0,1]-P[2,1])*k,(P[1,1]-P[3,1])*k]
    u,v=F(o),F(M); print(f'{B:6.2f} '+' '.join(f'{h}{p:4.0f}/{q:4.0f}' for h,p,q in zip(['足L','足R','腰','胴','手Lx','手Rx','手Ly','手Ry','肘Lx','肘Rx','肘Ly','肘Ry'],u,v)))
