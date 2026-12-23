exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
s=open(ROOT+'hall.js').read()
a=s.index("// ───── 出てくる人 ─────"); b=s.index("/** 食堂を作る。draw 側は")
s=s[:a]+open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/cast.js').read()+s[b:]
reps=[
 ("{ board = false, warm = 110, drag = .965 } = {}) => {","{ hold = 1, board = false, warm = 110, drag = .965 } = {}) => {"),
 ("k, i ? .5 : 0, y ? .5 : 0]); };","k, i < hold ? 0 : .5, y < hold ? 0 : .5]); };"),
 ("for (let k = W * 3; k < N * 3; k += 3) for (let m = 0; m < 3; m++) { const v","for (let k = hold * W * 3; k < N * 3; k += 3) for (let m = 0; m < 3; m++) { const v"),
 ("if (it % 2 === 0) for (let k = W * 3; k < N * 3; k += 3) {","if (it % 2 === 0) for (let k = hold * W * 3; k < N * 3; k += 3) {"),
 ("...((L.topPaint || neck) && { kind: 'top' + L.seed, paint: neck + (L.topPaint || ''), rough: .8, spec: .3 }) }));","...((L.topPaint || neck) && { kind: 'top' + L.seed, paint: neck + (L.topPaint?.(G.s.top.arc) || '') }) }));"),
 # 骨格: 肩幅を体に合わせ、立つ人の腰はひもの位置から下げる
 ("P = s.p || L.seat[0], side = qrot(qP, [1, 0, 0]);","P = s.p ? sub(s.p, qrot(qP, [0, .13, 0])) : L.seat[0], side = qrot(qP, [1, 0, 0]);"),
 ("const K = L.seat ? L.seat[1] : [mix1(P[0], s.foot?.[0] ?? P[0], .5), .47, P[2] + .02], A = L.seat ? L.seat[2] : [K[0], .09, P[2] - .01], gap = L.gap || .10;","const K = L.seat ? L.seat[1] : [P[0], P[1] * .55, P[2] + .02], A = L.seat ? L.seat[2] : [K[0], .09, P[2] - .01], gap = L.gap || .10, step = j => { const v = j ? s.wr : s.wl; return v ? [v[0], 0, v[1]] : [0, 0, 0]; };"),
 ("yaw: s.b[0], hem: s.hem };","yaw: s.b[0] };"),
 ("[g * (BONE.shoulder - .004) * w, .012 + .045 * smooth(r[1], -.05, .35), .035 * smooth(r[2], .2, .5)])","[g * (BONE.shoulder - .016) * w, .004 + .045 * smooth(r[1], -.05, .35), .035 * smooth(r[2], .2, .5)])"),
 ("o.Kj.push(mad(K, side, g * gap)); o.Aj.push(mad(A, side, g * gap));","o.Kj.push(add(mad(K, side, g * gap), mul(step(j), .5))); o.Aj.push(add(mad(A, side, g * gap * (L.shins ? .6 : 1)), step(j)));"),
 ("const play = act(L.keys), s = play(933), first = figure(s, L), short =","const play = act(L.keys), memo = [], pose = n => memo[n] ||= figure(play(n), L), short ="),
 ("const body = new Robed(scene, L, own || new THREE.Group(), first);","const body = new Robed(scene, L, own || new THREE.Group(), pose);"),
 ("f.body.update(o, s.f);","f.body.update(o, s.f, n);"),
]
bad=[(a[:80],s.count(a)) for a,_ in reps if s.count(a)!=1]
if bad: print('NG',*bad,sep='\n'); raise SystemExit(1)
for a,b in reps: s=s.replace(a,b)
open(ROOT+'hall.js','w').write(s); print('applied')
