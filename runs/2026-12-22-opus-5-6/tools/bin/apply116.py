# 料理人: えりを前で低く重ねる、もみあげの縁をやわらかく、帽子の後ろを頭に沿わせる、耳を前へ、歯の白さ
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
H=open(ROOT+'hall.js').read(); i=H.index("{ face: 5,"); j=H.index("\n  {",i) if "\n  {" in H[i:] else H.index("\n];",i); j=min(j,H.index("\n];",i)); K0=H[i:j]; k=K0.index('keys: ['); K1=K0[k:K0.index('keys: [',k+5)]
T0=[(933,11),(958,11),(964,5),(1000,12),(1010,28),(1015,27),(1024,16),(1027,14)]
def ip(n):
    for (a,x),(b,y) in zip(T0,T0[1:]):
        if a<=n<=b: return x+(y-x)*(n-a)/(b-a)
def back(m):   # 首とえりは、動画では描画より左にある。[コマ→ずらす画素]
    n=int(m.group(1)); d=ip(n); return re.sub(r'c: \[(\d+(?:\.\d+)?)',lambda c:f'c: [{float(c.group(1))-d:.0f}',m.group(0))
K1n=re.sub(r'\[(\d{3,4}), \{[^}]*\}\]',back,K1);
HEAD={946:('-46, 1, 2.5','1671, 251'),952:('-43, 1.5, 2.5',None),958:('-40, 2, 2.5','1478, 221'),964:('-41, 3.5, 1','1441, 210'),968:('-73, 6, 1','1378, 224'),1008:('-92, 5, 0','1390, 193'),1010:('-79, 4.5, -1','1413, 176'),1013:('-71, 3.5, -.5','1445, 169'),1015:('-65, 3, 0','1462, 163'),1020:('-58, 2.5, .5','1500, 154'),1024:('-54, 2, .7','1533, 148'),1027:('-51, 2, 1','1550, 145')}   # 目・鼻・耳・あごの位置から解いた頭の向きと両目の間
FACE_={933:'2, 14, 0, -1, 1, 0, 20, 0, 2, 22, 22',968:'2, 14, 0, -1, 1, 0, 20, 0, 2, 22, 22'}   # 前半は口角が低い
HEAD[933]=('-48, 1, 2.5',None); HEAD[1000]=('-107, 5, 0','1341, 226'); HEAD[1004]=('-101, 4, 0','1366, 208'); HEAD[1006]=('-97, 4, 0','1382, 199'); HEAD[940]=(None,'1777, 244')
for n,(hh,e) in HEAD.items():
    m=re.search(r'\[%d, \{([^}]*)\}\]'%n,K1n); b=m.group(1); b2=b if not hh else re.sub(r'\bh: \[[^\]]*\]',f'h: [{hh}]',b) if re.search(r'\bh: \[',b) else re.sub(r'(\be: \[[^\]]*\])',lambda q:q.group(1)+f', h: [{hh}]',b)
    if e: b2=re.sub(r'\be: \[\s*[\d.]+, [\d.]+',f'e: [{e}',b2)
    if n in FACE_: b2=re.sub(r'\bf: \[[^\]]*\]',f'f: [{FACE_[n]}]',b2) if re.search(r'\bf: \[',b2) else b2+f', f: [{FACE_[n]}]'
    assert b2!=b,n; K1n=K1n.replace(m.group(0),f'[{n}, {{{b2}}}]')
