#!/bin/zsh
# 顔（目印の点から決めた場所）と、決まった場所の色を 動画→描画 で並べる（sRGB）
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=tn_$$; T=(${=@:-22.3 26.13 5.1 10.2 24.0}); node shoot.mjs $d 1914x1076 $T | grep -v "エラーなし\|画面"
mkdir -p $d/r; i=0; for t in $T; do i=$((i+1)); cp $d/$(printf %03d $((i-1))).jpg $d/r/$(printf %04d $i).jpg; done; ../pose/face2 $d/r 1 $i > $d/r.jsonl 2>/dev/null
/usr/bin/python3 - $d $T <<'P'
import sys,json,math; from PIL import Image
d,*ts=sys.argv[1:]; V={}
for l in open('../pose/lm.jsonl'):
    j=json.loads(l); V[j['n']]=j['f']
R=[json.loads(l)['f'] for l in open(f'{d}/r.jsonl')]
BOX={'22.3':dict(空上=((960,60),)*2,空中=((1100,250),)*2,空下=((700,300),)*2,床手前=((700,1000),(640,1010)),床中=((960,760),)*2,床左=((100,900),)*2,壁=((60,700),(60,720)),笠木=((60,618),(60,650)),上着3=((806,480),(830,480)),ズボン3=((850,780),(870,780)),シャツ3=((944,520),)*2,上着2=((540,440),(600,440)),シャツ2=((650,440),(655,440)),上着4=((1210,440),(1200,440)),シャツ4=((1262,420),(1262,440)),上着5=((1470,440),(1470,440)),シャツ5=((1532,430),(1530,440)),ズボン5=((1590,620),(1480,650)),靴3=((1340,1000),(1130,1030))),
 '26.13':dict(空=((960,60),)*2,上着3=((640,900),(640,900)),シャツ3=((850,1000),(850,1030)),上着2=((60,850),(60,850)),シャツ2=((190,800),(200,800)),上着4=((1550,900),(1500,900)),シャツ4=((1700,900),(1700,950))),
 '5.1':dict(そで=((60,340),(60,330))),'10.2':dict(床=((1000,900),(1240,900)),街=((760,460),(1100,450)),木=((530,300),(640,310)),上着3=((880,560),(880,560)),シャツ3=((960,680),(960,700)),空=((700,60),(700,60))),'24.0':dict(空=((1080,100),)*2,床=((560,960),(620,1000)),上着3=((810,560),(810,560)),シャツ3=((930,560),(930,560)),上着4=((1230,560),(1230,560)),上着1=((160,640),(160,640)))}
def px(im,p,r=6):
    x,y=p; 
    if not(r<x<im.width-r and r<y<im.height-r): return None
    return im.crop((int(x-r),int(y-r),int(x+r+1),int(y+r+1))).resize((1,1),Image.BOX).getpixel((0,0))
def face(f):
    m=lambda q:(sum(p[0] for p in f[q])/len(f[q]),sum(p[1] for p in f[q])/len(f[q])); a,c=m('le'),m('re')
    if a[0]>c[0]: a,c=c,a
    k=math.hypot(c[0]-a[0],c[1]-a[1])/64; u=((c[0]-a[0])/k/64,(c[1]-a[1])/k/64); o=((a[0]+c[0])/2,(a[1]+c[1])/2); return o,k,lambda x,y:(o[0]+(u[0]*x+u[1]*y)*k,o[1]+(u[1]*x-u[0]*y)*k)
S=dict(額=(0,45),ほお左=(-42,-38),ほお右=(42,-38),鼻=(0,-34),口横=(-38,-72),あご=(0,-104),首=(0,-142))
for i,t in enumerate(ts):
    a=Image.open(f'../f30h/{round(float(t)*30)+1:04d}.jpg').convert('RGB'); b=Image.open(f'{d}/{i:03d}.jpg').convert('RGB')
    print('==',t,'  '.join(f'{n}:{px(a,v)}→{px(b,r)}' for n,(v,r) in BOX.get(t,{}).items()))
    G=[face(f) for f in R[i] if f['le'] and f['re']]
    for f in sorted(V[round(float(t)*30)+1],key=lambda f:-f['box'][2]):
        if not f['le'] or not f['re']: continue
        o,k,P=face(f); g=min(G,key=lambda g:math.hypot(g[0][0]-o[0],g[0][1]-o[1]),default=None)
        if not g or math.hypot(g[0][0]-o[0],g[0][1]-o[1])>70*k: continue
        r=max(2,int(5*k)); print('  顔 x%4d'%o[0],'  '.join(f'{n}:{px(a,P(*v),r)}→{px(b,g[2](*v),max(2,int(5*g[1])))}' for n,v in S.items()))
P
rm -rf $d
