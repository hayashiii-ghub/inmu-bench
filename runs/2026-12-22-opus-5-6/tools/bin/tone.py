"""同じ画素の色を動画と描画で比べる: tone.py コマ "名前:x,y,r[,描画x,描画y]" … （中央値。倍率は明るさの一次の値どうし）"""
import sys; from PIL import Image
import statistics as st
S='/private/tmp/claude-501/s/787324840394/scratchpad/'; n=sys.argv[1]; A=Image.open(S+f'f30h/{int(n):04d}.jpg').convert('RGB'); B=Image.open(S+f'frames/mo_{n}.jpg').convert('RGB')
def med(im,x,y,r): p=[im.getpixel((min(1913,max(0,i)),min(1075,max(0,j)))) for i in range(x-r,x+r+1) for j in range(y-r,y+r+1)]; return tuple(round(st.median(q[k] for q in p)) for k in range(3))
L=lambda v:(v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4)
for q in sys.argv[2:]:
    k,c=q.split(':'); c=list(map(int,c.split(','))); a=med(A,*c[:3]); b=med(B,*(c[3:5] if len(c)>3 else c[:2]),c[2])
    print(f'{n} {k:14s} 動画{a} 描画{b}  倍率 '+' '.join('%.2f'%(L(x)/max(L(y),1e-4)) for x,y in zip(a,b)))
