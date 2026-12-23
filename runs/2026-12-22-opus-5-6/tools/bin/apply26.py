exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'face.js':[
 ("window.makeFace = (i, hair) => {","/** 三角形を [細かい面 | ひもとボタン | 粗い面] の順に並べる。大写しは前の2つ、遠目は後ろの2つ、影は粗い面だけを描く。頂点の計算が重く、全部を細かく描くと1コマの時間が倍になる */\nconst layered = (g, fine, trim, low) => { const F = fine.length, T = trim.length, L = low.length; g.setIndex(fine.concat(trim, low)); g.userData = { near: [0, F + T], far: [F, T + L], dark: L ? [F + T, L] : [0, F + T] }; return g; };\n/** 遠目かどうかは group.userData.far で決める */\nconst layer = (mesh, group) => { const g = mesh.geometry, d = g.userData; mesh.onBeforeShadow = () => g.setDrawRange(...d.dark); mesh.onBeforeRender = () => g.setDrawRange(...(group.userData.far ? d.far : d.near)); };\nwindow.makeFace = (i, hair) => {"),
 ("S = 168, R = 150, v = [], ix = [];","S = 168, R = 150, W = S + 1, v = [], ix = [], low = [];"),
 ("    if (a < R && b < S) { const k = a * (S + 1) + b; ix.push(k, k + 1, k + S + 1, k + 1, k + S + 2, k + S + 1); }","    if (a < R && b < S) for (const [list, d] of [[ix, 1], [low, 2]]) if (a % d + b % d === 0) { const k = a * W + b; list.push(k, k + d, k + d * W, k + d, k + d * W + d, k + d * W); }"),
 ("new THREE.Float32BufferAttribute(v, 3)); geo.setIndex(ix);","new THREE.Float32BufferAttribute(v, 3)); layered(geo, ix, [], low);"),
 ("const head = new THREE.Group(); head.add(m);","const head = new THREE.Group(); head.add(m); layer(m, head);"),
 ("window.FACE = { NAMES, FACES, KEYS, SKIN, earMat };","window.FACE = { NAMES, FACES, KEYS, SKIN, earMat, layered, layer };"),
 ],
 'body.js':[
 ("this.v = { aP: [], aN: [], aR: [], aQ: [] }; this.ix = []; this.n = 0; }","this.v = { aP: [], aN: [], aR: [], aQ: [] }; this.ix = []; this.trim = []; this.low = []; this.n = 0; }"),
 ("    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const k = at + j * (n + 1) + i; for (const [a, b, c] of [[k, k + 1, k + n + 1], [k + 1, k + n + 2, k + n + 1]]) this.ix.push(",
  "    const w = n + 1; for (const [list, d] of [[this.ix, 1], [this.low, n % 2 || m % 2 ? 1 : 2]]) for (let j = 0; j < m; j += d) for (let i = 0; i < n; i += d) { const k = at + j * w + i; for (const [a, b, c] of [[k, k + d, k + d * w], [k + d, k + d * w + d, k + d * w]]) list.push("),
 ("const k = at + i * (S + 1) + j; this.ix.push(k, k + 1, k + S + 1, k + 1, k + S + 2, k + S + 1); } }","const k = at + i * (S + 1) + j; this.trim.push(k, k + 1, k + S + 1, k + 1, k + S + 2, k + S + 1); } }"),
 ("const k = at + i * (S + 1) + j; this.ix.push(k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2); } } });","const k = at + i * (S + 1) + j; this.trim.push(k, k + S + 1, k + 1, k + 1, k + S + 1, k + S + 2); } } });"),
 ("g.setAttribute('position', g.attributes.aP); g.setIndex(this.ix); return g; }","g.setAttribute('position', g.attributes.aP); return FACE.layered(g, this.ix, this.trim, this.low); }"),
 ("o3.userData.fab = u.uFab.value; group.add(o3);","o3.userData.fab = u.uFab.value; FACE.layer(o3, group); group.add(o3);"),
 ("const R = 9, S = 18, v = [], ix = [];","const R = 9, S = 18, W = S + 1, v = [], ix = [], low = [];"),
 ("if (i < R && j < S) { const k = c * (R + 1) * (S + 1) + i * (S + 1) + j; ix.push(k, k + 1, k + S + 1, k + 1, k + S + 2, k + S + 1); } }\n  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix); return g;",
  "if (i < R && j < S) for (const [list, d] of [[ix, 1], [low, 3]]) if (i % d + j % d === 0) { const k = (c * (R + 1) + i) * W + j; list.push(k, k + d, k + d * W, k + d, k + d * W + d, k + d * W); } }\n  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); return FACE.layered(g, ix, [], low);"),
 ("o.frustumCulled = false; o.castShadow = o.receiveShadow = true; group.add(o);\n  }\n  update(W, E, h, k = .83) {","o.frustumCulled = false; o.castShadow = o.receiveShadow = true; FACE.layer(o, group); group.add(o);\n  }\n  update(W, E, h, k = .83) {"),
 ("  detail(px) { const u = this.hair.material.uniforms,","  detail(px) { this.group.userData.far = this.head.userData.far = px < 150; const u = this.hair.material.uniforms,"),
 ],
 'hall.js':[
 ("d = crew[f.L.who]; if (d) f.body.head = d.head; f.body.update(o, s.f, n);","d = crew[f.L.who]; if (d) f.body.head = d.head; f.body.update(o, s.f, n); f.body.group.userData.far = f.body.head.userData.far = rows < 1000;"),
 ],
 'sound.js':[
 ("note(b, .24, .9 * v, [150, 42], { type: 'sine' });","note(b, .24, .6 * v, [150, 42], { type: 'sine' });"),
 ("  return ac.startRendering();","  const tune = await ac.startRendering(), all = [0, 1].map(c => tune.getChannelData(c)); let top = 0; for (const c of all) for (const v of c) top = Math.max(top, Math.abs(v)); for (const c of all) for (let i = 0; i < c.length; i++) c[i] *= .9 / top;   // いちばん大きいところを .9 にそろえ、音割れを防ぐ\n  return tune;"),
 ],
 })