print('料理人のえりのキー',K1.count(' c: ['),'個中',sum(a!=b for a,b in zip(re.findall(r'c: \[\d+',K1),re.findall(r'c: \[\d+',K1n))),'個をずらす')
edits({
 'face.js': [
  ("vec3(.200, .140, .115) * mix(1., .5, smoothstep(.36, .92, abs(e.x + .04))), uHall);", "vec3(.200, .140, .115) * mix(1., .35, fade) * mix(1., .5, smoothstep(.36, .92, abs(e.x + .04))), uHall);"),
  ("vec3(.060, .036, .027), .50 * uHall);", "vec3(.060, .036, .027), .50 * uHall * (1. - .9 * fade));"),
  ("out_ = smoothstep(1.22, .96, abs(e.x)),", "out_ = smoothstep(1.22 + .60 * fade * step(0., e.x), .96 + .10 * fade * step(0., e.x), abs(e.x)),"),
  ("* (1. - .7 * max(close, .6 * mild) * lips);", "* (1. - max(.7 * max(close, .6 * mild), .85 * uHall) * lips);"),
  ("max(max(p.y - m.x, m.y - p.y), 0.))), .007) * step(.06, p.z);", "max(max(p.y - m.x, m.y - p.y), 0.))), .007 + .008 * fade) * step(.06, p.z);"),
  ("lipU: .0102, lipD: .0122, brow0: .0150", "lipU: .0120, lipD: .0122, brow0: .0150"),
  ("sc * mix(uScalp.x, 1., .7 * uHall));", "sc * mix(uScalp.x, 1., .7 * uHall) * (1. - .19 * fade * smoothstep(1.9, 1.4, abs(ha))));"),
  ("brow0: .0150, brow1: .0184, brow2: .0140, browP: .55", "brow0: .0115, brow1: .0205, brow2: .0190, browP: .55"),
  ("eyeU: .0035, eyeD: .0026, noseY: -.0410", "eyeU: .0035, eyeD: .0036, noseY: -.0410"),
  ("hR = .28; hSpec = 1.; col *= mix(1., .62, smoothstep(.0, .012, t)); }", "hR = .28; hSpec = mix(1., .2, uHall); col *= mix(1., .62, smoothstep(.0, .012, t)); }"),
  ("* (1. - .5 * lips); hR = .52", "* (1. - mix(.5, .9, uHall) * lips); hR = .52"),
  ("keen mild browX'.split(' ')", "keen mild browX fade back'.split(' ')"),
  ("mild: 0, browX: 0, brow0: .0189,", "mild: 0, browX: 0, fade: 0, back: 0, brow0: .0189,"),
  ("* mix(1., 2.4, uHall)), uScalp.y);", "* mix(1., 2.4 - 1.3 * fade, uHall)), uScalp.y);"),
  ("float head(vec3 p) {", "float head(vec3 p) {\n  if (p.z < 0.) p.z *= 1. + back;   // 後頭部の奥行きを縮める"),
  ("ear: .80, earY: .011, earZ: .010, brown: 0,", "ear: .84, earX: .0790, earY: .009, earZ: .027, foreZ: -.003, fade: 1, back: .39, brown: 0,"),
  ("faceW: .985, jawW: .86, jawY: .008, chinW: .90, chinY: -.1090, eyeU: .0035,", "faceW: 1.03, jawW: .92, jawY: .008, chinW: .90, chinY: -.1090, eyeU: .0035,"), ("noseW: .0207, noseZ: .107, mouthW: .0243, cheekT: .9,", "noseW: .0207, noseZ: .112, mouthW: .0252, cheekT: .9,"),
  ("mix(1., .95, uHall) * mix(smoothstep(", "mix(vec3(1.), vec3(.56, .50, .46), uHall) * mix(smoothstep("),
 ],
 'hall.js': [
  ("const COLLAR = [[.046, .078, .092, -.078, .088], [.062, .067, .104, -.074, .074], [.080, .061, .117, -.073, .068], [.096, .058, .129, -.073, .066], [.094, .053, .127, -.068, .061]];",
   "const COLLAR = [[.020, .075, .085, -.086, .088, 0], [.032, .064, .100, -.082, .076, .008], [.046, .054, .113, -.079, .066, .014], [.059, .046, .124, -.076, .060, .016], [.055, .041, .121, -.071, .055, .016]];   // 最後の数は、肩の側で持ち上がる高さ"),
  ("X(o.qC, a), .05 + .02 * i));", "X(o.qC, a), -.10)); if (L.collar) COLLAR.forEach((r, i) => { for (let j = 0; j <= 28; j++) G.put('collar', i, j, add(G.get('collar', i, j), qrot(o.qC, [0, r[5] * Math.sin(-.10 + (TAU + .20) * j / 28) ** 2, .0045 * smooth(j, 21, 25)]))); });   // 前は左を上に重ねる"),
  ("ring('top', 4 + i, add(rib(yf, zf * trim(i)", "ring('top', 4 + i, add(rib(yf - (i > 5 ? (L.dip || 0) * (i > 6 ? 1 : .6) : 0), zf * trim(i)"), ("collar: true, throat: .070,", "collar: true, dip: .022, throat: .070,"),
  ("f.cap.position.set(...o.HC);", "f.cap.position.set(...add(o.HC, qrot(o.qH, mul([0, -.012, .006], f.L.face === 5 ? smooth(n, 996, 1003) : 0))));"),   # 動画では、振り向いたあと帽子が約1.2cm深くなる
  ("line: [L.face === 5 ? .066 : .070, L.face === 5 ? .063 : .068, L.face === 5 ? .054 : .058, .040, .026, .010, -.008, -.020, -.026, L.face === 5 ? -.070 : -.056, L.face === 5 ? -.095 : -.070]", "line: L.face === 5 ? [.066, .056, .031, -.010, -.019, -.023, -.024, -.024, -.026, -.070, -.095] : [.070, .068, .058, .040, .026, .010, -.008, -.020, -.026, -.056, -.070]"),
  ("neckTint: [.95, .97, 1.05],", "neckTint: [1.08, 1.08, 1.02],"),
  ("smoothstep(.40, .50, back)); }`", "smoothstep(${L.stand ? '.30, .42' : '.40, .50'}, back)); }`"),
  ("own.add(...ears(L.face));", "{ const e = ears(L.face); if (L.ear) e.forEach(o => o.material.color.multiply(new THREE.Color(...L.ear))); own.add(...e); }"), ("collar: true, dip: .022,", "collar: true, dip: .022, ear: [1.45, 1.36, 1.22],") if False else ("nape: true, seed: 9.1,", "nape: true, ear: [1.45, 1.36, 1.22], seed: 9.1,"),
  ("wool(L.top, { folds: [.0008, .002, .002], lin: L.top }));", "wool(L.top, { folds: [.0008, .002, .002], weave: 0, lin: L.top }));"),
  (K1, K1n),
  ("[[-.066, .052, .067], [-.030, .058, .067]].map(([y, a, d]) => [add(o.HC, qrot(o.qH, [0, y, -.022])),", "(L.stand ? [[-.066, .050, .052], [-.022, .040, .036]] : [[-.066, .052, .067], [-.030, .058, .067]]).map(([y, a, d]) => [add(o.HC, qrot(o.qH, [0, y, L.stand ? -.010 : -.022])),"),
  ("d, a])", "d, a])") if False else ("smoothstep(3.10, 3.34, vG.y + 2.4 * (back - 1.) + .06 * n2(", "smoothstep(2.80, 3.25, vG.y + 2.4 * (back - 1.) + .03 * n2("),
  (".scale(1.05, .85, 1.20), q = cap", ".scale(.97, .85, 1.20), q = cap"),
  ("q.setZ(i, q.getZ(i) * (1 + .098 * k) - .0098 * k);", "const w = Math.max(0, -q.getZ(i) / .1); q.setXYZ(i, q.getX(i) * (1 - .17 * k * w * w), q.getY(i), q.getZ(i) * (1 + .016 * k - .05 * k * w));"),
  (".85, { side: THREE.DoubleSide }), [0, .012, .007], [-.64, 0, 0]]);", ".85), [0, .0058, .0096], [-.703, 0, 0]], [cap, new THREE.MeshBasicMaterial({ color: '#0b0705', side: THREE.BackSide }), [0, .0058, .0096], [-.703, 0, 0]]);"),
 ]})
