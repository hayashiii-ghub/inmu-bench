"""手前の耳の明るさを、動画の5コマの画素から耳の面の位置ごとに求める: earfit.py コマ:描画jpg … → shot/eartint.json (自然対数の補正。列=赤緑青、行=基底)"""
import sys, json, os, numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; E=json.load(open(S+'shot/ear.json')); lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); R=[]
for a in sys.argv[1:]:
    n,p=a.split(':'); L=lambda q:lin(np.asarray(Image.open(S+q).convert('RGB').resize((1914,1076)),float)/255); v,w=L('f30h/%04d.jpg'%int(n)),L(p)
    for x,y,X,Y in E[n]['out']:
        q=lambda m:np.median(m[y-3:y+4,x-3:x+4].reshape(-1,3),0); a,b=q(v),q(w)
        if min(a.min(),b.min())<.012 or a[0]<.13: continue   # 髪がかかる所と背景は使わない
        R.append((int(n),X/20,Y/30,*np.log(a/b)))
R=np.array(R); X,Y=R[:,1],R[:,2]; T=[(i,j) for i in range(5) for j in range(5-i)]; B=np.stack([X**i*Y**j for i,j in T],1); D=R[:,3:]; W=np.ones(len(R))
for _ in range(25):
    C=np.linalg.solve((B*W[:,None]).T@B+np.diag([.0 if t==(0,0) else .6 for t in T]),(B*W[:,None]).T@D); e=np.abs(D-B@C).max(1); W=1/(1+(e/.25)**2)
print('点',len(R),'補正前の中央の比',np.exp(np.median(D,0)).round(2),'ばらつき 前',D.std(0).round(3),'後',(D-B@C).std(0).round(3)); K=np.array(json.load(open(S+'shot/eartint.json'))) if os.path.exists(S+'shot/eartint.json') and not os.environ.get('NEW') else 0
if not os.environ.get('DRY'): json.dump((K+.9*C).round(3).tolist(),open(S+'shot/eartint.json','w'))
for yy in (28,18,8,-2,-12,-22,-30): print('%4d'%yy,' '.join('%5.2f'%np.exp((np.array([(xx/20)**i*(yy/30)**j for i,j in T])@C)[1]) for xx in (-18,-12,-6,0,6,12,18)))
