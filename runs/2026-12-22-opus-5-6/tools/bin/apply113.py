# ひざの向き、回転後に手を下ろす流れ、カット直前の飛び
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'dance.js': [
 ("    const [K, A, m2] = ik(J, ankles[j], BONE.thigh, BONE.shin, qrot(qP, [g * Math.sin(sp), 0, Math.cos(sp)]));",
  "    let knee = qrot(qP, [g * Math.sin(sp), 0, Math.cos(sp)]); if (s.roll) { const leg = unit(sub(ankles[j], J)), X = qrot(qP, [1, 0, 0]), high = smooth(Math.atan2(dot(leg, qrot(qP, [0, 0, 1])), -dot(leg, qrot(qP, [0, 1, 0]))) / D, 40, 70); knee = mix(knee, add(mul(X, g * Math.sin(sp)), mul(cross(leg, X), Math.cos(sp))), high); }   // 転ぶ場面では足が腰より高く上がり、骨盤の前を基準にするとひざが裏返るため、ももと一緒に回す\n    const [K, A, m2] = ik(J, ankles[j], BONE.thigh, BONE.shin, knee);"),
 ("s.rise = [0, up / 1000, fw / 1000];", "s.rise = [0, up / 1000, fw / 1000]; s.roll = i === 3 && w > 0;"),
 ("[27.13, { a: 'up', f: -202,", "[27.13, { only: 'body', f: -202,"),
 ("[27.31, { a: 'up', f: -232,", "[27.33, { a: 'guard', only: 'arms' }], [27.52, { a: 'drop', only: 'arms' }],\n    [27.31, { only: 'body', f: -232,"),
 ("[27.52, { a: 'fold', f: -270,", "[27.52, { only: 'body', f: -270,"),
 ("  down:  [[.112, -.44, .16],", "  guard: [[0, .15, .30], [.55, -.8, .2], [-.2, .95, .2], [-.3, 0, -.95], .3, .3, .1],   // 頭のうしろから顔の前を通って下ろす手\n  drop:  [[0, -.13, .32], [.5, -.7, -.4], [-.15, .1, 1], [-.3, .9, .2], .45, .3, 0],\n  down:  [[.112, -.44, .16],"),
 ("smooth(Math.abs(((b + 30) % 60) - 30), 0, .5), 0, BEATS);", "smooth(Math.abs(((b + 30) % 60) - 30), 0, .5), 0, linked ? BEATS : b < 33.61 ? 33.55 : b < 35.75 ? 35.69 : BEATS);   // 早めに動く人が、カットの前に次の場面の形へ飛ばないようにする"),
]})
