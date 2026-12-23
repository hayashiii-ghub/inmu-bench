exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
s=open(ROOT+'face.js').read(); L=s.split('\n')
for i,l in enumerate(L):
    if l.startswith('  { ...BASE, chinZ: 0, cheekZ: 1, mouthZ: 0, noseZ: 0.112, faceW: .9525'): L[i]=l.replace('chinZ: 0,','chinZ: .006,',1)
    if l.startswith('  { ...BASE, brown: 1, faceW: 1.005'): L[i]=l.replace('chinZ: -0.002,','chinZ: .006,').replace('eyeU: .0032','eyeU: .0036').replace('eyeD: .0023','eyeD: .0026')
    if l.startswith('  { ...BASE, brown: 1, faceW: 1.0125'): L[i]=l.replace('chinZ: 0.001,','chinZ: .006,').replace('eyeU: .0032','eyeU: .0036').replace('eyeD: .0022','eyeD: .0026')
    if l.startswith('  { ...BASE, chinZ: 0, cheekZ: 1, mouthZ: 0, noseZ: 0.112, faceW: .9925'): L[i]=l.replace('chinZ: 0,','chinZ: .006,',1)
open(ROOT+'face.js','w').write('\n'.join(L))
edits({'face.js':[
 ("hGlow = vec3(1., .98, .95) * lit * 1.25 *","hGlow = vec3(1., .98, .95) * lit * 1.25 * mix(.12, 1., shine) *"),
 ("(mouthY + lipU * .85 + .0036 - 9. * q.x * q.x), .0056)","(mouthY + lipU + .0042 - 10. * q.x * q.x), .0052)"),
 ("goat * .62) * 1.15, 0., 1.)","goat * .62) * 1.6, 0., 1.)"),
 # あごの前の面。先が丸く下を向くと真下の陰に入る
 ("vec3(.0205 * chinW, .0190, .0205)), .022);        // あご先","vec3(.0205 * chinW, .0190, .0205)), mix(.022, .012, step(.003, chinZ)));        // あご先"),
 ("c *= mix(1., mix(.96, .86, shine), smoothstep(-.06, -.11, r.y));","c *= mix(1., mix(1.22, .86, shine), smoothstep(-.06, -.10, r.y));"),
 ]})
