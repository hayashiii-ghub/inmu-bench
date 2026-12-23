# リグの骨格を動画のコマへ重ねる: ovr.py out.jpg cols cellw t...   （joints.json と cam_*.npz を使う）
import sys,json,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont
out,cols,cw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]
J=np.array(json.load(open('joints.json'))); cams={}
for f in glob.glob('cam_*.npz'):
    z=np.load(f)
    for k,n in enumerate(z['n']): cams[int(n)]=(z['C'][k],float(z['yaw'][k]),float(z['pit'][k]),float(z['f']),f[4:-4])
B=[(0,1),(0,2),(2,4),(1,3),(3,5),(0,6),(1,7),(6,7),(6,8),(8,10),(7,9),(9,11),(12,13),(12,14),(13,15),(14,16)]
col=['#30ff60','#ff40a0','#40c0ff','#ffd000','#ffffff']; ch=cw*720//1280
F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',max(11,cw//30))
sheet=Image.new('RGB',(cols*cw,-(-len(ts)//cols)*ch))
for i,t in enumerate(ts):
    n=round(t*30)+1; im=Image.open(f'../f30/{n:04d}.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    if n in cams:
        C,y,p,f,s=cams[n]; q=J[n-124]-C; x=q[...,0]*np.cos(y)-q[...,2]*np.sin(y); z=q[...,0]*np.sin(y)+q[...,2]*np.cos(y)
        Y=q[...,1]*np.cos(p)+z*np.sin(p); Z=-q[...,1]*np.sin(p)+z*np.cos(p); dd=-Z; u=640+f*x/np.maximum(dd,.05); v=360-f*Y/np.maximum(dd,.05)
        for k in range(5):
            for a,b in B:
                if dd[k,a]>.1 and dd[k,b]>.1: d.line([u[k,a],v[k,a],u[k,b],v[k,b]],fill=col[k],width=4)
            for a in (4,5):
                if dd[k,a]>.1: d.ellipse([u[k,a]-7,v[k,a]-7,u[k,a]+7,v[k,a]+7],outline='red',width=3)
    else: s='?'
    im=im.resize((cw,ch)); d=ImageDraw.Draw(im); tx=f'{s} {t:.2f}s b{((n-1)/30-4.189)*133/60:.2f}'
    d.rectangle([0,0,len(tx)*cw//49+6,cw//24],fill='black'); d.text((3,0),tx,fill='yellow',font=F); sheet.paste(im,((i%cols)*cw,(i//cols)*ch))
sheet.save(out,quality=88)
