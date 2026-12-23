exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'body.js':[
 ("Yc = qrot(p.qC, [0, 1, 0]), lift = Math.max(0, dot(sub(sh, p.C), Yc) - (this.me.sh || 0)), up = mad(sub(sh, p.C), Yc, -lift), fw = qrot(p.qC, [0, 0, 1]);",
  "Yc = qrot(p.qC, [0, 1, 0]), fw = qrot(p.qC, [0, 0, 1]);"),
 ("inv = smooth(-Y[1], -.25, .6);\n",
  "inv = smooth(-Y[1], -.25, .6);\n    // 手を頭のうしろへ回したときだけ、首まわりを残して肩先と前身ごろが持ち上がる。ほかは、えりも肩と一緒に上がる\n    const cap = raise * (1 - near), lift = cap * Math.max(0, dot(sub(sh, p.C), Yc) - this.me.sh), up = mad(sub(sh, p.C), Yc, -lift); this.sink = .020 * cap; this.up = up;\n"),
 ("    // 手を頭のうしろへ回すと、肩先が盛り上がり、前身ごろがえりごと持ち上がる。首まわりは少し下がる\n    const cap = raise * (1 - near); this.sink = .020 * cap; this.up = up;\n    if (lift + cap > .002)",
  "    if (cap > .002)"),
 ("* [.5, 1, 1, .9, .3, 0][m];","* [.4, .8, 1, 1, 1, 1][m];"),
]})
