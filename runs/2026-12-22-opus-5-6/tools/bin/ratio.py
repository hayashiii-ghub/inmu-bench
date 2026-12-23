"""同じ画素の色の比(動画/描画、一次の値)を出す: ratio.py コマ:描画jpg 名前:x,y[,描画x,描画y] …"""
import sys; import numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; n,p=sys.argv[1].split(':'); L=lambda m:np.asarray(Image.open(S+m).convert('RGB').resize((1914,1076)),float); a,b=L('f30h/%04d.jpg'%int(n)),L(p); lin=lambda v:np.where(v/255<=.04045,v/255/12.92,((v/255+.055)/1.055)**2.4); G={}
for q in sys.argv[2:]:
    k,c=q.split(':'); c=list(map(int,c.split(','))); f=lambda m,x,y:np.median(m[y-7:y+8,x-7:x+8].reshape(-1,3),0); v,w=f(a,*c[:2]),f(b,*(c[2:4] if len(c)>2 else c[:2])); r=lin(v)/np.maximum(lin(w),1e-4); G.setdefault(k,[]).append(r); print(n,k,c,'動画',v.astype(int),'描画',w.astype(int),'比',r.round(2))
for k,v in G.items(): print('  まとめ',k,np.exp(np.median(np.log(np.array(v)),0)).round(2))
