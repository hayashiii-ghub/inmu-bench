#!/bin/zsh
# 動画と描画の顔の目印を同じ物差し（両目の間=64mm）で比べる: facecmp.sh 秒...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=fc_$$; node shoot.mjs $d 1914x1076 "$@" | grep -v エラーなし; mkdir -p $d/r; i=0; for t in "$@"; do cp $d/$(printf %03d $i).jpg $d/r/$(printf %04d $((i+1))).jpg; i=$((i+1)); done
../pose/face2 $d/r 1 $# > $d/r.jsonl 2>/dev/null
/usr/bin/python3 - $d "$@" <<'P'
import json,sys
d,*ts=sys.argv[1:]; V={}; 
for l in open('../pose/lm.jsonl'): j=json.loads(l); V[j['n']]=j['f']
R={j['n']:j['f'] for j in map(json.loads,open(d+'/r.jsonl'))}
mean=lambda a:[sum(p[0] for p in a)/len(a),sum(p[1] for p in a)/len(a)]
def meas(f):
    a,c=mean(f['le']),mean(f['re'])
    if a[0]>c[0]: a,c=c,a
    D=((c[0]-a[0])**2+(c[1]-a[1])**2)**.5; k=64/D; u=((c[0]-a[0])/D,(c[1]-a[1])/D); m=[(a[0]+c[0])/2,(a[1]+c[1])/2]
    P=lambda p:(((p[0]-m[0])*u[0]+(p[1]-m[1])*u[1])*k,-(-(p[0]-m[0])*u[1]+(p[1]-m[1])*u[0])*k)
    Q={q:[P(p) for p in f[q]] for q in ('face','le','re','lb','rb','nose','ol','il')}; Y=lambda q:[p[1] for p in Q[q]]; X=lambda q:[p[0] for p in Q[q]]
    return m,D,dict(目の間px=D,位置x=m[0],位置y=m[1],あご=min(Y('face')),顔幅=max(X('face'))-min(X('face')),鼻下=min(Y('nose')),鼻幅=max(X('nose'))-min(X('nose')),口上=max(Y('ol')),口下=min(Y('ol')),口幅=max(X('ol'))-min(X('ol')),開き=max(Y('il'))-min(Y('il')),目高=(max(Y('le'))-min(Y('le'))+max(Y('re'))-min(Y('re')))/2,目幅=(max(X('le'))-min(X('le'))+max(X('re'))-min(X('re')))/2,眉=(max(Y('lb'))+max(Y('rb')))/2)
for i,t in enumerate(ts):
    n=round(float(t)*30)+1; A=[meas(f) for f in V.get(n,[]) if f['le'] and f['re']]; B=[meas(f) for f in R.get(i+1,[]) if f['le'] and f['re']]
    for m,D,q in sorted(A,key=lambda x:-x[1]):
        b=[x for x in B if ((x[0][0]-m[0])**2+(x[0][1]-m[1])**2)**.5<D*2.2]
        if not b: print(t,'描画側で顔が見つからない',f'({m[0]:.0f},{m[1]:.0f}) {D:.0f}px'); continue
        b=min(b,key=lambda x:(x[0][0]-m[0])**2+(x[0][1]-m[1])**2); print(t,' '.join(f'{k}:{v:.0f}/{b[2][k]:.0f}' for k,v in q.items()))
P
rm -rf $d
