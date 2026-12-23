# 2つ目のカットのセンター: 腰と胸を別々に動かし、拍の半分ごとの弾みを動画のベルトと口の位置に合わせる
exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'dance.js': [
 ("const [on, y, p, r, dx, dy, X, Z] = HEADS[i](B); s.look = [on / 100, y, p, r]; s.nudge = [dx / 1000, dy / 1000];", "const [on, y, p, r, dx, dy, X, Z, up = 0, fw = 0, hip = 0] = HEADS[i](B); s.look = [on / 100, y, p, r]; s.nudge = [dx / 1000, dy / 1000, hip / 1000]; s.rise = [0, up / 1000, fw / 1000];"),
 ("P[0] += s.nudge[0]; P[1] += s.nudge[1]; }", "P[0] += s.nudge[0]; P[1] += s.nudge[1]; P[2] += s.nudge[2]; }"),
 ("  return rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 });", "  return { ...rig(s, { ...me, x: me.x + X / 1000, z: me.z + Z / 1000 }), hang: !linked && i === 2 && b >= 4.05 && b < 8.04 ? 0 : 1 };"),
 ("const C = add(add(P, qrot(qP, [0, .2, 0])), qrot(qC, [0, BONE.spine - .2, 0]));", "const C = add(add(add(P, qrot(qP, [0, .2, 0])), qrot(qC, [0, BONE.spine - .2, 0])), s.rise || [0, 0, 0]);   // 弾むときは、腰と胸が別々に動く"),
]})
import json,subprocess,os
subprocess.run(['node','/private/tmp/claude-501/s/787324840394/scratchpad/shot/headset.mjs'],check=True,env={**os.environ,'APP':ROOT})
