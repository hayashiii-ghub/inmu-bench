exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re,ast
fit={int(m[1]):ast.literal_eval(m[2]) for m in re.finditer(r'^人(\d) \S+ (\{.*?\})',open('/private/tmp/claude-501/s/787324840394/scratchpad/pose/fit.txt').read(),re.M)}
L=open(ROOT+'face.js').read().split('\n'); a=next(i for i,l in enumerate(L) if l.startswith('const FACES = ['))
for n,f in fit.items():
    l=L[a+n]; assert 'flat: .15' in l
    for k,v in f.items(): l,c=re.subn(r'\b%s: -?[\d.]+'%k,'%s: %s'%(k,('%.4f'%v).rstrip('0')),l,1); assert c==1,(n,k)
    L[a+n]=l
open(ROOT+'face.js','w').write('\n'.join(L))
edits({'face.js':[
 ("w = .070 * faceW * (1. - (.20 - .9 * (jawW - 1.)) * pow(t, 1.3)),","w = .070 * faceW * (1. - (.20 - .9 * (jawW - 1.)) * t * t * (1.6 - .6 * t)),"),
 (".0115, .0130), .030);   // 下あご",".0115, .0130), mix(.018, .030, flat));   // 下あご"),
 ("vec3(.0335, .0265, .0345)), .026);                // 口のまわり","vec3(.0335, .0265, .0345)), mix(.012, .026, flat));   // 口のまわり\n  d = sm(d, el(q, vec3(.0325, -.0235, .056 - .02 * flat), vec3(.0215, .0205, .0310)), .020);        // ほおの前の面"),
 ("jawW: .85, chinW: .50, chinY: -.1055,","jawW: .91, chinW: .90, chinY: -.1075,"),
 ]})
