S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("12, -50, 4, 78, 0], [28.028,","12, -50, 4, 30, 0], [28.028,"); rep("18, -46, -4, 78, 0], [28.25,","18, -46, -4, 34, 0], [28.25,")
rep("[h * m, h * k, 0]","[h * m, h * k, -h * m * .7]")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply94.py')
rep("wing.visible = side; if (side) {","wing.visible = side; piping.forEach(c => c.set(side ? '#a04a1c' : BODY.LOOK[1].pipe)); if (side) {")
i=s.index("'stage.js': [")+len("'stage.js': [")
s=s[:i]+'''
 ("m = big + .6 * puff, high =", "m = (big + .6 * puff) * mix(.25, 1., step(.9, uK.x)), high ="),'''+s[i:]
rep("scene.add(wing);","scene.add(wing); const piping = crew[1].group.children.map(o => o.userData.tint).filter(c => c?.equals(new THREE.Color(BODY.LOOK[1].pipe)));")
open(S+'bin/apply94.py','w').write(s)
