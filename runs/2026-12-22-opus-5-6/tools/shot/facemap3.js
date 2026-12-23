const WHO = __WHO__;
(async () => {
  const T = THREE, W = innerWidth, H = innerHeight, cam = new T.PerspectiveCamera(30, W / H, .05, 60), gl = stage.gl, RT = new T.WebGLRenderTarget(W, H, { type: T.FloatType }), buf = new Float32Array(W * H * 4), out = {}, seen = new Set();
  const dbg = (m, code, key) => { if (seen.has(m)) return; seen.add(m); const f = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { f.call(m, s, r); const k = s.fragmentShader.lastIndexOf('}'); s.fragmentShader = s.fragmentShader.slice(0, k) + code + '}'; }; m.customProgramCacheKey = () => key; m.needsUpdate = true; };
  for (const n of __FRAMES__) {
    const b = ((n - 1) / 30 + .001 - 4.189) * 133 / 60; show(b); const HS = stage.scene, v = DANCE.camera(b), D = Math.PI / 180;
    HS.traverse(o => { const U = o.parent?.userData?.U; if (!o.isMesh || !U || !o.customDepthMaterial) return; let id = stage.crew.findIndex(d => d.head === o.parent); if (id < 0) id = FACE.FACES.indexOf(o.parent.userData.face); if (id !== WHO) return;
      dbg(o.material, `{ vec3 p0 = skew(vLoc), r0 = rest(p0); gl_FragColor = vec4(p0.x, r0.y, r0.z, ${10 + id}.); }`, 'dbgface' + id);
      for (const c of o.parent.parent.children) if (c.isMesh && c.geometry.attributes.position?.count === 49 * 37 && c.userData.tint) dbg(c.material, `gl_FragColor = vec4(vG.xy, 0., ${20 + id}.);`, 'dbgneck' + id); });
    cam.position.set(v[0], v[1], v[2]); cam.rotation.set(v[4] * D, v[3] * D, 0, 'YXZ'); cam.fov = v[5]; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    gl.setRenderTarget(RT); gl.clear(); gl.render(HS, cam); gl.readRenderTargetPixels(RT, 0, 0, W, H, buf); gl.setRenderTarget(null);
    const L = out[n] = []; for (let y = 1; y < H; y += 2) for (let x = 1; x < W; x += 2) { const k = ((H - 1 - y) * W + x) * 4, a = Math.round(buf[k + 3]); if (a >= 10 && a < 30) L.push([x, y, a, ...[0, 1, 2].map(j => +(buf[k + j]).toFixed(a < 20 ? 4 : 2))]); }
  }
  return JSON.stringify(out);
})()
