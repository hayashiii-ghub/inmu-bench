#!/bin/zsh
# 中央の人の顔の輪かくを、両目の間=64mm にそろえて 高さごとの左右の幅で比べる: contour.sh 秒...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=ct_$$; node shoot.mjs $d 1914x1076 "$@" | grep -v "エラーなし\|画面"; mkdir -p $d/r; i=0; for t in "$@"; do i=$((i+1)); cp $d/$(printf %03d $((i-1))).jpg $d/r/$(printf %04d $i).jpg; done; ../pose/face2 $d/r 1 $# > $d/r.jsonl 2>/dev/null
/usr/bin/python3 - $d "$@" <<'P'
import json,sys,math
d,*ts=sys.argv[1:]; V={}
for l in open('../pose/lm.jsonl'):
    j=json.loads(l); V[j['n']]=j['f']
R=[json.loads(l)['f'] for l in open(d+'/r.jsonl')]
def g(fs):
    f=max((f for f in fs if f['le'] and f['re']),key=lambda f:f['box'][2]); m=lambda q:(sum(p[0] for p in f[q])/len(f[q]),sum(p[1] for p in f[q])/len(f[q])); a,c=m('le'),m('re')
    if a[0]>c[0]: a,c=c,a
    D=math.hypot(c[0]-a[0],c[1]-a[1]); u=((c[0]-a[0])/D,(c[1]-a[1])/D); o=((a[0]+c[0])/2,(a[1]+c[1])/2); k=64/D
    return [(((p[0]-o[0])*u[0]+(p[1]-o[1])*u[1])*k,-(-(p[0]-o[0])*u[1]+(p[1]-o[1])*u[0])*k) for p in f['face']],f['conf'] if 'conf' in f else ''
for i,t in enumerate(ts):
    a,_=g(V[round(float(t)*30)+1]); b,_=g(R[i])
    print(t,'動画',' '.join(f'{x:.0f}@{y:.0f}' for x,y in a)); print(t,'描画',' '.join(f'{x:.0f}@{y:.0f}' for x,y in b))
P
rm -rf $d
