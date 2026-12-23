import re
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
f=open(ROOT+'face.js').read().split('\n')
for ln,(a,y) in {10:(.95,.006),11:(.95,.006),13:(.97,.004),14:(.95,.006)}.items():
    s=f[ln]; s=re.sub(r'jawW: ([\d.]+)',lambda m:'jawW: %.4g'%(float(m[1])*a),s,count=1); assert 'jawY: 0' in s; f[ln]=s.replace('jawY: 0','jawY: %g'%y,1)
j=next(j for j,s in enumerate(f) if s.startswith('FACES.push(')); f[j]=f[j].replace('jawW: .91,','jawW: .86, jawY: .008,'); assert '.86, jawY' in f[j]
open(ROOT+'face.js','w').write('\n'.join(f))
edits({'face.js':[
 ("  // 口の端の外では皮ふが縦に伸びる。あごと一緒に回すと、くちびるの線がもう1本出てしまう\n  r.y = mix(r.y, sm(r.y, mouthY - .0004 - .30 * max(m.x - p.y, 0.), .006), smoothstep(-.0002, .0012, ax - m.z) * g(o, .030) * step(p.y, m.x) * smoothstep(0., .05, th));\n",""),
 ("  float near = g(max(m.y - p.y, 0.), .013) * g(o, .016);\n  r.y = mix(p.y - up, mix(j.y, p.y - (m.y - mouthY), near), w);",
  "  float near = g(max(m.y - p.y, 0.), .013) * g(o, .016), lipY = p.y - (m.y - mouthY), big = smoothstep(.004, .014, gapH);\n"
  "  if (big > 0. && p.y < mouthY + corner) {   // 大きく開いた口のわきは縁が縦に近い。縦の距離で測るとくちびるが二重に出るので、縁までの距離で測る\n"
  "    float H = max(gapH + corner - lift, .004), u = ax / m.z, v = (mouthY + corner - p.y) / H, D = max((pow(u, 2.3) + pow(v, 1.613) - 1.) / length(vec2(2.3 * pow(u, 1.3) / m.z, 1.613 * pow(v, .613) / H)), 0.);\n"
  "    near = mix(near, g(D, .013), big); lipY = mix(lipY, mouthY - D * smoothstep(0., .35, v), big);\n  }\n"
  "  r.y = mix(p.y - up, mix(j.y, lipY, near), w);"),
 ("float head(vec3 p) { p = skew(p); return face(rest(p), p.x); }",
  "/** 口が開いているところは、奥へくぼませる */\nfloat head(vec3 p) {\n  p = skew(p); float d = face(rest(p), p.x);\n  if (gapH > .003 && p.z > .05) { vec3 m = mouthEdge(p.x); d += .020 * smoothstep(0., .0035, min(min(p.y - m.y, m.x - p.y), m.z - abs(p.x))); }\n  return d;\n}"),
 ("vec3 c = inside(p, d);","vec3 c = inside(p - d * .045, d);"),
 (" + .0013 * smile) * g(seg("," + .0013 * smile * mix(.45, 1., shine)) * g(seg("),
 ],
 'body.js':[
 ("H.clump * smooth(s, 0, .8)); }); }","cl * smooth(s, 0, .8)); }); }"),
 ("if (H.clump) { let b = lead[0], m = 9;","if (H.clump) { const cl = H.clump * (H.taper ? mix(.35, 1, smooth(p[1], .045, .095)) : 1); let b = lead[0], m = 9;"),
 ("wave * 60 * Math.cos(ph * 1.7 + s * 6) * ds * 8]));","wave * 60 * Math.cos(ph * 1.7 + s * 6) * ds * 8 - (H.sweep || 0) * ds]));"),
 ("42.) * .024 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .014 *","42.) * .015 + pow(clamp(s1 - .03 + sh, 0., 1.), 9.) * .010 *"),
 ("smoothstep(6.0, 6.7, vG.y + 2.0 * (back - .80) + .4 * n2(q * vec2(380., 200.))) * smoothstep(.46, .62, back));`","smoothstep(5.2, 6.1, vG.y + 2.4 * (back - .80)) * smoothstep(.50, .60, back));`"),
 ("{ ...HAIR[0], clump: .60, tufts: 380,","{ ...HAIR[0], clump: .60, tufts: 380, sweep: 11,"),
 ("{ ...HAIR[1], color: '#2c1a0e',","{ ...HAIR[1], color: '#2c1a0e', sweep: 4,"),
 ],
 })
