# 上着の飾り線: 引きの場面では、動画の線は細く青みの灰色。最初の大写しだけ白い
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({
 'body.js': [
  ("notch, corner, up1, up2, ...tail].map(m), .0013, .0050)", "notch, corner, up1, up2, ...tail].map(m), .0011, .0050)"),
  ("yoke.map(m), .0013, .0012)", "yoke.map(m), .0011, .0012)"),
  ("return [p[0], p[1], .0036]; }), .0016, .0036)", "return [p[0], p[1], .0036]; }), .0013, .0036)"),
  ("[48 - u, r])], .0018, .0012)", "[48 - u, r])], .0015, .0012)"),
  ("z - .55 * smooth(d, .72, 1)]; }), .0016, .0009)", "z - .55 * smooth(d, .72, 1)]; }), .0010, .0009)"),
 ],
 'stage.js': [
  ("  gl.toneMapping = THREE.NoToneMapping; gl.shadowMap.enabled = true;", '''  gl.toneMapping = THREE.NoToneMapping; gl.shadowMap.enabled = true;
  // 曇り空の柔らかい影。radius が大きい光だけ、面の傾きに合わせて比べる深さを補正する。補正なしで広げると、斜めの面が自分の影で黒ずむ
  const PCF = 'vec2 radius = shadowRadius * texelSize;', chunk = THREE.ShaderChunk.shadowmap_pars_fragment, at = chunk.indexOf(PCF), end = chunk.indexOf(') * 0.2;', at) + 8;
  if (at > 0 && end > at) THREE.ShaderChunk.shadowmap_pars_fragment = chunk.slice(0, at) + PCF + `
    if (shadowRadius > 8.) {
      vec3 ax = dFdx(shadowCoord.xyz), ay = dFdy(shadowCoord.xyz); float det = ax.x * ay.y - ax.y * ay.x, phi = interleavedGradientNoise(gl_FragCoord.xy) * PI2; vec2 slope = abs(det) > 1e-14 ? vec2(ay.y * ax.z - ax.y * ay.z, ax.x * ay.z - ay.x * ax.z) / det : vec2(0.);
      shadow = 0.; for (int i = 0; i < 12; i++) { vec2 o = vogelDiskSample(i, 12, phi) * radius; shadow += texture(shadowMap, vec3(shadowCoord.xy + o, shadowCoord.z + clamp(dot(slope, o), -.006, .006))) / 12.; }
    } else {` + chunk.slice(at + PCF.length, end) + '}' + chunk.slice(end);'''),
  ("const blur = (linked ? 4 : ramp(BLUR, b)) * rows / 720,", "for (const l of keys) l.shadow.radius = linked || !solo && !side && b >= 4.05 ? 13 : 4;\n      const blur = (linked ? 4 : ramp(BLUR, b)) * rows / 720,"),
  ("const [piping, piping4] = [1, 3].map(", "const [piping, piping3, piping4] = [1, 2, 3].map("),
  ("piping4.forEach(c => c.set(solo ? '#3b3839' : BODY.LOOK[3].pipe));", "piping3.forEach(c => c.set(b < 4.05 ? '#f2fbff' : '#93a6d4')); piping4.forEach(c => c.set(solo ? '#3b3839' : BODY.LOOK[3].pipe));"),
 ],
})
