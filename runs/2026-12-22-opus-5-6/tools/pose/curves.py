import numpy as np,sys
S=['ls','rs','lel','rel','lw','rw','lh','rh','lk','rk','la','ra'];I={k:i for i,k in enumerate(S)}
T0,BT=0.129,60/133
b0=9
print('beat  time s |  腰x   腰y | 傾x  肩roll 腰roll 前傾 | 左足x   y    z | 右足x   y    z | 膝x L/R | 左手首(肩から) x y | 右手首 x y')
for s in sys.argv[1]:
    z=np.load(f'sol_{s}.npz'); t=z['t']; X=z['X']; k=np.array([1,2,3,2,1.])/9
    Xs=np.stack([np.apply_along_axis(lambda v:np.convolve(np.pad(v,2,'edge'),k,'valid'),0,X)],0)[0]
    q=np.ceil(((t[0]-T0)/BT-b0)*4)/4
    while T0+(q+b0)*BT<=t[-1]+.001:
        tt=T0+(q+b0)*BT; x=np.array([[np.interp(tt,t,Xs[:,j,c]) for c in range(3)] for j in range(12)])
        P=(x[6]+x[7])/2; N=(x[0]+x[1])/2; sh=x[0]-x[1]; hp=x[6]-x[7]; L=x[10]; R=x[11]
        dg=lambda v:np.degrees(np.arctan2(v[1],abs(v[0])))
        print(f'{q:5.2f} {tt:6.2f} {s} | {P[0]:+.2f} {P[1]:.2f} | {N[0]-P[0]:+.2f} {dg(sh):+5.0f} {dg(hp):+5.0f} {N[2]-P[2]:+.2f} | {L[0]:+.2f} {L[1]-.09:.2f} {L[2]:+.2f} | {R[0]:+.2f} {R[1]-.09:.2f} {R[2]:+.2f} | {x[8,0]:+.2f} {x[9,0]:+.2f} | {x[4,0]-x[0,0]:+.2f} {x[4,1]-x[0,1]:+.2f} | {x[5,0]-x[1,0]:+.2f} {x[5,1]-x[1,1]:+.2f}')
        q+=.25
