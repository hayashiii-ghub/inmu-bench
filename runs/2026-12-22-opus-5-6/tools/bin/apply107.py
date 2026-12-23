# 大写しの2人の肌の明暗。solotone.py の結果(solo_tone*.json の和)を使う
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import json, glob
S='/private/tmp/claude-501/s/787324840394/scratchpad/frames/'; T=[json.load(open(f)) for f in sorted(glob.glob(S+'solo_tone_k*.json'))]
C={i:[[sum(t[i][r][c] for t in T) for c in range(3)] for r in range(6)] for i in ('1','3')}
v=lambda a: 'vec3('+', '.join(f'{x:.3f}' for x in a)+')'
row=lambda r: f"mix({v(C['1'][r])}, {v(C['3'][r])}, w)"
edits({'face.js': [
 ("  if (close > 0.) { vec2 t = clamp(p.yz,", "  if (mild > 0.) { float w = step(.5, beard), y = clamp(r.y * 10., -1.1, .6), s = clamp(p.x * mix(10., -10., w), -.45, .72); c *= exp("+row(0)+' + '+row(1)+' * y + '+row(2)+' * s + '+row(3)+' * y * y + '+row(4)+' * y * s + '+row(5)+" * s * s); }   // 大写しの2人。動画と描画の色の比を約500点で測り、ゆるやかな面として当てはめた補正\n  if (close > 0.) { vec2 t = clamp(p.yz,"),
]})
