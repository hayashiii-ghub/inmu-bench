exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import sys; sys.path.insert(0,'/private/tmp/claude-501/s/787324840394/scratchpad/bin'); from hex import mul as M
D=(.60,.58,.64)
edits({'face.js':[
 ("shine: 0.18, skin: '#a3786a', lip: '#945650'","shine: 0.18, skin: '%s', lip: '%s'"%(M('#a3786a',(.75,.72,.78)),M('#945650',(.7,.7,.7)))),
 ("shine: 0.22, skin: '#ad7a6c', lip: '#9c5c5a'","shine: 0.22, skin: '%s', lip: '%s'"%(M('#ad7a6c',D),M('#9c5c5a',(.62,.62,.62)))),
 ("shine: 0.22, skin: '#ac7c66', lip: '#8a514e'","shine: 0.22, skin: '%s', lip: '%s'"%(M('#ac7c66',(.60,.58,.72)),M('#8a514e',(.72,.66,.70)))),
 ("shine: 0.2, skin: '#a87c6d', lip: '#995b57'","shine: 0.2, skin: '%s', lip: '%s'"%(M('#a87c6d',D),M('#995b57',(.65,.65,.65)))),
 # 小さく写る人の白目は、まぶたの影で暗い
 ("(.94 + .08 * noise(n * 90.));","(.94 + .08 * noise(n * 90.)) * mix(.55, 1., shine);"),
 # 口ひげは上くちびるのすぐ上に太く
 ("(mouthY + lipU + .0040 - 11. * q.x * q.x), .0046)","(mouthY + lipU * .85 + .0036 - 9. * q.x * q.x), .0056)"),
 ("vec2(.0275, mouthY + .001), vec2(.0305, mouthY - .008)), .0036)","vec2(.0270, mouthY + .001), vec2(.0290, mouthY - .007)), .0042)"),
 # 食堂の人は屋上より明るく写る
 ("vec3 c = uSkin;\n","vec3 c = uSkin * mix(1., 1.75, uHall * (1. - shine));\n"),
 # 床からの照り返しで、あごの下は真っ暗にならない
 ("* max(0., (nl + .45) / 1.45 - max(nl, 0.)) * cAO; }\n#endif","* max(0., (nl + .45) / 1.45 - max(nl, 0.)) * cAO; }\n{ float dn = .5 - .5 * dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz); reflectedLight.directDiffuse += diffuseColor.rgb * vec3(.10, .15, .19) * dn * dn * cAO; }\n#endif"),
 ],
 'body.js':[
 ("sheen: '#24564c'","sheen: '#143029'"),("sheen: '#6e2c3a'","sheen: '#3c1a22'"),
 ("neck: col(LOOK[i].skin).multiply(new THREE.Color(.92, .86, .76))","neck: col(LOOK[i].skin).multiply(new THREE.Color(.92, .86, .76)).multiplyScalar(i === 1 ? .6 : 1)"),
 ("mix(uCol, vec3(.45, .5, .56), .5) * .016 * sky","mix(uCol, vec3(.45, .5, .56), .5) * .009 * sky"),
 ]})
