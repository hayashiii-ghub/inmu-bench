S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def load(p):
    global s; s=open(S+p).read()
def rep(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:140]); s=s.replace(a,b)
load('bin/apply92.py')
rep('"float bt = (q.x - .0105) / mix(.0500, .0440, close),"','"float bt = (q.x - .0105) / mix(.0500, .0440, close * step(p.x, 0.)),"')
rep(' ("(.92 + .45 * (bh - .42)), 0., .96)",',''' (".0012, smoothstep(.55, 1., t));\\n  float v = (r.y - by) / bw,", ".0012, smoothstep(.55, 1., t)) * mix(1., .78, close * smoothstep(.12, .40, t));\\n  float v = (r.y - by) / bw,"),
 ("mix(.70, 1., smoothstep(0., .35, t)) *", "mix(mix(.70, 1., smoothstep(0., .35, t)), mix(.30, 1.06, smoothstep(.04, .36, t)) * mix(1., .36, smoothstep(.60, .98, t) * step(p.x, 0.)), close) *"),
 ("* mix(.24, 1., shine); white = mix(white, vec3(.200, .140, .115)", "* mix(.24, 1., shine); if (close > 0.) white = mix(vec3(.46, .29, .265), vec3(.22, .062, .050), smoothstep(.12, .82, abs(e.x + .04))); white = mix(white, vec3(.200, .140, .115)"),
 ("(.92 + .45 * (bh - .42)), 0., .96)",''')
rep('''TINT + """); }   // 横顔のカットの5コマ、約900点で動画と描画の色の比を測り、ゆるやかな面として当てはめた補正
''','''TINT + """);   // 横顔のカットの5コマ、約900点で動画と描画の色の比を測り、ゆるやかな面として当てはめた補正
    // 同じ点の比で、面では追えない所: 小鼻から口の横へ下りるひだの明るい山、まゆの間、あごの前、ほお骨、耳たぶの下のかげ
    float ft = (p.y + .051) / -.053, fold = mix(.35, 1., smile) * g(q.x - .0385 + .0045 * ft + .0105 * ft * ft * ft * ft, .0032) * smoothstep(-.12, .12, ft) * smoothstep(1.15, .82, ft);
    c *= exp((.58 * fold + .48 * g(q.x, .012) * smoothstep(-.012, .004, r.y) * smoothstep(.036, .016, r.y) + .34 * g(q.x, .014) * smoothstep(-.102, -.090, p.y) * smoothstep(-.072, -.082, p.y) + .24 * g(length(q - vec3(.058, -.036, .052)), .017) - .28 * g(length(q - vec3(.068, -.056, .030)), .015)) * vec3(.75, 1.05, 1.12)); }
''')
open(S+'bin/apply92.py','w').write(s)
load('bin/apply93.py')
rep("r = rnd(), hang = f > .5 && rnd() < .3;","r = rnd(), far = f > .5 && a > 7, hang = f > .5 && rnd() < .3, thin = side * smooth(y - lineAt(HAIR3, a), .014, 0);")
rep("fade > .6 ? .40 : 0, smooth(u, 40, 26) * (1 - edge) * .6)","fade > .6 ? .50 : 0, smooth(u, 40, 26) * (1 - edge) * .6, .78 * thin)")
rep("mul(add(mul(n, .40), [bell() * .35 - .10, hang ? -.60 : .10, .55]), f)","mul(far ? add(mul(n, .10), [bell() * .2 - .25, -1.1, .18]) : add(mul(n, .40), [bell() * .35 - .10, hang ? -.60 : .10, .55]), f)")
open(S+'bin/apply93.py','w').write(s)
load('bin/apply94.py')
rep("[.35, 1.05, 1.12]","[.24, 1.42, 1.11]"); rep("140, 1.5 * rows / 720, .50);","140, 2.3 * rows / 720, .50);")
rep("float coc(float z) { float k = uLens.y * (1. / uLens.x - 1. / z); if (uNear.x > 1. && z < .5) return uLens.z * smoothstep(.45, .42, z);","float coc(float z, float x) { float k = uLens.y * (1. / uLens.x - 1. / z), e = mix(.45, .53, smoothstep(.45, .60, x)); if (uNear.x > 1. && z < e) return uLens.z * smoothstep(e, e - .03, z);")
rep("カメラの前を横切る人(45cm より手前)も大きくぼかす","カメラの前を横切る人(45cm より手前。センターの肩がない右側は53cm)も大きくぼかす")
rep("c = coc(z), n = 1.; vec3 s = pick(uv); vec2 e = 1. / uRes;\\n\", \"  float z = vz(uv), c = coc(z),","c = coc(z), n = 1.; vec3 s = pick(uv); vec2 e = 1. / uRes;\\n\", \"  float z = vz(uv), c = coc(z, uv.x),")
rep("[31.05, 0.277, 0.55, 85, 0]","[31.05, 0.320, 0.55, 85, 0]")
rep("[29.1, 0.342, 0.56, 180, -0.055], [29.21, 0.237, 0.56, 180, -0.055], [29.36, 0.087, 0.56, 180, -0.055], [29.51, -0.045, 0.56, 190, -0.055], [29.58, -0.168, 0.56, 235, -0.055], [29.62, -0.274, 0.56, 255, -0.055], [29.75, -0.52, 0.56, 270, -0.055]","[29.1, 0.268, 0.56, 180, -0.055], [29.21, 0.252, 0.56, 180, -0.055], [29.284, 0.187, 0.56, 180, -0.055], [29.358, 0.086, 0.56, 180, -0.055], [29.432, -0.001, 0.56, 184, -0.055], [29.506, -0.02, 0.56, 192, -0.055], [29.58, -0.245, 0.56, 235, -0.055], [29.62, -0.36, 0.56, 255, -0.055], [29.75, -0.62, 0.56, 270, -0.055]")
import re
def big(m):
    r=eval(m.group(0)); return str([[b,round(.06+(x-.06)*.906,3),-.5,f,y] for b,x,z,f,y in r])
i=s.index("[[27.84, -1.9, -0.65, 45, 0.09]"); j=s.index("]]",i)+2; s=s[:i]+big(re.match(r".*",s[i:j]))+s[j:]
open(S+'bin/apply94.py','w').write(s)
