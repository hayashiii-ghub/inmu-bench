exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
import re
src=open(ROOT+'/hall.js' if not ROOT.endswith('/') else ROOT+'hall.js').read()
m=re.search(r"\{ who: 4, [^,]*,",src).group(0)
edits({'hall.js':[(m, m.replace('{ who: 4,','{ who: 4, glow: [1.78, 1.43, 1.05],'))],
 'body.js':[
 ("vent = smoothstep(1.75, 1.6, vG.y) * smoothstep(.0045, .0005, mid - .007 * (1.75 - vG.y));","vent = smoothstep(1.35, 1.25, vG.y) * smoothstep(.0026, .0004, mid - .0042 * (1.35 - vG.y));"),
 ],
 'dance.js':[
 ("[[-.058, .205, -.112], [1, -.42, .05],","[[-.058, .205, -.112], [1, -.75, .05],"),
 ],
 })
