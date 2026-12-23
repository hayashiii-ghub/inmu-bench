# 料理人の首・あご・耳・えりの色を、動画と描画の同じ画素で読む
import json,numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; D=json.load(open(S+'frames/map.json')); L=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
for n in (952,958,964,1010,1015,1024):
    a=Image.open(S+f'f30h/{n:04d}.jpg').convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(2)); b=Image.open(S+f'frames/strip/n{n}.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(2)); A,B=np.asarray(a,float),np.asarray(b,float)
    N=[p for p in D[str(n)] if p[2]==25]; F=[p for p in D[str(n)] if p[2]==15]
    if not N: print(n,'首なし'); continue
    r=[]; 
    for lab,P in (('首 上',[p for p in N if p[4]>3.0]),('首 中',[p for p in N if 1.8<p[4]<=3.0]),('首 下',[p for p in N if p[4]<=1.8]),('あごの角',[p for p in F if p[4]<-.075 and p[5]<.055])):
        if len(P)<20: r.append((lab,None)); continue
        y=np.array([p[1] for p in P]); x=np.array([p[0] for p in P]); r.append((lab,len(P),np.median(A[y,x],0).astype(int).tolist(),np.median(B[y,x],0).astype(int).tolist(),(np.median(L(A[y,x]/255),0)/np.median(L(B[y,x]/255),0)).round(2).tolist()))
    print(n,r)
