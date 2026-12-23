# 大写しの後ろの人の立ち位置と、大写しのシャツのてかり
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
'dance.js': [
 ("  if (i === 2) me = { ...me, z: me.z + .53 * (1 - smooth(b, 8, 11.3)) };", "  if (!linked && i === 0 && B >= 8.04 && B < 9.67) { const k = smooth(B, 8.25, 8.65); me = { ...me, x: me.x - .05 - .12 * k, z: me.z - .9 + .13 * k }; }   // 人2の大写しでは、右うしろの離れた所に写り、すぐ人2の陰へ入る\n  if (i === 2) me = { ...me, z: me.z + .53 * (1 - smooth(b, 8, 11.3)) };"),
],
'stage.js': [
 ("const on = d.group.visible = linked || i === 2 ||", "const on = d.group.visible = linked || i === 2 || !(solo && star === 3 && i === 4) &&"),
],
'body.js': [
 ("this.hands[j].flat.value = p.solo ?", "if (this.lapel) { this.cotton.forEach(([f, w]) => f.w = p.solo ? .10 : w); this.fold.material.roughness = p.solo ? .9 : this.L.gloss; this.fold.material.specularIntensity = p.solo ? .12 : 1; } this.hands[j].flat.value = p.solo ?"),
 ("const dyed = g.children.map(o => o.userData)", "this.L = L; this.cotton = g.children.filter(o => o.userData.k === 'shirt').map(o => [o.userData.fab, o.userData.fab.w]); const dyed = g.children.map(o => o.userData)"),
],
})
