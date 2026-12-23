exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'face.js').read()
# 土台の形は、口の広がりで引き伸ばさない。くちびるだけが土台の丸みに沿って横へすべる
a=s.index("/** 安静時の顔。中が負 */"); b=s.index("  float lid = length((q - EYE)",a); base=s[a:b]
base=base.replace("/** 安静時の顔。中が負 */\nfloat face(vec3 p) {\n  vec3 q = vec3(abs(p.x), p.yz);","/** 安静時の顔。中が負。bx は口の広がりで動かす前の横位置。土台は引き伸ばさず、くちびるだけがその丸みに沿ってすべる */\nfloat face(vec3 p, float bx) {\n  vec3 q = vec3(abs(p.x), p.yz), b = vec3(abs(bx), p.yz);")
head,rest=base.split("  float d = el(q,",1)
rest="  float d = el(q,"+rest
rest=re.sub(r'\((q), ',r'(b, ',rest); rest=rest.replace('mask(q)','mask(b)').replace('length((q - vec3(.047','length((b - vec3(.047')
s=s[:a]+head+rest+s[b:]
open(ROOT+'face.js','w').write(s)
edits({'face.js':[
 ("float head(vec3 p) { return face(rest(p)); }","float head(vec3 p) { return face(rest(p), p.x); }"),
 ("smoothstep(-.034, -.085, p.y));\n","smoothstep(-.012, -.070, p.y));\n"),
 ("vec3(0., mouthY + .002, .0675 + mouthZ), vec3(.0335, .0265, .0345))","vec3(0., mouthY + .002, .0675 + mouthZ), vec3(.0315, .0265, .0345))"),
 # くちびる: 歯並びの丸みに沿う
 ("  float mu = q.x / mouthW, ends = smoothstep(1.05, .8, mu);\n","  float mu = q.x / mouthW, ends = smoothstep(1.05, .8, mu); vec3 l = q; l.z += 30. * pow(max(q.x - .012, 0.), 2.) + 17. * (b.x * b.x - q.x * q.x);\n"),
 ("d = sm(d, el(q, vec3(.0058, mouthY + lipU * .52","d = sm(d, el(l, vec3(.0058, mouthY + lipU * .52"),
 ("d = sm(d, el(q, vec3(.0150, mouthY + lipU * .30","d = sm(d, el(l, vec3(.0150, mouthY + lipU * .30"),
 ("d = sm(d, el(q, vec3(0., mouthY - lipD * .52","d = sm(d, el(l, vec3(0., mouthY - lipD * .52"),
 # 笑うとほおが前と横へ丸くふくらむ
 ("float ch = g(length(vec2(ax - .038, p.y + .030)), .017) * step(.03, p.z); r.y -= .0040 * smile * ch; r.z -= .0032 * smile * ch;","float ch = g(length(vec2(ax - .042, p.y + .031)), .021) * step(.03, p.z); r.y -= .0040 * smile * ch; r.z -= .0070 * smile * ch;"),
 # 歯並びは放物線に近い
 ("K = 13., A = K * e.x * e.x","K = 26., A = K * e.x * e.x"),
 ]})
