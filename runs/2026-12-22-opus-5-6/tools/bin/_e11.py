S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply91.py')
rep("12, -50, 4, 0, 0], [28.028,","12, -50, 4, 78, 0], [28.028,"); rep("18, -46, -4, 0, 0], [28.25,","18, -46, -4, 78, 0], [28.25,"); rep("-38, -16, 70, 3], [28.545","-38, -16, 80, 3], [28.545")
open(S+'bin/apply91.py','w').write(s)
load('bin/apply94.py')
rep("[27.84, 9], [28.03, 11], [28.18, 24], [28.4, 42], [31.82, 42]","[27.84, 23], [28.18, 25], [28.4, 42], [31.82, 42]")
rep("[27.84, -4, -0.65, 45, 0.09], [28.4, -1.9, -0.65, 45, 0.09]","[27.84, -4, -0.65, 45, 0.09], [28.5, -1.9, -0.65, 45, 0.09]")
i=s.index("'stage.js': [")+len("'stage.js': [")
s=s[:i]+'''
 ("on = d.group.visible = linked || i === 2 || b >= DANCE.SHOTS[1][0][0],", "on = d.group.visible = linked || i === 2 || b >= DANCE.SHOTS[1][0][0] && (i || !side),"),'''+s[i:]
open(S+'bin/apply94.py','w').write(s)
