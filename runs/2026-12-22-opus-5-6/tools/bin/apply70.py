exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'hall.js':[
 ("china = std('#c6c5c1', .6)","china = std('#b5b4b0', .6, { emissive: '#85837d' })"),
 ("pewter = std('#a7a29a', .42, { metalness: .8, envMapIntensity: 1.5 })","pewter = std('#b9b9b4', .40, { metalness: .8, envMapIntensity: 2.3 })"),
 ("steel = std('#4a4845', .95)","steel = std('#2f2d2b', .95)"),
 ("clay = std('#774a2f', .42)","clay = std('#7e4e32', .42)"),
 ("lin(['#b8902c', '#8d8a26', '#c9a23c', '#5d6a1e'][i % 4])","lin(['#b8902c', '#8f7c22', '#c9a23c', '#66601c'][i % 4])"),
 ("lump([.046, .022, .040], '#a08a2c', '#6a6420', .10, 5)","lump([.046, .022, .040], '#a87f24', '#6b5519', .10, 5)"),
 ("lump([.038, .020, .034], '#a08a2c', '#6a6420', .10, 5)","lump([.038, .020, .034], '#a87f24', '#6b5519', .10, 5)"),
 (".052, '#ecd3a0', '#b9743a'); bread([-.293, 0, -.262], [.029, .030, .030], .062, '#ecd3a0', '#c08040')",".052, '#e6be7c', '#a8622a'); bread([-.293, 0, -.262], [.029, .030, .030], .062, '#e8bd70', '#b06a24')"),
 (".026, '#f0c878', '#c07a30')",".026, '#ebb654', '#b46a24')"), (".021, '#eab868', '#b5682a')",".021, '#dfa24a', '#a4561c')"),
 ("disc.children[0].material.emissive.set('#7a7566'); ",""),
 ("disc.children[0].material.emissiveIntensity = mix1(1, .3, smooth(n, 1003, 1012));",""), ("scene.add(disc); for (const o of disc.children) o.position.y = -.008; disc.children[0].material = T.china.clone();","scene.add(disc); for (const o of disc.children) o.position.y = -.008;"),
 # 机の光: 人の影の濃さをやわらげ、食器の影を手前へ落とす
 ("diffuseColor.rgb * vec3(.80, .77, .72), .42 * smoothstep(.01, -.02, vQ.y));'","diffuseColor.rgb * vec3(.80, .77, .72), .55 * smoothstep(.01, -.02, vQ.y));\\n{ const vec4 S[6] = vec4[6](vec4(-.500, -.165, .108, .125), vec4(-.238, -.185, .104, .108), vec4(.056, -.185, .128, .108), vec4(-.835, -.300, .118, .100), vec4(.822, -.235, .124, .100), vec4(.0, -.465, .128, .100)); float s = 0.; for (int i = 0; i < 6; i++) s = max(s, smoothstep(1.08, .90, length((vQ - S[i].xy) / S[i].zw))); vec3 k = mix(vec3(1.), vec3(.74, .77, .82), s); reflectedLight.directDiffuse *= k; reflectedLight.indirectDiffuse *= k; }'"),
 ("sleeve: '#d9cfba', cuff: [.043, .050]","sleeve: '#d9cfba', cuff: [.036, .040]"),
]})
