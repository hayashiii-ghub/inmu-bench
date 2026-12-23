exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 ("line(q.x - .094, .0012) * step(2.8, vG.y);`","line(q.x - .094, .0012) * step(2.8, vG.y) * step(12., vG.x) * step(vG.x, 36.);`"),
 ("`c *= 1.38; cAO","`c *= 1.27; cAO"), ("'c *= 1.38; cS = .1;'","'c *= 1.72; cS = .1;'"),
 # 料理人の首: 立ちえりに収まる細さで、上は頭の下端を包む
 ("[[rib(.01), qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .100, .070], [mad(o.N, nd, .010), nx, nz, .068, .064], [mix(o.N, T, .45), nx, nz, .059, .060], [mix(o.N, T, .75), nx, nz, .059, .060], [T, nx, nz, .061, .063], [add(o.HC, qrot(o.qH, [0, -.03, -.014])), nx, nz, .05, .055]]",
  "(L.nape ? [[rib(.01), qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .080, .056], [mad(o.N, nd, .010), nx, nz, .054, .050], [mix(o.N, T, .45), nx, nz, .053, .053], [mix(o.N, T, .75), nx, nz, .057, .058], [add(o.HC, qrot(o.qH, [0, -.056, -.024])), nx, nz, .064, .066], [add(o.HC, qrot(o.qH, [0, -.026, -.028])), nx, nz, .060, .063]]\n      : [[rib(.01), qrot(o.qC, [1, 0, 0]), qrot(o.qC, [0, 0, 1]), .100, .070], [mad(o.N, nd, .010), nx, nz, .068, .064], [mix(o.N, T, .45), nx, nz, .059, .060], [mix(o.N, T, .75), nx, nz, .059, .060], [T, nx, nz, .061, .063], [add(o.HC, qrot(o.qH, [0, -.03, -.014])), nx, nz, .05, .055]])"),
 ("smoothstep(3.7, 4.1, vG.y + 1.0 * (back - .8)","smoothstep(4.05, 4.35, vG.y + .5 * (back - .8)"),
 ("n2(q * vec2(420., 60.))) * smoothstep(.50, .66, back)","n2(q * vec2(420., 60.))) * smoothstep(.40, .60, back)"),
 # 帽子は低めに、皿は動画の大きさに
 ("300, 15).scale(1, 1, 1.25), std(new THREE.Color('#e6ebf8').multiplyScalar(1.55), .85, { side: THREE.DoubleSide }), [0, .0165, -.012]","308, 22).scale(1, .85, 1.14), std(new THREE.Color('#e6ebf8').multiply(new THREE.Color(1.22, 1.29, 1.44)), .85, { side: THREE.DoubleSide }), [0, .0165, -.005]"),
 ("const disc = T.plate(); scene.add(disc);","const disc = T.plate(); disc.scale.setScalar(1.26); scene.add(disc);"),
 # 体の向き
 ("b: [-54, 0, 0], e: [1915","b: [-43, 0, 0], e: [1915"), ("b: [-52, 3, 0]","b: [-43, 3, 0]"), ("b: [-53, 9, 0]","b: [-46, 9, 0]"), ("b: [-60, 14, 0]","b: [-55, 14, 0]"),
 ("b: [-82, 0, 0]","b: [-78, 0, 0]"), ("b: [-76, 0, 0]","b: [-71, 0, 0]"), ("b: [-73, 0, 0]","b: [-67, 0, 0]"), ("b: [-68, 0, 0]","b: [-61, 0, 0]"), ("b: [-63, 0, 0]","b: [-55, 0, 0]"),
]})
