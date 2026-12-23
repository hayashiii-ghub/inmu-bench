#!/bin/zsh
# 5人それぞれの顔の輪かく（両目の間=64mm、左右の平均の半幅）を、高さごとに 動画/描画 で比べる: jaw.sh コマ...
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=jw_$$; T=(); for n in "$@"; do T+=($(( (n-1)/30.0 ))); done; node shoot.mjs $d 1914x1076 $T | grep -v "エラーなし\|画面"; mkdir -p $d/r; i=0; for t in "$@"; do i=$((i+1)); cp $d/$(printf %03d $((i-1))).jpg $d/r/$(printf %04d $i).jpg; done; ../pose/face2 $d/r 1 $# > $d/r.jsonl 2>/dev/null
/usr/bin/python3 - $d "$@" <<'P'
import json,sys,math,collections
d,*ns=sys.argv[1:]; V={}
for l in open('../pose/lm.jsonl'):
    j=json.loads(l); V[j['n']]=j['f']
R=[json.loads(l)['f'] for l in open(d+'/r.jsonl')]; H=[-10,-25,-40,-55,-70,-80,-90,-100,-108]
def g(f):
    m=lambda q:(sum(p[0] for p in f[q])/len(f[q]),sum(p[1] for p in f[q])/len(f[q])); a,c=m('le'),m('re')
    if a[0]>c[0]: a,c=c,a
    D=math.hypot(c[0]-a[0],c[1]-a[1]); u=((c[0]-a[0])/D,(c[1]-a[1])/D); o=((a[0]+c[0])/2,(a[1]+c[1])/2); k=64/D
    P=[(((p[0]-o[0])*u[0]+(p[1]-o[1])*u[1])*k,-(-(p[0]-o[0])*u[1]+(p[1]-o[1])*u[0])*k) for p in f['face']]; b=min(range(len(P)),key=lambda i:P[i][1])
    def at(s,h):
        s=sorted(s,key=lambda p:p[1])
        for p,q in zip(s,s[1:]):
            if p[1]<=h<=q[1]: return p[0]+(q[0]-p[0])*(h-p[1])/max(q[1]-p[1],1e-6)
    r=[]
    for h in H:
        x,y=at(P[:b+1],h),at(P[b:],h); r.append((x-y)/2 if x is not None and y is not None else None)
    return o,D,r+[P[b][1]]
A=collections.defaultdict(lambda:([],[]))
for i,n in enumerate(ns):
    v=sorted([g(f) for f in V[int(n)] if f['le'] and f['re']],key=lambda q:q[0][0]); r=[g(f) for f in R[i] if f['le'] and f['re']]
    if len(v)!=5: print(n,'動画で',len(v),'人'); 
    for k,q in enumerate(v):
        c=[x for x in r if math.hypot(x[0][0]-q[0][0],x[0][1]-q[0][1])<q[1]*2.2]
        if c and len(v)==5: b=min(c,key=lambda x:math.hypot(x[0][0]-q[0][0],x[0][1]-q[0][1])); A[k][0].append(q[2]); A[k][1].append(b[2])
M=lambda L:' '.join('%4.0f'%(sum(x)/len(x)) if x else '   -' for x in ([v[i] for v in L if v[i] is not None] for i in range(len(H)+1)))
print('高さ     ',' '.join('%4d'%h for h in H),' あご')
for k in sorted(A): print(f'人{k+1} 動画 ',M(A[k][0]),f'({len(A[k][0])})'); print(f'    描画 ',M(A[k][1]))
P
rm -rf $d
