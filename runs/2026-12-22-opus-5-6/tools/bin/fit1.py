# 最初の大写しの陰の強さを、動画と描画の色の比(frames/close1.npy)から最小二乗で決め、frames/form1.json へ足し込む: fit1.py [new|add]
import json, sys, os, numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; far=sys.argv[2]=='far'; V,R=np.load(S+('frames/far1.npy' if far else 'frames/close1.npy')); J=S+('frames/form2.json' if far else 'frames/form1.json')
P=[(.0115,-.018,.0055,.012),(.014,.003,.005,.008),(0,-.020,.006,.014),(0,-.036,.009,.006),(.021,-.040,.006,.006),(0,-.051,.012,.005),(.013,-.058,.012,.006),(.031,-.067,.009,.010),(0,-.090,.016,.005),(0,-.104,.018,.010),(.028,-.099,.012,.012),(.048,-.095,.010,.014),(.045,-.062,.014,.016),(.029,-.050,.006,.009),(.039,-.037,.009,.008),(.056,-.026,.010,.015),(.034,-.012,.014,.004),(.020,-.017,.007,.007),(.034,.010,.014,.005),(.025,.023,.008,.005),(.048,.020,.010,.006),(0,.018,.010,.009),(0,.045,.018,.014),(.026,.047,.009,.012),(.055,.038,.010,.016),(0,-.080,.018,.005),(0,-.066,.020,.003),(.050,.000,.007,.006),(0,.000,.006,.008)]
yy,xx=np.mgrid[0:200,0:160]; X=(xx-80)/1000; Y=(70-yy)/1000; q=np.abs(X); a=lambda z:z.reshape(-1)
def basis(q,x,y): t=np.clip(y*10,-1.2,.6); s=np.clip(x*10,-.65,.65); return np.stack([np.ones_like(q),t,s,t*t,s*s]+[np.exp(-((q-c[0])/c[2])**2-((y-c[1])/c[3])**2) for c in P],-1)
eye=(np.abs(q-.032)<.017)&(np.abs(Y+.001)<.0065); mouth=(q<.027)&(Y<-.063)&(Y>-.084); ok=~np.isnan(V[...,0])&~np.isnan(R[...,0])&~eye&(Y<.056)&(Y>-.112)&(q<.066-.35*np.clip(-.055-Y,0,1))&(q<.066-.6*np.clip(Y-.020,0,1)); W=np.where((q<.024)&(Y<-.0655)&(Y>-.0765),0.,np.where((q<.016)&(Y<=-.0765)&(Y>-.0835),1.5,np.where(mouth,.12,1.)))*ok*(np.where((q<.036)&(Y<-.054)&(Y>-.104),.03,1.) if far else 1.)
lr=np.log(np.clip(np.nan_to_num(V),1e-3,9)/np.clip(np.nan_to_num(R),1e-3,9)); lr=np.clip(lr,-1.6,1.6); m=a(ok); B=basis(a(q)[m],a(X)[m],a(Y)[m]); w=np.sqrt(a(W)[m])[:,None]; L=np.diag([1e-3]*5+[6.]*len(P)); K=np.linalg.solve((B*w).T@(B*w)+L,(B*w).T@(lr.reshape(-1,3)[m]*w)); res=lr.reshape(-1,3)[m]-B@K
print('比のばらつき(平均からのずれ, 対数) 前',np.round(np.sqrt((lr.reshape(-1,3)[m]**2*w**2).sum(0)/(w**2).sum()),3),'当てはめ後の見込み',np.round(np.sqrt((res**2*w**2).sum(0)/(w**2).sum()),3))
if sys.argv[1]=='add': K=np.array(json.load(open(J))['K'])+.85*K
elif sys.argv[1]!='new': sys.exit()
json.dump({'P':P,'K':K.tolist()},open(J,'w'))
