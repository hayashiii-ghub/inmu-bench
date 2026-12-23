exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
p='/Users/hayashi/work/sandbox/2026-12-22/rooftop-dance/hall.js'; s=open(p).read()
def cut(a,b):   # a から b の手前までの今の文字列
    i=s.index(a); return s[i:s.index(b,i)]
E=[]
E.append((cut("  // ponytail: 低い目線の動画では皿が","  const set = (o, [x, , z], s = 1)"),
"""  // 皿はふちの角と内側に濃い線が1本ずつ入る
  const plate = () => { const p = new THREE.Group(), ring = (r, w, y) => new THREE.TorusGeometry(r, w, 6, 96).rotateX(Math.PI / 2).translate(0, y, 0); for (const [geo, m] of [[lathe([[0, .006], [.070, .006], [.086, .012], [.108, .0215], [.1290, .0284], [.1314, .0284], [.1316, .0268], [.108, .0180], [.088, .0085], [.071, .0020], [.069, 0], [0, 0]], 96), china], [ring(.1309, .0010, .0280), line], [ring(.1065, .0010, .0208), line]]) { const o = new THREE.Mesh(geo, m); o.castShadow = o.receiveShadow = true; p.add(o); } return p; };
"""))
E.append(("o.position.set(x, TOP, z); o.scale.set(s, s, s * DEPTH); g.add(o); return o; }","o.position.set(x, TOP, z); o.scale.setScalar(s); g.add(o); return o; }"))
E.append(("greens = (p, r) => {","greens = (p, r, h = 1, tint = 1) => {"))
E.append(("y = .010 + .026 * (1 - (k / r) ** 2) * rand(.45, 1), h = rand(0, TAU), L = rand(.010, .020)","y = .010 + .026 * h * (1 - (k / r) ** 2) * rand(.45, 1), w = rand(0, TAU), L = rand(.010, .020)"))
E.append(("new THREE.Vector3(Math.cos(t) * k + Math.cos(h) * L * a + rand(-.004, .004), y - .004 * a * a + rand(-.002, .003), (Math.sin(t) * k + Math.sin(h) * L * a) * DEPTH)","new THREE.Vector3(Math.cos(t) * k + Math.cos(w) * L * a + rand(-.004, .004), y - .004 * a * a + rand(-.002, .003), Math.sin(t) * k + Math.sin(w) * L * a)"))
E.append((".multiplyScalar(rand(.6, 1.05)); pos.push",".multiplyScalar(rand(.6, 1.05) * tint); pos.push"))
E.append((cut("  goblet(P(588, 0, -.07));","  const bowl = (p, s, h)"),
"""  // 位置と大きさは、動画の940コマと1018コマの画素から机の面へ逆算した
  goblet([-.672, 0, -.131]); goblet([-.696, 0, -.42]); goblet([.663, 0, -.24]);
  for (const [x, z, s] of [[-.842, -.335, .84], [-.572, -.51, .85], [-.004, -.50, .91], [.052, -.23, .94], [.817, -.27, .89]]) set(plate(), [x, 0, z], s);
  greens([-.832, 0, -.335], .050); lump([.046, .022, .040], '#a08a2c', '#6a6420', .10, 5).position.set(-.832, TOP + .016, -.335); greens([-.010, 0, -.50], .064, .5, .5); greens([.826, 0, -.27], .044); lump([.038, .020, .034], '#a08a2c', '#6a6420', .10, 5).position.set(.826, TOP + .016, -.27);
"""))
E.append(("o.scale.set(s, h, s * 1.25); return o; }; bowl(P(708, 0, -.16), .92, .90); bowl(P(827, 0, -.17), .84, .62);","o.scale.set(s, h, s); return o; }; bowl([-.471, 0, -.255], .95, .93); bowl([-.250, 0, -.273], .84, .62);"))
E.append((cut("  bread(P(826, 0, -.19)","  return { plate, goblet"),
"""  bread([-.2505, 0, -.265], [.056, .042, .048], .052, '#ecd3a0', '#b9743a'); bread([-.293, 0, -.262], [.029, .030, .030], .062, '#ecd3a0', '#c08040'); bread([.092, 0, -.215], [.048, .034, .044], .026, '#f0c878', '#c07a30'); bread([.0037, 0, -.215], [.032, .027, .031], .021, '#eab868', '#b5682a');
  lump([.020, .015, .020], '#7a2f14', '#3d1006', .10, 5, { roughness: .22 }).position.set(.046, TOP + .016, -.188);
  fork(-.879, -.224, .03, 1); fork(-.695, -.55, 1.30, -1); fork(-.417, -.545, 1.30, -1); fork(-.133, -.547, 1.77, -1); fork(.158, -.54, 1.85, -1); fork(.869, -.15, Math.PI + .02, 1);
"""))
E.append(("  const P = (u, v, z) => px(940, u, v, z), fork = (x, z, a, flip = 1)","  const fork = (x, z, a, flip = 1)"))
E.append(("steel = std('#2c2b29', .55, { metalness: .6 })","steel = std('#4a4845', .95)"))
E.append(("china = std('#c6c5c1', .34)","china = std('#c6c5c1', .6)"))
E.append((cut("t = A.clone().lerp(B, clamp(.5 + .5 * y","c.push(t.r"),"t = A.clone().lerp(B, clamp(.34 + .45 * y + .5 * n + .4 * m, 0, 1)); "))
# 落ちる皿
E.append((cut("[995, 958, 650, -.61","]);\n  const bowlAt"),
"[995, 958, 663, -.61, 0, .73, -.68], [997, 960, 697, -.56, -.037, .985, -.16], [999, 962, 702, -.54, .157, .978, -.12], [1001, 961, 700, -.53, .19, .98, 0], [1002, 957, 709, -.52, .155, .985, 0], [1003, 958, 714, -.51, .13, .99, -.03], [1004, 958, 718.5, -.50, .045, .989, -.13], [1005, 959, 718.5, -.50, .045, .989, -.13], [1006, 956, 722, -.50, .02, .99, -.12], [1008, 957, 725, -.50, .01, .99, -.08], [1012, 954.5, 735.8, -.50, 0, 1, 0]"))
E.append(("scene.add(disc); disc.children[0].material = T.china.clone();","scene.add(disc); for (const o of disc.children) o.position.y = -.008; disc.children[0].material = T.china.clone();"))
E.append(("const [p, up] = discAt(Math.min(n, 1006)); stand(disc, [n >= 1006 ? [p[0], TOP + .024, p[2]] : [p[0], Math.max(p[1], TOP + .024), p[2]], up]); disc.scale.setScalar(mix1(1.08, .97, smooth(n, 994, 1004)));","const [p, up] = discAt(Math.min(n, 1012)); stand(disc, [[p[0], Math.max(p[1], TOP + .012), p[2]], up]); disc.scale.setScalar(mix1(1.08, .985, smooth(n, 994, 1004))); disc.children[0].material.emissiveIntensity = mix1(1, .3, smooth(n, 1003, 1012));"))
E.append(("const rest = px(966, 874, 692, -.56), cup = T.goblet(rest, .88)","const rest = [-.164, TOP, -.47], cup = T.goblet(rest, .88)"))
# 布の面
E.append((".replace('#include <emissivemap_fragment>', `float back = 0.;",".replace('#include <aomap_fragment>', '#include <aomap_fragment>\\nreflectedLight.directDiffuse = mix(reflectedLight.directDiffuse, diffuseColor.rgb * vec3(.80, .77, .72), .42 * smoothstep(.01, -.02, vQ.y));')\n      .replace('#include <emissivemap_fragment>', `float back = 0.;"))
E.append(("[958, 890, 662, -.58, 0, 1, 0], [966, 874, 692, -.56, 0, 1, 0]","[958, 890, 664, -.55, 0, 1, 0], [966, 869.1, 699.4, -.47, 0, 1, 0]"))
edits({'hall.js':E})
