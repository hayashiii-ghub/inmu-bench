# 動画と描画の「細かさ」を比べる: 帯ごとの細かい模様の強さの比と、描画を何画素ぼかすと合うか
import sys,numpy as np; from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def lum(im): return np.asarray(im.convert('L'),float)
def bands(a):
    out=[]; p=Image.fromarray(a.astype('uint8'))
    for s in (.6,1.2,2.4,4.8): q=np.asarray(p.filter(ImageFilter.GaussianBlur(s)),float); r=np.asarray(p.filter(ImageFilter.GaussianBlur(s*2)),float); d=q-r; out.append(np.sqrt((d*d).mean()))
    d=a-np.asarray(p.filter(ImageFilter.GaussianBlur(.6)),float); return np.array([np.sqrt((d*d).mean())]+out)
for arg in sys.argv[1:]:
    f,n,box=arg.split(':'); b=[int(v) for v in box.split(',')]
    A=Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB').resize((1914,1076)).crop(b); B=Image.open(S+f).convert('RGB').resize((1914,1076)).crop(b); a=bands(lum(A)); r=[]
    for k in (0,.4,.6,.8,1,1.3,1.6): c=bands(lum(B.filter(ImageFilter.GaussianBlur(k)) if k else B)); r.append((k,(a/np.maximum(c,.01)).round(2).tolist()))
    print(n,box,'動画の強さ',a.round(1).tolist()); [print('   描画を',k,'ぼかすと 動画/描画 =',v) for k,v in r]
