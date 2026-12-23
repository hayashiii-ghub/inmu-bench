exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
P='/private/tmp/claude-501/s/787324840394/scratchpad/pose/'
edits({'face.js':[
 ("r.z += smile * step(.03, p.z) * (.0090","r.z += smile * smoothstep(.020, .050, p.z) * (.0090"),
 ("float ch = g(length(vec2(ax - .042, p.y + .031)), .021) * step(.03, p.z);","float ch = g(length(vec2(ax - .042, p.y + .031)), .021) * smoothstep(.020, .050, p.z);"),
 ("(.0007 * age + .0020 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004)","(.0007 * age + .0007 * smile) * g(seg(q.xy, vec2(noseW + .003, noseY + .004)"),
 # 横顔のカットでは、口とあごが耳のほうへ寄って見える
 ("笑い, -]","笑い, 口とあごを踊り手の右うしろへ寄せる量(m)]"),
 ("float head(vec3 p) { return face(rest(p), p.x); }","vec3 skew(vec3 p) { float k = uX.w * smoothstep(-.016, -.072, p.y); return vec3(p.x + k, p.y, p.z + k); }\nfloat head(vec3 p) { p = skew(p); return face(rest(p), p.x); }"),
 ("  vec3 p = vLoc, r = rest(p), d = normalize(p - vCam);","  vec3 p = skew(vLoc), r = rest(p), d = normalize(vLoc - vCam);"),
 ("  hN = grad(p, .0007);\n","  hN = grad(vLoc, .0007);\n"),
 ("ao += (h - head(p + hN * h)) / h","ao += (h - head(vLoc + hN * h)) / h"),
 ("smoothstep(-.012, .024, hy + .014 * (noise(vec3(p.xz * 700., p.y * 420.)) - .5))","smoothstep(-.013, .019, hy + .007 * (noise(vec3(p.xz * 900., p.y * 600.)) - .5))"),
 ("(.90 + .75 * (bh - .42))","(.92 + .45 * (bh - .42))"),
 # くちびるは笑うと引き伸ばされて薄くなる
 ("set(...v) { [U.uE, U.uB, U.uX]","set(...v) { const thin = 1 - .30 * (v[10] || 0); for (const k of ['lipU', 'lipD']) U.F.value[NAMES.indexOf(k)] = A[k] * thin; [U.uE, U.uB, U.uX]"),
 ],
 'body.js':[
 ("e.position.set(s * .0712, -.0150, -.0120);","e.position.set(s * .0738, -.0150, -.0130);"),
 ("e.rotation.set(-.28, s * -.30, s * -.06, 'YXZ');","e.rotation.set(-.28, s * -.46, s * -.06, 'YXZ');"),
 ("w = H.wide * (1 - .75 * s * s);","w = H.wide * (1 - .92 * s ** 2.4);"),
 ("smoothstep(6.15, 6.75, vG.y + 2.2 * (back - .82) + .5 * n2(q * vec2(420., 60.))) * smoothstep(.52, .66, back));`","smoothstep(6.0, 6.7, vG.y + 2.0 * (back - .80) + .4 * n2(q * vec2(380., 200.))) * smoothstep(.46, .62, back));`"),
 ],
 P+'bake.py':[("face[2]=rows;","rows=[k+[0]*(12-len(k))+[SKEW(k[0])] for k in rows]; face[2]=rows;"),
 ("heads,face=[],[None]*5","SKEW=lambda b: 8 if 27.84<=b<31.83 else 0   # 横顔のカットだけ、口とあごを寄せる\nheads,face=[],[None]*5"),
 ("まぶた%, 笑い%]","まぶた%, 笑い%, 口とあごの寄せ]")],
 })
s=open(ROOT+'dance.js').read()
