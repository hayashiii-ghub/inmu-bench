exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
S=open(ROOT.rstrip('/')+'/stage.js').read()
def between(a,b):
    i=S.index(a); j=S.index(b,i); return S[i:j]
old_blocks=between("  // 左の集合住宅と塔、白い建物","  // 手すりごしに見える家")
new_blocks="""  // 左の集合住宅: 棟3つと、日を受けた塔
  const flat = (az, e, w, c, plain) => { const d = 321, [x, z] = at(az, d); put(plain ? P : A, x, DOWN, z, wide(w, d), top(e, d) - DOWN, plain ? 13 : 12, -az * TAU / 360, c); };
  flat(-31.2, 1.87, 8.05, '#fff'); flat(-25.3, 1.81, 1.6, '#fff'); flat(-24.33, 1.54, .46, '#fff'); flat(-23.95, 1.16, .42, '#fff'); flat(-26.63, 1.87, 1.10, new THREE.Color(1.75, 2.0, 2.3), 1); flat(-26.53, 2.64, 1.13, new THREE.Color(.95, 1.08, 1.32), 1); flat(-26.48, 2.98, .70, new THREE.Color(1.25, 1.36, 1.55), 1);
  // 白い建物、奥の四角い建物、右の給水塔の列。[方位, 上端の仰角, 幅の角度, 距離, 色, 奥行き]
  for (const v of [[-27.04, -.53, 1.6, 120, '#7d7270'], [-19.38, .81, 2.1, 96, '#b9b6bd'], [-19.4, 0, 2.05, 90, '#5d5e66'], [-17.65, .48, 1.15, 95, '#aeabb0'], [-16.6, -.5, 3.2, 88, '#64666c'], [-10.46, .23, 1.45, 120, '#6b6164'], [-5.4, .03, 4.6, 140, '#70767e'], [-4.9, .22, 2.6, 143, '#7a8089'], [0, .77, 2.4, 160, '#85767a'], [-.6, 1.25, .66, 158, '#8a7c80'], [2.95, -.45, 3.6, 132, '#5f6064'], [2.64, .02, 1, 130, '#75696a'],
    [8.6, -1.0, 3.4, 230, '#666a72'], [12.6, -1.05, 3.6, 260, '#6c6e76'], [17.64, -.78, 3.3, 262, '#7c6f73'], [15.91, -.6, .5, 260, '#a39a9e'], [16.8, -.6, .5, 260, '#a39a9e'], [17.7, -.6, .5, 260, '#a39a9e'], [18.59, -.6, .5, 260, '#a39a9e'], [24.84, -.5, 1.1, 170, '#6e6166'], [27.6, -.72, 4, 180, '#72646a'], [23.96, -1.15, 3.1, 110, '#3c3f47'], [34, .1, 4, 140, '#6e7178'], [-38, .4, 3, 150, '#666a70'], [-46, .1, 4, 170, '#8a7472'], [-52, .3, 5, 150, '#6b6e74'], [41, -.4, 4, 180, '#8c7a78'], [47, -.2, 5, 170, '#70747c'], [53, .1, 4, 150, '#8a8486']]) block(...v);
"""
old_trees=between("  for (const [az, e, w, d, n, tone] of [[-21.9,","  const pole = ")
new_trees="""  for (const [az, e, w, d, n, tone] of [[-23.7, .92, 4.7, 60, 520], [-21.55, .97, 1.5, 61, 130], [-13.78, 1.05, 4.7, 52, 520], [-11.6, .83, 1.7, 53, 160], [-28.4, -.06, 2, 58, 150, .8], [-29.5, -3, 7, 34, 420, .7], [-24, -2.6, 6, 37, 380, .7], [-16.6, -3, 5.6, 38, 360, .7], [-19.6, -1.9, 4, 52, 260, .7], [18.6, -3.4, 4.4, 47, 300, .8], [21.8, -3.4, 4.6, 44, 300, .75], [25.6, -2.8, 5.4, 41, 320, .8], [31, -1.6, 7, 38, 340], [-38, -2.2, 9, 34, 420, .8], [39, -3, 8, 36, 380, .8], [-50, -2.6, 9, 34, 340, .8], [49, -3, 9, 38, 320, .8], [-60, 1.4, 11, 36, 320], [62, 1.2, 10, 36, 320]]) tree(...at(az, d), top(e, d), wide(w, d) / 2, n, tone);
"""
old_poles=between("  for (const v of [[22, .75, 92,","  const inst = (geo, mat, list) =>")
new_poles="""  for (const v of [[23.07, 1.37, 100, .26, 1.5], [23.6, 1.3, 104, .24, 1.5], [24.73, 2.99, 69, .1, .7], [12.6, -.3, 130, .2, 1.2], [15.2, -.7, 170, .2, 1.4], [-4.8, .5, 140, .14, .9], [6.6, -.1, 150, .18, 1.1], [-41, 1.5, 70, .26, 1.6], [44, 1.6, 70, .26, 1.6]]) pole(...v);
"""
edits({'stage.js':[
 ("function makeTown(scene) {\n","function makeTown(stage) {\n  const scene = new THREE.Group(); scene.matrixAutoUpdate = false; stage.add(scene);\n"),
 ("  const box = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), prism","""  // 集合住宅: 明るい手すり壁と暗い奥まりが、階ごとにくり返す
  const flats = patch(std('#fff', .9), 'flats', s => {
    s.vertexShader = 'varying vec3 vWp, vWn;\\n' + s.vertexShader.replace('#include <begin_vertex>', WP + ' vWn = normalize(mat3(instanceMatrix) * normal);');
    s.fragmentShader = BODY.NOISE + 'varying vec3 vWp, vWn;\\n' + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      vec2 t = normalize(vec2(-vWn.z, vWn.x) + 1e-5), q = vec2(dot(vWp.xz, t), vWp.y + 11.), cw = vec2(5.6, 2.95), f = fract(q / cw) * cw; float r = h1(floor(q / cw));
      float sill = smoothstep(1.05, .85, f.y) * smoothstep(-.02, .1, f.y), post = smoothstep(.42, .3, f.x), lamp = step(.55, r) * step(1.6, f.x) * step(f.x, 3.4) * step(1.2, f.y);
      diffuseColor.rgb = mix(vec3(.020, .028, .037) + vec3(.030, .036, .042) * lamp, vec3(.105, .130, .155), max(sill * (.75 + .25 * r), post * .55)) * step(abs(vWn.y), .3) + vec3(.06, .07, .08) * step(.3, abs(vWn.y));`);
  });
  const box = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), prism"""),
 ("  const B = [], R = [], leaf = [], P = [],","  const A = [], B = [], R = [], leaf = [], P = [],"),
 (old_blocks,new_blocks),(old_trees,new_trees),(old_poles,new_poles),
 ("inst(box, wall, B); inst(prism, tile, R);","inst(box, flats, A); inst(box, wall, B); inst(prism, tile, R);"),
 ("new THREE.Color('#10170c').lerp(new THREE.Color('#2f3b1f'), rand()).multiplyScalar(t)","new THREE.Color('#080c06').lerp(new THREE.Color('#2a2c18'), rand() ** 1.6).multiplyScalar(t)"),
 ("rail = std('#a89a8c', .5), base = std('#8f8579', .6)","rail = std('#7c716c', .42), base = std('#6f6660', .6)"),
 ("float puff = fbm(sp * vec2(1.7, 1.2) + 2.); c = c * vec3(1.035, 1.06, 1.135) * (1. + .13 * puff);","float big = fbm(sp * vec2(1.9, .62) + 2.), puff = fbm(sp * vec2(4.6, 1.5) + big * 1.5 + 7.); c = c * vec3(1.035, 1.06, 1.135) * (1. + .17 * smoothstep(-.05, .45, big + .5 * puff) - .10 * smoothstep(.0, -.45, big + .3 * puff));"),
 ("const ramp = (T, b) => { let k = 0; while (k < T.length - 2 && T[k + 1][0] <= b) k++; const [a, c] = [T[k], T[k + 1]]; return a[1] + (c[1] - a[1]) *","""/** 街だけは、塔・電柱・木立の位置から割り出したレンズで見せる。[拍, 画角の比, 左右の差(度), 上下の差(度)]。人の大きさに合わせたカメラのままだと、画面の端の建物が動画から大きくずれる */
const FAR = [[0, 1, 0, 0], [11.5, 1, 0, 0], [11.51, 1, .25, .89], [13.32, 1, .25, .89], [16.43, 1.037, .19, .12], [18.64, 1.064, .5, .82], [19.56, 1.064, .5, .82], [19.57, 1, 0, 0], [21.18, 1, 0, 0], [21.19, .925, 0, 0], [22.19, .934, 0, 0], [23.52, .958, .14, -.08], [25.74, .996, .57, -.13], [27.83, 1.02, .7, -.13], [27.84, 1, 0, 0], [31.82, 1, 0, 0],
  [31.83, .941, 1.86, 3.14], [31.94, .941, 1.86, 3.14], [33.27, .945, 1.3, 2.16], [33.6, .945, 1.3, 2.16], [33.61, .918, .18, -.05], [35.74, .918, .18, -.05], [35.75, .864, 1.35, .16], [36.82, .864, 1.33, .16], [38.59, .864, 1.12, -.44], [40.15, .864, 1.04, -.48], [42.14, .865, .94, .4], [43.91, .864, .91, .59], [47.46, .864, -.35, .69], [49.01, .9, .66, 1.74], [51.01, .879, -.69, 1.24], [51.92, .879, -.69, 1.24], [51.93, .952, .36, .68], [60, .952, .36, .68]];
const ramp = (T, b, i = 1) => { let k = 0; while (k < T.length - 2 && T[k + 1][0] <= b) k++; const [a, c] = [T[k], T[k + 1]]; return a[i] + (c[i] - a[i]) *"""),
 ("scene.add(sky); makeTown(scene);","scene.add(sky); const town = makeTown(scene);"),
 ("  const V = new THREE.Vector3();\n","  const V = new THREE.Vector3(), turn = (yaw, pitch) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(pitch * TAU / 360, yaw * TAU / 360, 0, 'YXZ')), shift = s => new THREE.Matrix4().makeTranslation(...cam.position.toArray().map(v => v * s));\n"),
 ("      near.visible = !linked && b >= 27.84 && b < 31.83;","      const [zoom, yaw, pitch] = linked ? [1, 0, 0] : [1, 2, 3].map(i => ramp(FAR, b, i)); town.matrix.copy(shift(1)).multiply(turn(view[3], view[4])).scale(V.set(zoom, zoom, 1)).multiply(turn(view[3] + yaw, view[4] + pitch).invert()).multiply(shift(-1)); town.matrixWorldNeedsUpdate = true;\n      near.visible = !linked && b >= 27.84 && b < 31.83;"),
 ],
 'dance.js':[
 ("[[-.058, .205, -.112], [1, -.75, .05], [-1, .03, -.22], [0, -1, .1], .2, .15, .1]","[[-.014, .205, -.114], [1, -.75, .05], [-1, .03, -.16], [0, -1, .1], .06, .15, .1]"),
 ("[[-.040, .212, -.110], [.316, -.454, .038], [-1, .03, -.22], [0, -1, .1], .2, .15, .1]","[[-.006, .212, -.112], [.316, -.454, .038], [-1, .03, -.16], [0, -1, .1], .06, .15, .1]"),
 ],
 'body.js':[
 ("shirt: '#b98d8d', gloss: .55","shirt: '#a07c80', gloss: .50"),
 ("shirt: '#5a0917', gloss: .43","shirt: '#480b18', gloss: .40"),
 ("{ suit: '#cdc4b8', sheen: '#dfd8cc', velvet: 0, lin: '#83775f', pipe: '#1a2026', shirt: '#032c40', gloss: .5, pants: '#cbc3b6'","{ suit: '#c0b8b0', sheen: '#d3ccc2', velvet: 0, lin: '#83775f', pipe: '#1a2026', shirt: '#021f30', gloss: .5, pants: '#c0b9b1'"),
 ("shirt: '#eceef3', gloss: .72","shirt: '#dfe1e7', gloss: .72"),
 ],
 })
s=open(ROOT.rstrip('/')+'/stage.js').read()
i=s.index('function makeTown'); j=s.index('// ───── 屋上 ─────',i); body=s[i:j]
k=body.rstrip().rfind('}'); body=body[:k]+'  return scene;\n'+body[k:]
open(ROOT.rstrip('/')+'/stage.js','w').write(s[:i]+body+s[j:])
