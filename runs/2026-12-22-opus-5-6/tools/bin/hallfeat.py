# 食堂の顔: 目印の型で位置を合わせてから、人ごとのゆるやかな面と、全員に共通の陰を当てはめる → frames/hall_feat.json
import json,sys,numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; L=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); D=json.load(open(S+'frames/map.json')); V=json.load(open(S+'frames/face5.json')); g=lambda x,w:np.exp(-(x/w)**2); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); H=np.hypot
USE={0:[933,946,952,958,964,968],1:[933,946,952,958,964,968,972],2:[933,964,968,972,978],3:[946,952,958,964,968,972],4:[1006,1010,1015,1024],5:[946,952,958,964,1010,1015,1024]}
NAME=['目のくぼみ','目の下','鼻筋','鼻のわき','鼻の下の帯','人中','下くちびる','くちびるの下','口角','ほお','あご','ひたい','こめかみ']
def feats(P,q,Y):
    m=P['mouthY']; n=P['noseY']; return np.c_[g(H((q-.031)*.55,(Y-.0085)*1.3),.0085), g(H((q-.031)*.6,Y+.0105),.0055), g(q,.0045)*ss(-.042,-.034,Y)*ss(.010,-.002,Y), g(q-.0145,.0050)*ss(-.046,-.036,Y)*ss(.006,-.008,Y), g(Y-n+.0015,.0042)*ss(.021,.013,q), g(Y-(m+n)/2,.0050)*ss(.026,.016,q), g(H(q*.55,Y-m+.0075),.0050), g(H(q*.6,Y-m+.0170),.0055), g(H(q-P['mouthW']-.002,Y-m+.002),.0055), g(H(q-.040,Y+.026),.0130), g(H(q*.8,Y-P['chinY']-.013),.0100), g(H(q*.6,Y-.042),.0140), g(H(q-.060,(Y-.020)*.7),.0110)]
R=[]; OFF={}
for i,Fr in USE.items():
    P=V[i]; b=(P['brow0']+P['brow1'])/2
    for n in Fr:
        G=[p for p in D.get(str(n),[]) if p[2]==10+i and p[5]>.005 and p[4]<.052]
        if len(G)<100: continue
        ID={(p[0],p[1]) for p in G}; x,y,X,Y=[np.array([p[k] for p in G]) for k in (0,1,3,4)]; q=np.abs(X); inn=np.array([all((a+u,c+v) in ID for u,v in ((4,0),(-4,0),(0,4),(0,-4))) for a,c in zip(x,y)])
        im=Image.open(S+f'f30h/{n:04d}.jpg').convert('RGB').resize((1914,1076)); A=L(np.asarray(im.filter(ImageFilter.GaussianBlur(1)),float)/255); B=L(np.asarray(Image.open(S+f'frames/strip/n{n}.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(1)),float)/255)
        lum=np.log(np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1)),float)+6); w=(q<.056)&(Y>-.085)&(Y<.040); T=-(g(H((q-.030)*.28,Y-b),.0050)+1.1*g(H((q-.032)*.34,Y),.0050)+.5*g(H((q-.009)*.8,Y-P['noseY']-.001),.0045)+.7*g(H(q*.22,Y-P['mouthY']),.0045))
        M=np.c_[np.ones(w.sum()),Y[w]*10,X[w]*10,Y[w]**2*100,X[w]**2*100,X[w]*Y[w]*100]; Q,_=np.linalg.qr(M); pr=lambda v:v-Q@(Q.T@v); t=pr(T[w]); best=(-9,0,0)
        for dx in range(-14,15):
            for dy in range(-14,15): v=pr(lum[np.clip(y[w]+dy,0,1075),np.clip(x[w]+dx,0,1913)]); c=float(v@t/np.sqrt((v@v)*(t@t)+1e-9))-.0006*np.hypot(dx,dy); best=max(best,(c,dx,dy))
        c,dx,dy=best; OFF.setdefault(i,{})[n]=(dx,dy,round(c,2)); 
        if c<.38: continue
        ok=inn&~((q<.058)&(np.abs(Y-b+.001)<.0065))&~((q>.012)&(q<.052)&(np.abs(Y)<.0062))&~((q<P['mouthW']+.001)&(np.abs(Y-P['mouthY'])<.0030))&~((i==4)&(Y<-.045)); d=np.log(np.maximum(A[np.clip(y+dy,0,1075),np.clip(x+dx,0,1913)],.002))-np.log(np.maximum(B[y,x],.002)); F=feats(P,q,Y)
        for k in np.flatnonzero(ok): R.append([n,i,Y[k]*10,X[k]*10,*F[k],*d[k]])
R=np.array(R); I=R[:,1].astype(int); Y,X,F,E=R[:,2],R[:,3],R[:,4:17],R[:,17:]; N=6; K=13; M=np.zeros((len(R),6*N+K)); P6=np.c_[np.ones(len(R)),Y,X,Y*Y,Y*X,X*X]
for i in range(N): M[I==i,6*i:6*i+6]=P6[I==i]
M[:,6*N:]=F; W0=np.array([1/max(1,(I==i).sum()) for i in range(N)])[I]*len(R)/N; W=W0.copy(); reg=np.diag(([.01]+[8]*2+[18]*3)*N+[3.]*K)
for _ in range(14): C=np.linalg.solve((M*W[:,None]).T@M+reg,(M*W[:,None]).T@E); e=np.abs(E-M@C).mean(1); W=W0/(1+(e/.25)**2)
print('点',len(R),'ずれ 前',np.abs(E).mean().round(3),'後',np.abs(E-M@C).mean().round(3)); print('位置',{i+1:v for i,v in OFF.items()})
for k,nm in enumerate(NAME): print('  ',nm,C[36+k].round(2).tolist(),'残り',[round(float(np.median(((E-M@C)[(I==i)&(F[:,k]>.55)]).mean(1))),2) if ((I==i)&(F[:,k]>.55)).sum()>8 else None for i in range(N)])
for i in range(N): print('人',i+1,(I==i).sum(),'比',np.exp(np.median(E[I==i],0)).round(2),'係数の端',np.abs(C[6*i:6*i+6]).max().round(2))
json.dump({'poly':[C[6*i:6*i+6].round(3).tolist() for i in range(N)],'feat':C[36:].round(3).tolist(),'off':OFF},open(S+'frames/hall_feat.json','w'))
