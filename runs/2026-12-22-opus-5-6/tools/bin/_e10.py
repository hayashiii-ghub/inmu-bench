S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("33, -39, -8, 45, 2]","33, -39, -8, 68, 4]")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply94.py')
rep("CylinderGeometry(.080, .162, .10, 24, 1, true).rotateX(.42), std('#e6b3b8', .8,","CylinderGeometry(.071, .104, .075, 24, 1, true).rotateX(.34), std('#d3a2a8', .8,")
rep("[0, .012, .014]","[0, .044, .016]")
rep("[27.84, 42], [31.82, 42]","[27.84, 9], [28.03, 11], [28.18, 24], [28.4, 42], [31.82, 42]")
i=s.index("[[27.84, -1.9, -0.65, 45, 0.09]"); s=s.replace("[[27.84, -1.9, -0.65, 45, 0.09]","[[27.84, -4, -0.65, 45, 0.09], [28.4, -1.9, -0.65, 45, 0.09]",1)
open(S+'bin/apply94.py','w').write(s)
