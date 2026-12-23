# 広げた顔で、眉と目の線の高さ・太さ・濃さを列ごとに読む（mm、自然対数の明るさ）
import numpy as np
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
for i in (2,3,4,6):
    A=np.load(S+f'frames/unwrap_{i}.npy')
    for nm,a in (('動画',A[0]),('描画',A[1])):
        l=np.log(np.maximum(a@[.3,.6,.1],1e-3)); ok=a.min(-1)>.004; out=[]
        for lo,hi,tag in ((9,34,'眉'),(-8,8,'目')):
            row=[]
            for x in (12,16,20,25,30,35,40,45,50):
                c=np.mean([l[:,75+x+d] for d in (-1,0,1)],0); ks=[60-y for y in range(hi,lo-1,-1)]; v=c[ks]
                if not ok[ks,75+x].all(): row.append('--'); continue
                m=int(np.argmin(v)); base=max(v[:m+1].max(),-9); half=(v.min()+base)/2; w=int((v<half).sum()); row.append(f'{hi-m}:{v.min():.1f}/{base-v.min():.1f}w{w}')
            out.append(tag+' '+' '.join(row))
        print('人',i,nm,' | '.join(out))
