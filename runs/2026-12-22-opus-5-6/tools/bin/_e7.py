S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
I="[[4.6, 14.2, -1], [4.4, 13.2, -.4], [4.2, 12.4, .2], [3.8, 11.2, 1.3], [3.7, 10.8, 1.7], [3.4, 10.1, 2.3], [3.2, 9.4, 2.8], [2.9, 8.5, 3.4], [2.6, 7.7, 3.9], [2.4, 7.1, 4.3], [2.2, 6.4, 4.9], [1.8, 5, 5.9], [1.3, 3.6, 7.2], [1, 2.4, 8.2], [.1, -1, 10], [-.4, -5, 11]]"
E="[[6.3, 14.2, .6], [6, 13.2, 1.2], [5.7, 12.4, 1.7], [5.15, 11.2, 2.4], [4.95, 10.8, 2.7], [4.7, 10.1, 3], [4.4, 9.4, 3.3], [4, 8.5, 3.8], [3.7, 7.7, 4.3], [3.45, 7.1, 4.7], [3.2, 6.4, 5.2], [2.75, 5, 6.2], [2, 3.6, 7.4], [1.4, 2.4, 8.3], [.2, -1, 10], [-.4, -5, 11]]"
rep("  ["+I+", ","  ["+E+", ")
rep("  // 奥: 首に接する縁から、えりの折り山と前立ての外の縁まで張った1枚（上は内がわのかげの色）、折れて外へ出る羽根、かげになる身ごろ\n","  // 奥: えりのかげになる首の肌、その縁からえりの折り山と前立ての外の縁まで張った1枚（上は内がわのかげの色）、折れて外へ出る羽根、かげになる身ごろ\n  ["+I+", "+E.replace("[1.4, 2.4, 8.3], [.2, -1, 10], [-.4, -5, 11]","[1.4, 2.4, 8.2], [.4, -1, 9.8], [0, -5, 10.8]")+", 0, .04, [.150, .046, .033]],\n")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply92.py')
rep("vec3(.055, .009, .008), close);","mix(vec3(.022, .005, .005), vec3(.055, .009, .008), smoothstep(.5, .85, smile)), close);")
open(S+'bin/apply92.py','w').write(s)
load('bin/apply94.py')
rep("2.3 * rows / 720, .50);","2.3 * rows / 720, .70);")
rep("s.f = f; s.h = [0, 0, 0]; s.p = add(s.p, [0, y, 0]); }","s.f = f; s.h = [0, 0, 0]; s.p = add(s.p, [0, y, 0]); s.aL = ARMS.hang.flat(); s.aR = ARMS.hang.flat(); }")
import re
i=s.index("'stage.js': [")+len("'stage.js': [")
s=s[:i]+'''
 ("const town = makeTown(scene);", "const town = makeTown(scene), haze = new THREE.Mesh(new THREE.PlaneGeometry(90, 8), new THREE.MeshBasicMaterial({ color: '#9d989c', transparent: true, opacity: .35, depthWrite: false, fog: false })); haze.position.set(0, -4.41, -30); town.add(haze);"),'''+s[i:]
rep("roof.visible = !side; near.position.y","roof.visible = !side; haze.visible = side; near.position.y")
open(S+'bin/apply94.py','w').write(s)
