# 大写しの2人の、手・首・ふち飾り・背景
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'body.js': [
 (", SLEEVE, .24, w); if (j && p.tuck?.[1])", ", SLEEVE, .24, p.solo ? w * 1.18 : w); if (j && p.tuck?.[1])"),
 ("uniform vec4 uB[46]; uniform vec3 uD[5]; uniform mat4 uH;   //", "uniform vec4 uB[46]; uniform vec3 uD[5]; uniform mat4 uH; uniform float uFlat;   // 面の向きを測る幅は uFlat。"),
 ("vec3 p = vP, n = grad(p, .0005), q =", "vec3 p = vP, n = grad(p, uFlat), q ="),
 ("this.H = new THREE.Matrix4(); this.shade = new THREE.Vector3();", "this.H = new THREE.Matrix4(); this.shade = new THREE.Vector3(); this.flat = { value: .0005 };"),
 ("uHead: { value: this.shade } };", "uHead: { value: this.shade }, uFlat: this.flat };"),
 ("this.hands[j].shade.set(p.HC[0], back ? p.HC[1] : 99, p.HC[2]);", "this.hands[j].shade.set(p.HC[0], back && !p.solo ? p.HC[1] : 99, p.HC[2]); this.hands[j].flat.value = p.solo ? .016 : .0005; /* 手首を深く曲げた大写しでは、棒のつなぎ目が渦に見えるので、面の向きを広い幅でならす */"),
 ("if (A.side) { e.geometry = side ? EAR3 : EAR; e.material.color.b *= side ? 1.16 : 1 / 1.16; } });", "e.geometry = side ? EAR3 : EAR; if (A.side) e.material.color.b *= side ? 1.16 : 1 / 1.16; });"),
],
'face.js': [
 ("vec3(.36, .22, .19), close), nos);", "vec3(.36, .22, .19), max(close, .8 * mild)), nos);"),
],
'stage.js': [
 ("scene.fog.density = side ? .017 : first ? .011 : .00045;", "scene.fog.density = side ? .017 : first ? .011 : solo ? .0042 : .00045;"),
 ("else if (solo) d.tone([1, .95, .82], [1, 1, 1.12]);", "else if (solo && i === star) d.tone([1, .95, .82], i === 1 ? [1.28, 1.20, 1.16] : [.42, .36, .30], undefined, i === 1 ? [.8, .8, 1.3] : [.8, 1.4, 1.7], i === 1 ? [.80, .90, 1.0] : [.72, .66, .80]); else if (solo) d.tone([1, .95, .82], [1, 1, 1.12]);"),
 ("piping.forEach(c => c.set(side ? '#a04a1c' :", "piping.forEach(c => c.set(solo ? '#a8713c' : side ? '#a04a1c' :"),
],
})
edits({'stage.js': [("[4.05, 1, 0, 0], [11.5, 1, 0, 0],", "[4.05, 1, 0, 0], [9.66, 1, 0, 0], [9.67, 1, 0, -.9], [11.5, 1, 0, -.9],")]})
