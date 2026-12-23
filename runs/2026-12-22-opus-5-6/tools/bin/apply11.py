exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'face.js').read(); L=s.split('\n')
for i,l in enumerate(L):
    if l.startswith('  { ...BASE,') and 'heel: 0' not in l: L[i]=l.replace('{ ...BASE,','{ ...BASE, flat: .15,',1)
open(ROOT+'face.js','w').write('\n'.join(L))
edits({'face.js':[
 ("mouthZ heel brown browP'.split","mouthZ heel brown browP flat'.split"),
 ("brown: 0, browP: .58 };","brown: 0, browP: .58, flat: 1 };"),
 ("n = mix(4., 3., smoothstep(-.038, -.085, p.y));","n = mix(mix(2.6, 4., flat), mix(2., 3., flat), smoothstep(-.038, -.085, p.y));"),
 ("vec3 c = uSkin * mix(1., 1.75, uHall * (1. - shine));","vec3 c = uSkin * mix(vec3(1.), vec3(2.1, 2.0, 1.45), uHall * (1. - shine));"),
 (".62 * g(length((q.xy - vec2(.0142, .0035)) * vec2(1.25, .85)), .0085)",".62 * (1. - .6 * uHall) * g(length((q.xy - vec2(.0142, .0035)) * vec2(1.25, .85)), .0085)"),
 ],
 'body.js':[
 ("{ color: '#0a090a', n: 11000, k: 12, clump: .5, tufts: 420, wide: .0005,","{ color: '#0a090a', n: 14000, k: 12, clump: .34, tufts: 900, wide: .00046,"),
 ("[mix(.118, .112, f) * (.80 + .30 * rnd()),","[mix(.112, .108, f) * (.90 + .16 * rnd()),"),
 ]})
