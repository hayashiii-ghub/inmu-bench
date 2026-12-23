exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 ("  put(new THREE.ShapeGeometry(wall), painted(WALL), 0, 0, WZ).castShadow = true;",
  "  const plaster = painted(WALL); put(new THREE.ShapeGeometry(wall), plaster, 0, 0, WZ).castShadow = true;\n  // 縦長の画面と、斜めから見たときに見える続きの壁。影は落とさない（壁の上を越えてくる光をさえぎると、料理人の明るさが変わる）\n  for (const [w, h, x, y] of [[26, 5.2, 0, 7.4], [6, 4.8, -10, 2.4], [6, 4.8, 10, 2.4]]) put(new THREE.PlaneGeometry(w, h), plaster, x, y, WZ);"),
 ("new THREE.PlaneGeometry(16, 12).rotateX(-Math.PI / 2), tiles","new THREE.PlaneGeometry(26, 12).rotateX(-Math.PI / 2), tiles"),
 ],
 'index.html':[
 ("    if (loud && !tune) { ctx = new AudioContext(); $('sound').disabled = true; tune = await makeSound(); $('sound').disabled = false; }\n    run();",
  "    if (loud && !tune) { ctx = new AudioContext(); $('sound').disabled = true; $('sound').textContent = '音を準備中'; tune = await makeSound(); $('sound').disabled = false; $('sound').textContent = '音を消す'; }\n    run();"),
 ],
 })
