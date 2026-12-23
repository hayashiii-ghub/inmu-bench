import json
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
# 胸: 最初の6コマは背中がわが見えるまで回し、えりの高さを動画に合わせる
load('bin/apply91.py')
rep("[[27.84, 73, 14, 6,","[[27.84, 90, 12, 4,"); rep("[28.25, 42, 18, 10,","[28.176, 66, 13, 5, 0, 0, 0, 26, -41, -12, 60, 2], [28.25, 50, 17, 9,"); rep("[28.545, 14.1,","[28.32, 36, 20, 12, 0, 0, 0, 31, -39, -16, 82, 3.5], [28.545, 14.1,")
open(S+'bin/apply91.py','w').write(s)
b=json.load(open(S+'shot/ba0.json')); b['x'][0:3]=[86,11,1.7]; json.dump(b,open(S+'shot/ba.json','w'))
load('shot/sideset0.mjs')
rep("return [r[0], ...a, ...v, ...r.slice(7)]; });","const d = NUDGE[r[0]] || [0, 0]; return [r[0], ...a, v[0] + d[0], v[1] + d[1], v[2], ...r.slice(7)]; });")
rep("// 胸からの首のずれ\n","// 胸からの首のずれ。NUDGE は、えりの見える高さを動画の505〜513コマで合わせた分(mm)\nconst NUDGE = { 27.84: [-28, 34], 28.028: [-28, 34], 28.176: [-15, 42], 28.25: [-14, 38], 28.32: [-13, 33], 28.545: [5, 8] };\n")
rep("src0[11] = ","nf.forEach(r => { if (r[0] < 28.75) r[1] = Math.round(r[1] * .62); }); nf.push([28.77, 5, -24, -5, 1, 0, 0, -44, -1, 14, 14, 45, 0]); nf.sort((a, b) => a[0] - b[0]);   // すぼめた口は、くちびるが厚くなる分だけ開きが小さい\nsrc0[11] = ")
open(S+'shot/sideset.mjs','w').write(s)
# 口
load('bin/apply92.py')
i=s.index("'face.js': [")+len("'face.js': [")
s=s[:i]+'''
 ("r.x = p.x * mix(1., mouthW / m.z, mw);", "r.x = p.x * mix(1., mouthW / m.z, mw); r.y = mouthY + (r.y - mouthY) * mix(1., mix(.52, .70, smoothstep(-.003, .003, r.y - mouthY)), close * pucker * mw);   // すぼめたくちびるは厚くなる"),
 ("r.z -= (pucker * .0125 - smile * .0035)", "r.z -= (pucker * .0125 * (1. + close * mix(-.26, .30, smoothstep(-.005, .003, r.y - mouthY))) - smile * .0035)"),'''+s[i:]
rep("smoothstep(.5, .85, smile)), close);","smoothstep(.5, .85, smile)), close); col = mix(col, mix(vec3(.040, .006, .006), vec3(.150, .030, .034), smoothstep(.098, .116, o.z)), close * smoothstep(.2, .6, pucker));")
rep("(.44 * fold +","(.44 * fold * (1. + pucker) +")
open(S+'bin/apply92.py','w').write(s)
# 街
load('bin/apply94.py')
a=s.index('haze = new THREE.Mesh('); e=s.index('town.add(haze);',a)
s=s[:a]+'''cloth = Object.assign(document.createElement('canvas'), { width: 1408, height: 432 }), ink = cloth.getContext('2d'), kept = seed; ink.scale(32, 32);   // 横顔の大写しで後ろにぼけて見える街。1mを32画素で描く
const block = (x, y, w, h, c) => { ink.fillStyle = c; ink.fillRect(x, y, w, h); };
for (let i = 0; i < 1100; i++) { const v = (i / 1100) ** .75, z = .5 + 2.1 * v, x = rand(-1, 44), y = 13 * v, w = z * rand(.7, 2), h = z * rand(.45, 1);
  if (rand() < (v < .14 ? .62 : .22)) { ink.fillStyle = pick(['#4b565c', '#566067', '#434d50', '#5b5e5c']); ink.beginPath(); ink.ellipse(x, y + h * .6, w * .7, h * .8, 0, 0, 7); ink.fill(); continue; }
  block(x, y, w, h * 1.5, pick(['#aaa5aa', '#bdb8bb', '#8d888e', '#7b767e', '#a0978f', '#c6c2c4', '#6d6870'])); block(x - .08 * z, y, w + .16 * z, h * .38, pick(['#5a5560', '#4c4850', '#6a5a54', '#54606a', '#78685f'])); for (let k = 0; k < 3; k++) block(x + w * (.12 + .3 * k), y + h * .62, w * .16, h * .32, '#4a4750'); }
block(25.6, 8.2, 15, 5, '#958c81'); block(31.8, 7.5, 5, 1.5, '#c4bfba'); block(29.6, 7.6, 1.9, 1.5, '#3c3231'); block(37.2, 11.2, 3, 1.8, '#c2bfc2'); block(27.4, 11.9, 1.2, 1.2, '#aeb0b8'); seed = kept;
ink.globalCompositeOperation = 'destination-out'; const fade = ink.createLinearGradient(0, 0, 0, 1.1); fade.addColorStop(0, '#000'); fade.addColorStop(1, '#0000'); ink.fillStyle = fade; ink.fillRect(0, 0, 44, 1.1);
const haze = new THREE.Mesh(new THREE.PlaneGeometry(44, 13.5), new THREE.MeshBasicMaterial({ map: Object.assign(new THREE.CanvasTexture(cloth), { colorSpace: THREE.SRGBColorSpace }), transparent: true, depthWrite: false, fog: false })); haze.position.set(0, -5.85, -30); '''+s[e:]
open(S+'bin/apply94.py','w').write(s)
