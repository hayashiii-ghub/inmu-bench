exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'stage.js':[
 # 電柱: 原点から測った値を、カメラから測った値に直す
 ("[[23.07, 1.37, 100, .26, 1.5], [23.6, 1.3, 104, .24, 1.5], [24.73, 2.99, 69, .1, .7],","[[22.2, 1.31, 104, .2, 1.4], [22.72, 1.24, 108, .18, 1.4], [23.41, 2.84, 72.6, .09, .7],"),
 ("new THREE.Color(1.75, 2.0, 2.3), 1)","new THREE.Color(1.3, 1.48, 1.7), 1)"),("new THREE.Color(.95, 1.08, 1.32), 1)","new THREE.Color(.66, .76, .92), 1)"),("new THREE.Color(1.25, 1.36, 1.55), 1)","new THREE.Color(.95, 1.03, 1.18), 1)"),
 ("vec3(.048, .061, .074), max(sill","vec3(.074, .092, .110), max(sill"),
 # 手すり
 ("function makeRoof(scene) {\n","// 動画の手すりは、カメラとほぼ同じ高さにあって横一線に写る。人に合わせたカメラは約30cm高いので、奥の角から左右の端へ少しずつ上げて同じ見え方にする\nconst RISE = .0205;\nfunction makeRoof(scene) {\n"),
 ("pipe = (r, y, over) => { put(g, new THREE.CylinderGeometry(r, r, L + over, 14), rail, L / 2, y, -.15).rotation.z = Math.PI / 2; };",
  "lift = x => RISE * (i === 0 ? x : i === 4 ? L - x : Math.hypot(ROOF[1][0], ROOF[1][1] - ROOF[0][1])), pipe = (r, y, over, up = () => 0) => { put(g, new THREE.CylinderGeometry(r, r, L + over, 14), rail, L / 2, y + up(L / 2), -.15).rotation.z = Math.PI / 2 + Math.atan2(up(L) - up(0), L); };"),
 ("pipe(.0235, 1.16, .04);","pipe(.0235, 1.16, .04, lift);"),
 ("posts.push([g, x]); for (let x = .05; x < L; x += .1) bars.push([g, x]);","posts.push([g, x, lift(x)]); for (let x = .05; x < L; x += .1) bars.push([g, x, lift(x)]);"),
 ("const inst = (geo, m, list, y) => {","const inst = (geo, m, list, y, tall) => {"),
 ("list.forEach(([g, x], i) => { g.updateMatrix(); o.setMatrixAt(i, M.makeTranslation(x, y, -.15).premultiply(g.matrix)); });","list.forEach(([g, x, up], i) => { g.updateMatrix(); if (!tall) up = 0; o.setMatrixAt(i, M.makeTranslation(x, y + up / 2, -.15).scale(new THREE.Vector3(1, tall ? 1 + up / tall : 1, 1)).premultiply(g.matrix)); });"),
 ("rail, bars, .85);","rail, bars, .85, .61);"),("rail, posts, .8);","rail, posts, .8, .72);"),
 ]})
