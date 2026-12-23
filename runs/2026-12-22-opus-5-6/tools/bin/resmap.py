# 広げた顔の、動画/描画 の明るさの比の地図（赤=描画が暗すぎる 青=描画が明るすぎる）と、横の断面
import sys,numpy as np; from PIL import Image
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; T=[]; 
for i in sys.argv[2:]:
    v,r=np.load(S+f'frames/unwrap_{i}.npy'); ok=(v.min(-1)>.004)&(r.min(-1)>.004); l=lambda a:np.log(np.maximum(a@[.3,.6,.1],1e-3)); d=np.where(ok,l(v)-l(r),0); c=np.clip(d/.9,-1,1); im=np.ones((190,150,3))*255; im[...,1]=255*(1-np.abs(c)); im[...,0]=np.where(c>0,255,255*(1+c)); im[...,2]=np.where(c<0,255,255*(1-c)); im[~ok]=0; T.append(Image.fromarray(im.astype('uint8')).resize((465,589),Image.BICUBIC))
    for y in (18,9,-10,-25,-44,-55,-67,-76,-90): 
        k=60-y; row=lambda a:[round(float(np.mean(l(a)[k-1:k+2,75+x-1:75+x+2])),2) if ok[k,75+x] else None for x in (0,5,10,15,20,28,36,44,52,60)]; print('人',i,'y',y,'動画',row(v),'描画',row(r)) if i in '346' else 0
W=Image.new('RGB',(468*len(T),589)); [W.paste(t,(k*468,0)) for k,t in enumerate(T)]; W.save(S+sys.argv[1],quality=92)
