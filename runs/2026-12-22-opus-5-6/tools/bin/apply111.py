# 2回目の横ステップの腕。最後は全員が胸の前でたたみ、その前はセンターだけ腰の高さでたたむ
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'dance.js': [
 ("  down:  [[.112, -.44, .16],", "  lap:   [[-.02, -.30, .27], [.35, -.2, -.9], [.05, -.1, .95], [.15, .75, .4], .35, .7, .1],\n  chest: [[.030, -.165, .17], [.25, -.8, -.4], [-.12, .30, .95], [-.28, 1, -.1], .82, .8, 0],\n  down:  [[.112, -.44, .16],"),
 ("const sideStep = (b, s, [wide, half, fold, late] = ['wide', 'half', 'fold']) =>", "const sideStep = (b, s, [wide, half, fold, late, open = half] = ['wide', 'half', 'fold']) =>"),
 ("[b + 1.63, { a: half, p: [o, .93, 0]", "[b + 1.63, { a: open, p: [o, .93, 0]"),
 ("const LOW = ['wide', 'low', 'low', 'toss'];", "const LOW = ['wide', 'low', 'lap', 'toss', 'half'], CHEST = ['wide', 'half', 'chest', 'toss'];"),
 ("...sideStep(46, 1, LOW).slice(0, -1)]],", "...[...sideStep(46, 1, CHEST).slice(0, -1), [45.97, { a: 'wide' }], [47.04, { a: 'chest' }]].sort((a, b) => a[0] - b[0])]],"),
 ("  if (!linked && (i === 2 || i === 3) && b >= 4.05", "  if (i !== 2 && b > 44.6 && b < 47.6) for (const a of ['aL', 'aR']) { s[a] = mix(s[a], ARMS.chest.flat(), smooth(b, 44.6, 44.95) * (1 - smooth(b, 45.4, 45.8))); s[a][13] = Math.min(s[a][13], .25); }   // 2回目の横ステップ。1度目のたたみはセンターだけが腰の高さで、ほかの人は胸の前。親指を立てるのもセンターだけ\n  if (!linked && (i === 2 || i === 3) && b >= 4.05"),
]})
