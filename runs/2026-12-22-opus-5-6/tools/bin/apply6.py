exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import sys; sys.path.insert(0,'/private/tmp/claude-501/s/787324840394/scratchpad/bin'); from hex import mul as M
edits({'hall.js':[
 ("color: '#69765c', lin: '#262b20'","color: '%s', lin: '#20231b'"%M('#69765c',(.75,.63,.80))),
 ("sleeve: '#5b7088', cuff: [.050, .084], robe: '#3b2a49', under: '#4d617a'","sleeve: '%s', cuff: [.050, .084], robe: '%s', under: '%s'"%(M('#5b7088',(1.35,1.15,.95)),M('#3b2a49',(1.35,1.75,.95)),M('#4d617a',(1.2,1.1,.95)))),
 ("${glsl('#3b2a49')}, z)","${glsl('%s')}, z)"%M('#3b2a49',(1.35,1.75,.95))),
 ("top: '#93391a', sleeve: '#d3c4a6'","top: '%s', sleeve: '%s'"%(M('#93391a',(.62,.66,1.6)),M('#d3c4a6',(1.12,1.08,1.05)))),
 ("top: '#61191c', sleeve: '#d9cfba'","top: '%s', sleeve: '#d9cfba'"%M('#61191c',(.56,2.4,2.3))),
 ("2.2, '#1d689e']","2.2, '%s']"%M('#1d689e',(2.6,1.25,.92))),
 ("3, '#174a70', 'robe']","3, '%s', 'robe']"%M('#174a70',(2.2,1.2,.95))),
 ("top: '#4b3b30', sleeve: '#ab8147'","top: '%s', sleeve: '#ab8147'"%M('#4b3b30',(.92,1.15,1.45))),
 ("1.6, '#94382a']]","1.6, '%s']]"%M('#94382a',(.70,1.4,1.8))),
 ("lap('#4a372b', '#8a6a45'","lap('%s', '#8a6a45'"%M('#4a372b',(.95,1.12,1.4))),
 ("sleeve: '#aeb898'","sleeve: '%s'"%M('#aeb898',(1.35,1.2,1.15))),
 ("collar: true, top: '#efede9', sleeve: '#f1efeb'","collar: true, top: '#eaeef4', sleeve: '#ecf0f6'"),
 ("color: '#e9e8e5', lin: '#a9a8a4'","color: '#dadde1', lin: '#a4a6a8'"),
 ("white = wool('#efede9'","white = wool('#eaeef4'"),("sash = wool('#e4e2dd'","sash = wool('#d8dade'"),
 ("top: '#b7a685', sleeve: '#b7a685'","top: '#d2c1a0', sleeve: '#d2c1a0'"),("robe: '#b3a281'","robe: '#cfbd9b'"),
 ("std('#eef0f4', .8, { side: THREE.DoubleSide }), [0, .040","std('#eaeef6', .8, { side: THREE.DoubleSide }), [0, .040"),
 # 壁・柱・床
 ("vec3 olive = vec3(.178, .156, .098), wine = vec3(.128, .066, .044)","vec3 olive = vec3(.152, .130, .076), wine = vec3(.150, .092, .062)"),
 ("* mix(1., .72, low); c *= 1. - .82 * smoothstep(2.7, 4.6, abs(q.x)); c *= mix(1., .42, smoothstep(2.45, 3.2, q.y));","* mix(1., 1.10, low); c *= 1. - .62 * smoothstep(2.7, 4.6, abs(q.x)); c *= mix(1., .52, smoothstep(2.45, 3.2, q.y)); c += vec3(.0022, .0022, .0012);"),
 ("const STONE = PLASTER + 'c = vec3(.150, .128, .082)","const STONE = PLASTER + 'c = vec3(.092, .076, .047)"),
 ("vec3 c = mix(vec3(.265, .130, .068), vec3(.34, .185, .105), r)","vec3 c = mix(vec3(.168, .093, .053), vec3(.215, .132, .081), r)"),("mix(c, vec3(.27, .20, .145), j * .55)","mix(c, vec3(.17, .14, .11), j * .55)"),
 # 手前の明かりは高い所から（布の前は暗く、ひたいは明るい）
 ("new THREE.DirectionalLight('#fff3e2', .50); key.position.set(-3.6, 4.6, 6.2)","new THREE.DirectionalLight('#fff3e2', .95); key.position.set(-2.4, 7.4, 3.6)"),
 ("c += vec3(2.0, 1.92, 1.80) * smoothstep(.55, .95, dot(d, normalize(vec3(-.45, .55, .70)))); c += vec3(.85, .80, .74) * smoothstep(.3, 1., dot(d, normalize(vec3(.5, .25, .83))));","c += vec3(2.7, 2.6, 2.44) * smoothstep(.55, .95, dot(d, normalize(vec3(-.40, .78, .48)))); c += vec3(.42, .40, .37) * smoothstep(.3, 1., dot(d, normalize(vec3(.5, .35, .80))));"),
]})
