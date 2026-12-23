"""まとめて置き換える。1つでも合わなければ何も書かない。使い方: python3 ed.py <<<'[["file",[["前","後"],…]],…]' ではなく、edits(…) を exec で呼ぶ"""
import os
ROOT=os.environ.get('ED_BASE','/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/')
def edits(d):
    out={}; bad=[]
    for fn,reps in d.items():
        p=fn if fn.startswith('/') else ROOT+fn; s=open(p).read()
        for a,b in reps:
            n=s.count(a)
            if n!=1: bad.append((fn,n,a[:110])); continue
            s=s.replace(a,b)
        out[p]=s
    if bad:
        for x in bad: print('NG',x)
        raise SystemExit(1)
    for p,s in out.items(): open(p,'w').write(s)
    print('ok',len(out),'files')
