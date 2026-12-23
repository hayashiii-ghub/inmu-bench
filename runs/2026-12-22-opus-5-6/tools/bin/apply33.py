exec(open('/private/tmp/claude-501/s/787324840394/scratchpad/bin/ed.py').read())
edits({'stage.js':[
 ("  /** 方位(度, 右が＋)と距離から置き場所を決める */\n  const at = (deg, d) => [Math.sin(deg * TAU / 360) * d, -Math.cos(deg * TAU / 360) * d];",
  "  /** 方位(度, 右が＋)と距離から置き場所を決める。方位は動画のカメラの位置（原点の約4m手前）から測ったもの */\n  const at = (deg, d) => [Math.sin(deg * TAU / 360) * d, 4 - Math.cos(deg * TAU / 360) * d];"),
 (".setRGB(.58, .61, .65), .0009)",".setRGB(.58, .61, .65), .00045)"),
 ("mix(vec3(.020, .028, .037) + vec3(.030, .036, .042) * lamp, vec3(.105, .130, .155), max(sill * (.75 + .25 * r), post * .55)) * step(abs(vWn.y), .3) + vec3(.06, .07, .08) * step(.3, abs(vWn.y));`);",
  "mix(vec3(.008, .011, .015) + vec3(.020, .025, .030) * lamp, vec3(.048, .061, .074), max(sill * (.6 + .4 * r), post * .4)) * step(abs(vWn.y), .3) + vec3(.03, .035, .04) * step(.3, abs(vWn.y));`).replace(...DULL);"),
 ("  const wall = patch(std('#fff', .9), 'town', s => {","  // 遠くの物は、空の映り込みで白っぽく浮かないようにする\n  const DULL = ['#include <aomap_fragment>', 'reflectedLight.indirectSpecular *= .2; reflectedLight.directSpecular *= 0.;'];\n  const wall = patch(std('#fff', .9), 'town', s => {"),
 ("      } else diffuseColor.rgb *= .8 + .2 * n2(vWp.xz * .9 + vId);`);","      } else diffuseColor.rgb *= .8 + .2 * n2(vWp.xz * .9 + vId);`).replace(...DULL);"),
 ("- .16 * smoothstep(.3, .5, abs(fract(vSl.y * 1.6) - .5)));');","- .16 * smoothstep(.3, .5, abs(fract(vSl.y * 1.6) - .5)));').replace(...DULL);"),
 ("'#include <normal_fragment_begin>\\nnormal = normalize(vDir);');","'#include <normal_fragment_begin>\\nnormal = normalize(vDir);').replace(...DULL);"),
 ("(1. + .17 * smoothstep(-.05, .45, big + .5 * puff) - .10 * smoothstep(.0, -.45, big + .3 * puff))","(1.02 + .09 * smoothstep(-.05, .45, big + .5 * puff) - .05 * smoothstep(.0, -.45, big + .3 * puff))"),
 ("rail = std('#7c716c', .42), base = std('#6f6660', .6)","rail = std('#8d827d', .42), base = std('#7a706b', .6)"),
 ]})
