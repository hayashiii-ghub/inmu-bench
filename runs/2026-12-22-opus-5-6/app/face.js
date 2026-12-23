// 5人の顔。頭の形・まぶた・口はすべて GLSL の距離関数で、頂点では表面の位置、画素では法線・色・つやを同じ式から求める。
// 頭の座標は m。原点は両目の高さ・耳の穴の奥行き、+z が顔の正面、+x が踊り手の左。
(function () {
'use strict';
const FRONT = 1.03;   // まぶたと口を細かくするため、頂点を正面へ寄せる強さ

// ───── 顔立ち。長さは動画の目印の点から測った（両目の間 64mm 換算） ─────
const NAMES = 'faceW jawW chinW chinY cheekZ browZ eyeU eyeD eyeT crease noseY noseW noseZ bridge mouthY mouthW lipU lipD brow0 brow1 brow2 browT browD stubble beard age shine hood jawY full chinZ mouthZ heel brown browP boxy upturn cheekT eyeZ maskZ foreZ oval ramus groove ridge eyeX browR sock conv close browL chinS browS lidY keen mild browX fade back'.split(' ');
const BASE = { faceW: 1, jawW: 1, chinW: 1, chinY: -.119, cheekZ: 1, browZ: 1, eyeU: .0046, eyeD: .0032, eyeT: .0013, crease: .35, noseY: -.0485, noseW: .0188, noseZ: .1235, bridge: 1, mouthY: -.0675, mouthW: .0255, lipU: .0062, lipD: .0085, upturn: 0, cheekT: 0, eyeZ: 0, maskZ: 0, foreZ: 0, oval: 0, ramus: 0, groove: 0, ridge: 0, eyeX: 0, browR: 0, sock: 0, conv: 0, close: 0, browL: .0500, chinS: 0, browS: .0105, lidY: 0, keen: 0, mild: 0, browX: 0, fade: 0, back: 0, brow0: .0189, brow1: .0234, brow2: .0182, browT: 1, browD: 1, stubble: .25, beard: 0, age: .3, shine: 1, hood: .3, jawY: 0, full: 1, chinZ: 0, mouthZ: 0, heel: 1, brown: 0, browP: .58, boxy: 1 };
const FACES = [
  { ...BASE, boxy: .15, chinZ: .006, cheekZ: 1, mouthZ: 0, noseZ: 0.112, faceW: 0.9825, jawW: 0.8574, chinW: 0.8471, chinY: -0.1089, full: 1, jawY: 0.006, eyeU: 0.0030, eyeD: 0.0024, eyeT: 0, noseY: -0.0418, noseW: 0.018, mouthY: -0.0648, mouthW: 0.023, lipU: 0.0052, lipD: 0.0097, brow0: .0168, brow1: .0190, brow2: .0125, browP: .48, crease: .5, browT: 1.15, browD: 1, stubble: .15, shine: 0.18, skin: '#926960', lip: '#7e4843', hall: { open: .30 } },
  { ...BASE, boxy: .15, earZ: .010, brown: 1, faceW: 0.975, jawW: 0.8495, chinW: 0.837, chinY: -0.1066, full: 1, jawY: 0.006, eyeU: .0036, eyeD: .0026, eyeT: 0, noseY: -0.043, noseW: 0.0195, mouthY: -0.0685, mouthW: 0.028, lipU: 0.0103, lipD: 0.0096, brow0: .0128, brow1: .0162, brow2: .0128, browP: .45, noseZ: 0.11, cheekZ: 1, browZ: 1, chinZ: .006, mouthZ: 0.002, crease: .6, bridge: 1.1, browT: 1.25, browD: 1, stubble: .3, shine: 0.22, skin: '#95675f', lip: '#7d4947', ear: .9, moles: [[.045, -.054, .0009], [.053, -.012, .0012], [.028, -.039, .0009], [.024, -.035, .0007]], hall: { open: .40, browT: 1.05, brow0: .0142, brow1: .0140, brow2: .0098 }, solo: { faceW: 1.0457, jawW: 0.8526, chinW: 0.7176, chinY: -0.1101, jawY: 0.005, chinZ: -0.0091, mouthZ: -0.0064, mouthY: -0.066, mouthW: 0.0229, noseY: -0.0429, noseZ: 0.1145, noseW: 0.0197, browZ: 0.9553, foreZ: 0.0028, maskZ: 0.0007, cheekZ: 1.6852, heel: 0.367, full: 1.0194, lipU: 0.0088, lipD: 0.0111, eyeX: 0.0006, eyeZ: 0.0026, upturn: 0.0022, ridge: 0.0082, chinS: -0.0047, brow0: 0.0128, brow1: 0.0184, earX: .0778, earY: 0.0013, earZ: 0.0159, ear: 0.9123, moles: [[.0436, -.0526, .0009], [.0300, -.0364, .0009], [.0257, -.0316, .0007], [.0590, -.0136, .0008]], mild: 1, lip: '#8a525a', earW: 1.0, browD: .94 } },
  { ...BASE, boxy: .15, chinZ: .006, cheekZ: 1, mouthZ: 0, noseZ: 0.1095, earZ: .012, earW: 1.34, heel: 1.5, upturn: .0030, crease: .45, faceW: 1.09, jawW: .965, chinW: 1.06, chinY: -.1255, full: 1.3, jawY: 0, eyeU: 0.0044, eyeD: 0.0044, eyeT: 0, noseY: -.0478, browL: .0555, chinS: .012, noseW: .02, mouthY: -.0700, mouthW: 0.0258, lipU: 0.0087, lipD: 0.0130, brow0: .0165, brow1: .0225, brow2: .0108, browP: .70, browS: .0065, lidY: -.0026, keen: 1, browT: 1.10, browD: 1.08, shine: 1, stubble: 1, skin: '#b18073', lip: '#9c4d54', side: { browP: .58, browS: .0105, lidY: 0, keen: 0, stubble: .55, faceW: 0.9514, jawW: 0.8536, chinW: 0.89, chinY: -0.1116, cheekZ: 1.0902, browZ: 1.6424, noseY: -0.0396, noseW: 0.0217, noseZ: 0.1163, mouthY: -0.0623, mouthW: 0.0257, lipU: 0.0088, lipD: 0.0112, upturn: 0.001, jawY: -0.0121, full: 1.4587, chinZ: 0.0032, mouthZ: -0.0006, heel: 1.0492, brow0: 0.0172, brow1: 0.0205, brow2: 0.0178, eyeZ: 0.0037, maskZ: 0.0069, foreZ: 0.002, oval: -0.6654, ramus: 0.0342, ridge: 0.0099, eyeX: -0.0009, bridge: 0.62, eyeD: 0.0029, eyeU: 0.0043, groove: .0025, browR: .010, sock: .002, conv: .317, close: 1, crease: .15, shine: .72, brown: 1, browT: 1.12, browD: .88, lip: '#9a5c66', moles: [[-.0046, -.0425, .0011], [.0096, -.009, .0010], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], earY: -0.0055, earZ: 0.0148, ear: 0.982, earW: 1.227, earX: 0.0721, earTurn: [-0.272, -0.601] }, moles: [[-.0058, -.0490, .0018], [.0096, -.010, .0011], [-.008, .051, .0007], [.036, .036, .0006], [.048, -.072, .0006], [.039, -.086, .0007]], hall: { open: -.10, browP: .58, browS: .0105, lidY: 0, keen: 0, faceW: 1.03, jawW: .925, chinW: .83, full: 1, noseY: -.0418, browL: .0500, chinS: 0, eyeU: .0038, eyeD: .0039, browD: 1.08, chinY: -.106, mouthY: -.0655, lipD: .0116, brow0: .0150, brow1: .0174, brow2: .0150, stubble: .3, browT: 1.36, lip: '#84503f' } },
  { ...BASE, boxy: .15, brown: 1, faceW: 0.995, jawW: 1.043, chinW: 1.012, chinY: -0.1094, full: 1.05, jawY: 0.004, eyeU: .0036, eyeD: .0026, eyeT: 0, noseY: -0.0407, noseW: 0.0202, mouthY: -0.0664, mouthW: 0.0237, lipU: 0.0105, lipD: 0.0136, brow0: .0132, brow1: .0180, brow2: .0128, browP: .42, noseZ: 0.1108, cheekZ: 1, browZ: 1, chinZ: .006, mouthZ: 0.002, crease: .4, browT: 1.1, browD: .9, stubble: .5, beard: 1, shine: 0.22, skin: '#976b61', lip: '#774241', ear: .82, moles: [[-.052, -.028, .0015], [-.042, -.062, .0008], [-.004, .057, .0007], [.040, .042, .0007]], solo: { faceW: 1.0335, jawW: 0.8962, chinW: 0.5565, chinY: -0.1123, jawY: 0.0074, chinZ: 0.0083, mouthZ: -0.0036, mouthY: -0.0617, mouthW: 0.0234, noseY: -0.0402, noseZ: 0.12, noseW: 0.0205, browZ: 1.3202, foreZ: -0.0039, maskZ: 0.0081, cheekZ: 1.1641, heel: 0.7388, full: 0.8934, lipU: 0.012, lipD: 0.0105, eyeX: -0.0013, eyeZ: 0.005, upturn: 0.0032, ridge: 0.0065, chinS: 0.0061, brow0: 0.0155, brow1: 0.022, earX: .0768, earY: 0.0016, earZ: 0.0076, ear: 0.9179, moles: [[-0.0554, -0.0206, 0.0015], [-0.0426, -0.0494, 0.0008], [-0.0096, 0.05, 0.0007], [0.0351, 0.0368, 0.0007], [-0.0287, -0.079, 0.0007]], mild: 1, browX: .010, browP: .45, brow2: .0140, lip: '#874c55', earW: 1.18, browD: .94 }, hall: { open: .14, beard: .6, stubble: .3, browT: .92, browD: 1.08, browL: .0440 } },
  { ...BASE, boxy: .15, earZ: .010, chinZ: .006, cheekZ: 1, mouthZ: 0, noseZ: 0.112, faceW: 0.9625, jawW: 0.9365, chinW: 0.729, chinY: -0.109, full: 1, jawY: 0.006, eyeU: 0.0038, eyeD: 0.0030, eyeT: 0, noseY: -0.0424, noseW: 0.0168, mouthY: -0.067, mouthW: 0.0257, lipU: 0.0082, lipD: 0.0117, brow0: .0155, brow1: .0200, brow2: .0135, browP: .48, crease: .35, browT: 1.12, browD: 1, stubble: .1, shine: 0.2, skin: '#986e65', lip: '#7e4a46', hall: { open: .12, brow0: .0128, brow1: .0170, brow2: .0112, browT: .98 } },
];
FACES.push({ ...FACES[1], faceW: 1.03, jawW: .92, jawY: .008, chinW: .90, chinY: -.1090, eyeU: .0035, eyeD: .0036, noseY: -.0410, upturn: .003, noseW: .0207, noseZ: .112, mouthW: .0252, cheekT: .9, lipU: .0120, lipD: .0122, brow0: .0115, brow1: .0205, brow2: .0190, browP: .55, browL: .0330, browT: .90, browD: .22, stubble: .06, shine: .45, boxy: .45, full: 1.3, ear: .84, earX: .0790, earY: .009, earZ: .027, foreZ: -.003, fade: 1, back: .39, brown: 0, skin: '#94705f', lip: '#90514a', moles: [] },   // 食堂の料理人
  { ...FACES[4], browT: .7, browD: .6, stubble: 0, shine: .1, skin: '#9d7059', lip: '#8d554c' });   // 給仕

const HEAD = /* glsl */`
uniform float F[${NAMES.length}]; uniform vec4 uE, uB, uX;   // 口 [開き(m), 幅の増減(割合), 口角の上下(m), 上くちびるの上下(m)] / 目 [まゆの上下(m), まゆを寄せる, 視線x, 視線y] / [あごの角度, まぶた 0=ふだん 1=閉じる, 笑い, 口とあごを踊り手の右うしろへ寄せる量(m)]
${NAMES.map((n, i) => `#define ${n} F[${i}]`).join('\n')}
#define gapH uE.x
#define wide uE.y
#define corner uE.z
#define lift uE.w
#define jaw uX.x
#define blink uX.y
#define smile uX.z
#define pucker (max(-wide, 0.) / .34)
#define SLIDE (jaw * vec3(0., -.012, .042))
const vec3 HINGE = vec3(0., -.014, .012), EYE0 = vec3(.032, 0., .0752); const float EYER = .0122, EYEW = .0146;   // 目の中心・玉の半径・切れ長の半分
#define EYE (EYE0 + vec3(eyeX, 0., eyeZ))
float el(vec3 p, vec3 c, vec3 r) { p -= c; float a = length(p / r), b = length(p / (r * r)); return a * (a - 1.) / max(b, 1e-4); }
float sm(float a, float b, float k) { float h = max(k - abs(a - b), 0.) / k; return min(a, b) - h * h * k * .25; }
float sx(float a, float b, float k) { return -sm(-a, -b, k); }
float cone(vec3 p, vec3 a, vec3 b, float ra, float rb) { vec3 d = b - a; float t = clamp(dot(p - a, d) / dot(d, d), 0., 1.); return length(p - a - d * t) - mix(ra, rb, t); }
float seg(vec2 p, vec2 a, vec2 b) { vec2 d = b - a; return length(p - a - d * clamp(dot(p - a, d) / dot(d, d), 0., 1.)); }
float g(float x, float w) { x /= w; return exp(-x * x); }
/** 目の開きの上下の縁。u は目の中での横位置 -1=目頭 1=目尻。目頭は下まぶたと同じ高さまで下がる */
float away = 0.;   // 横顔で、輪かくのきわに見える奥の目を塗るあいだだけ1。奥の目は目尻が隠れ、開いて見える
vec2 lidEdge(float u, float shut) {
  float v = clamp(u, -1., 1.), line = lidY - .0017 + (.0009 + eyeT) * v - .0006 * g(v + 1., .25), a = (eyeU + .0017) * pow(max(1. - pow(abs(v), v < 0. ? 2.5 : 2.2), 0.), .74), b = max(eyeD - .0017, .0008) * pow(max(1. - pow(abs(v), 2.4), 0.), .7);
  float z = 1. - mix(.70, .15, away) * close * smoothstep(-.5, .7, v); z *= 1. - .62 * mild * smoothstep(.10, .95, v); a *= z; b *= z;   // 横顔の大写しでは笑って目を細め、目尻へ向けてくさび形に細くなる
  return line + vec2(mix(a, -b * .75, shut), -b);
}
/** 閉じた口の線。中央がわずかに下がり、口角へ向けて浅く波打つ */
float mouthLine(float x) { float u = x / mouthW; return mouthY - .0008 * g(u, .22) + .0007 * g(u - .5, .28) - .0006 * u * u; }
/** 顔の前面。目の下から口の横までひと続きで、下ほど前へ出る。ほおの高さでは横に平たく、口から下は丸くすぼまる */
float mask(vec3 p) {
  float t = clamp((-.052 - p.y) / (-.050 - chinY), 0., 1.2), w = .070 * faceW * (1. - (.20 - .9 * (jawW - 1.)) * t * t * (1.6 - .6 * t)), n = mix(mix(3.4, 4., boxy), mix(2., 3., boxy), smoothstep(-.012, -.070, p.y)); n = mix(n, 1.9, oval);
  p.z += .18 * (p.y + .052); float k = heel * smoothstep(0., 1., t), zc = .010 + .040 * k + .012 * close;   // 下あごの角は耳の下にあり、下ほど前へ寄る
  vec3 r = vec3(w, p.y > -.052 ? .112 : -.050 - chinY, p.z > zc ? .0925 + maskZ - zc : max(.045 - .012 * k - ramus, .012)), u = (p - vec3(0., -.052, zc)) / r; float xn = pow(max(abs(u.x), 1e-4), n), a = sqrt(xn + u.y * u.y + u.z * u.z);
  return a * (a - 1.) / max(length(vec3(n * .5 * xn / max(abs(u.x), 1e-4), u.yz) / r), 1e-3);
}
/** 安静時の顔。中が負。bx は口の広がりで動かす前の横位置。土台は引き伸ばさず、くちびるだけがその丸みに沿ってすべる */
float face(vec3 p, float bx) {
  vec3 q = vec3(abs(p.x), p.yz), b = vec3(abs(bx), p.yz);
  float d = el(b, vec3(0., .037, -.0165), vec3(.0765, .0755, .0825));                               // 頭のうしろ
  d = sm(d, sm(el(b, vec3(0., -.004, -.036), vec3(.0640, .0520, .0560)), cone(b, vec3(0., -.025, -.036), vec3(0., -.066, -.036), .0500, .0470), .015), .02);   // えりあし
  d = sm(d, el(b, vec3(0., .041, .0235), vec3(.0665, .052, .0705 + foreZ + .003 * (browZ - 1.))), .03);     // ひたい
  d = sm(d, mask(b), .022);
  d = sm(d, cone(b, vec3(.0635 * faceW, -.004, .010), vec3(.0525 * faceW, -.017, .0535 + .012 * (cheekZ - 1.)), .0085, .0098), .028);   // ほお骨
  d -= .008 * (full - 1.) * g(length((b - vec3(.047, -.066, .060)) * vec3(1., .8, .7)), .019);         // ほおの肉
  d = sm(d, cone(b, vec3(.0525 * jawW, -.056 + jawY, .004 + .022 * close), vec3(.0205 * chinW, chinY + .0165, .073 + chinZ), .0115, .0130), mix(.018, .030, boxy));   // 下あご
  d = sm(d, el(b, vec3(0., chinY + .0190, .0755 + chinZ), vec3(.0205 * chinW, .0190, .0205)), mix(.022, .012, step(.003, chinZ)) + chinS);        // あご先
  d = sm(d, el(b, vec3(0., mouthY + .002, .0675 + mouthZ), vec3(.0315, .0265, .0345)), mix(.012, .026, boxy) + chinS);   // 口のまわり
  d = sm(d, el(b, vec3(.0325, -.0235, .056 - .02 * boxy), vec3(.0215, .0205, .0310)), .020);        // ほおの前の面
  d = sm(d, el(b, vec3(.0520, .0070, .0450), vec3(.0170, .0260, .0245)), .016);                      // 目尻の外
  d = sx(d, -el(b, vec3(.0335, .0040, .1045 + sock), vec3(.0225, .0115, .0168)), .02);                     // 眼窩
  d = sm(d, cone(b, vec3(.001, .0205, .0868 + ridge - browR), vec3(.05, .0195, .0655 + ridge - browR), .0072 * browZ + browR, .0062 + browR), .02); // まゆの骨
  float lid = length((q - EYE) * vec3(.9, q.y < 0. ? .70 : 1., 1.)) - EYER - .0016;
  d = sm(d, lid, .011);
  float ey = q.y - (lidEdge((q.x - EYE.x) / EYEW, 0.).x + .0034 + .0012 * hood), ex = (q.x - EYE.x) / EYEW;
  d += .0007 * crease * g(ey, .0010) * smoothstep(1.35, .7, abs(ex)) * step(.07, q.z);              // ふたえの溝
  d -= .0007 * mix(.35, 1., boxy) * g(ex * .8, .8) * g(q.y - lidEdge(ex, 0.).y + .0030, .0020) * step(.07, q.z);         // 涙袋
  d += .0003 * age * g(seg(q.xy, vec2(.018, -.0095), vec2(.034, -.0165)), .0030) * step(.05, q.z);   // 目の下の溝
  d += groove * g(seg(q.xy, vec2(noseW + .0045, noseY + .012), vec2(mouthW + .0070, mouthY - .002)), .0075) * step(.05, q.z);   // 鼻の横から口の横へのくぼみ
  // 鼻: すじ・わきの面・鼻先・小鼻
  d = sm(d, cone(q, vec3(0., .004, .0822), vec3(0., noseY + .0118 + upturn, noseZ - .0130), .0074 * bridge, .0068), .022);
  d = sm(d, cone(q, vec3(.0040, -.010, .0805), vec3(.0090, noseY + .0105, noseZ - .0270), .0045, .0084), .026);
  d = sm(d, el(q, vec3(0., noseY + .0084 + upturn, noseZ - .0100), vec3(.0108, .0072, .0100)), .010);
  d = sm(d, el(q, vec3(noseW - .0074, noseY + .0078, noseZ - .0228), vec3(.0078, .0078, .0112)), .0055);
  d = sm(d, el(q, vec3(0., noseY + .0040, noseZ - .0195), vec3(.0040, .0050, .0100)), .005);
  d += .0013 * g(seg(q.xy, vec2(noseW - .0030, noseY + .0170), vec2(noseW + .0026, noseY + .0060)), .0024) * smoothstep(.074, .084, q.z) * smoothstep(noseY + .0195, noseY + .0095, q.y);   // 小鼻のきわ
  d += .0009 * g(length((q.xy - vec2(.0082, noseY + .0020)) * vec2(1., 1.6)), .0036) * smoothstep(.090, .098, q.z);                        // 鼻の穴のくぼみ。奥は色で描く
  if (close > 0.) d = sx(d, -el(b, vec3(.0790, -.0155, .0060), vec3(.0170, .0150, .0120)), .003);   // 耳のくぼみの下
  // くちびる
  float mu = q.x / mouthW, ends = smoothstep(1.05, .8, mu); vec3 l = q; l.z += 30. * pow(max(q.x - .012, 0.), 2.) + 17. * (b.x * b.x - q.x * q.x);
  d = sm(d, el(l, vec3(.0058, mouthY + lipU * .52, .0985 + mouthZ), vec3(.0125, lipU * .72, .0082)), .004);
  d = sm(d, el(l, vec3(.0150, mouthY + lipU * .30, .0935 + mouthZ), vec3(.0115, lipU * .5, .0082)), .004);
  d = sm(d, el(l, vec3(0., mouthY - lipD * .52, .0965 + mouthZ), vec3(.0178, lipD * .62, .0092)), .005);
  d += .0028 * mix(1., .30, mild) * g(p.y - mouthLine(q.x), .0012) * ends;
  d += .0011 * g(q.x, .0042) * smoothstep(mouthY + .005, mouthY + .010, p.y) * smoothstep(noseY + .002, noseY - .003, p.y) * step(.09, q.z);   // 人中
  d += .0022 * g(p.y - mouthY + lipD * 1.45 + .0035, .0048) * g(q.x, .021) * step(.07, q.z);         // 下くちびるの下
  d += (.0007 * age + .0013 * smile * mix(.45, 1., shine)) * mix(1., .35, close) * g(seg(q.xy, vec2(noseW + .003, noseY + .004), vec2(mouthW + .0095, mouthY + .001)), mix(.0030, .0052, smile)) * step(.06, q.z);   // ほうれい線
  return d;
}
/** 口の開きの上下の縁（表情つき） */
vec3 mouthEdge(float x) {
  float w = mouthW * (1. + wide), u = min(abs(x) / w, 1.), o = mix(pow(max(1. - pow(u, 2.3), 0.), .62), pow(max(1. - u * u * u, 0.), 1.15), keen), t = mix(1. - u * u, o, smoothstep(.001, .008, gapH)), c = mouthY + corner;
  return vec3(mix(c, mouthY + lift, t), mix(c, mouthY + lift - gapH, mix(t, mix(o, pow(max(1. - u * u, 0.), 1.3), close), smoothstep(.001, .004, gapH))), w);
}
/** 表情で動いた点を、安静時の点へ戻す */
vec3 rest(vec3 p) {
  float ax = abs(p.x), th = jaw; vec3 m = mouthEdge(p.x), h = p - HINGE - SLIDE, r = p;   // あごは関節で回るだけでなく、前へすべりながら開く
  float o = max(ax - m.z, 0.), soft = .0005 + o * .85, w = 1. - smoothstep(m.y - soft, m.x + soft, p.y);
  float up = (m.x - mouthY) * g(max(p.y - m.x, 0.), .017) * g(o, .02);
  vec3 j = vec3(h.x, h.y * cos(th) + h.z * sin(th), h.z * cos(th) - h.y * sin(th)) + HINGE;
  float near = g(max(m.y - p.y, 0.), .013) * g(o, .016), lipY = p.y - (m.y - mouthY), big = smoothstep(.004, .014, gapH) * (1. - close);
  if (big > 0. && p.y < mouthY + corner) {   // 大きく開いた口のわきは縁が縦に近い。縦の距離で測るとくちびるが二重に出るので、縁までの距離で測る
    float H = max(gapH + corner - lift, .004), u = ax / m.z, v = max((mouthY + corner - p.y) / H, .03 * keen), a = mix(2.3, 3., keen), b = mix(1.613, .87, keen), D = max((pow(u, a) + pow(v, b) - 1.) / length(vec2(a * pow(u, a - 1.) / m.z, b * pow(v, b - 1.) / H)), 0.);
    near = mix(near, g(D, .013), big); lipY = mix(lipY, mouthY - D * mix(1., .80, keen) * smoothstep(0., .35, v), big);
  }
  r.y = mix(p.y - up, mix(j.y, lipY, near), w); r.z = mix(p.z, j.z, w * (1. - .5 * near));
  float mw = g(r.y - mouthY, .019) * g(o, .028);
  r.x = p.x * mix(1., mouthW / m.z, mw); r.y = mouthY + (r.y - mouthY) * mix(1., mix(.52, .70, smoothstep(-.003, .003, r.y - mouthY)), close * pucker * mw);   // すぼめたくちびるは厚くなる
  r.z -= (pucker * .0125 * (1. + close * mix(-.26, .30, smoothstep(-.005, .003, r.y - mouthY))) - smile * .0035) * g(length(vec2(p.x, r.y - mouthY)), .021) * step(.05, p.z);
  float ch = g(length(vec2(ax - .042, p.y + .031)), .021) * smoothstep(.020, .050, p.z); r.y -= .0040 * smile * ch; r.z -= .0070 * smile * ch;   // 笑うとほおが上がる
  r.z += smile * smoothstep(.020, .050, p.z) * (.0090 * g(length(vec2(ax - m.z - .001, p.y - mouthY - corner)), .0125) - .0050 * g(length(vec2(ax - .053, p.y + .054)), .018));
  float br = g(p.y - .023, .013) * smoothstep(.075, .05, ax) * step(.04, p.z); r.y -= uB.x * br; r.x -= sign(p.x) * uB.y * -.0032 * br * g(ax - .018, .014); r.y += uB.y * .0030 * br * g(ax - .016, .012);
  return r;
}
vec3 skew(vec3 p) { float k = uX.w * smoothstep(-.016, -.072, p.y); return vec3(p.x + k, p.y, p.z + k); }
/** 口が開いているところは、奥へくぼませる */
float head(vec3 p) {
  if (p.z < 0.) p.z *= 1. + back;   // 後頭部の奥行きを縮める
  p = skew(p); float d = face(rest(p), p.x);
  if (gapH > .003 && p.z > .05) { vec3 m = mouthEdge(p.x); d += .020 * (1. - close) * smoothstep(0., .0035, min(min(p.y - m.y, m.x - p.y), m.z - abs(p.x))); }
  return d;
}
vec3 surf(vec3 dir) { float t = .165; for (int i = 0; i < 14; i++) t -= head(dir * t) * .92; return dir * t; }
vec3 grad(vec3 p, float e) { const vec2 k = vec2(1., -1.); return normalize(k.xyy * head(p + k.xyy * e) + k.yyx * head(p + k.yyx * e) + k.yxy * head(p + k.yxy * e) + k.xxx * head(p + k.xxx * e)); }
float hash(vec3 p) { p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float noise(vec3 x) { vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f); return mix(mix(mix(hash(i), hash(i + vec3(1, 0, 0)), f.x), mix(hash(i + vec3(0, 1, 0)), hash(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(hash(i + vec3(0, 0, 1)), hash(i + vec3(1, 0, 1)), f.x), mix(hash(i + vec3(0, 1, 1)), hash(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
`;

/** 生えぎわの高さ。角度は 0=正面 180=うしろ */
const ANG = [0, 28, 42, 54, 62, 70, 78, 84, 108, 130, 180];
const LINE = /* glsl */`
uniform float H[11], A[11];
float hairY(float a) { a = abs(a) * 57.29578; for (int i = 0; i < 10; i++) if (a < A[i + 1]) return mix(H[i], H[i + 1], (a - A[i]) / (A[i + 1] - A[i])); return H[10]; }
`;

/** 光は動画と同じく、正面の左右ななめ上の2つ。目の光と鼻先のつやが2つずつあることから割り出した */
const KEYS = [new THREE.Vector3(-.58, .56, .60).normalize(), new THREE.Vector3(.60, .52, .60).normalize()], vec = v => `vec3(${v.toArray().map(x => x.toFixed(4))})`;

const PAINT = /* glsl */`
uniform float uMess, uHall, uFill, uShade, uSkew, uFar; uniform vec3 uTone[6], uForm[22], uGlow, uSkin, uLip, uHair, uMole[8]; uniform vec2 uScalp;   // ほくろ [x, y, 半径] / 頭皮の色の濃さ, 短い毛の点々
varying vec3 vLoc; varying vec3 vCam;
uniform mat3 normalMatrix;
vec3 hN = vec3(0., 0., 1.), hC = vec3(0., 0., 1.), hGlow = vec3(0.); float hR = .5, hAO = 1., hRim = 1., hSpec = 1., hCoat = 0., hCR = .23;
/** 口の中: 上下の歯列（放物線の曲面）と舌 */
float star = 0.;   // センターの正面だけ1。大写しがあるので、目・歯・まゆを細かく描く
vec3 inside(vec3 o, vec3 d) {
  vec3 col = mix(vec3(.030, .007, .006) * mix(1., 1.2, uHall), mix(vec3(.022, .005, .005), vec3(.055, .009, .008), smoothstep(.5, .85, smile)), close); col = mix(col, mix(vec3(.045, .008, .007), vec3(.240, .098, .112), smoothstep(.012, .002, abs(o.x))), close * smoothstep(.2, .6, pucker)); float up = close * smoothstep(.6, .9, smile), agape = close * smoothstep(.0240, .0270, gapH); float th = jaw, best = 1e3; hN = normalize(vec3(0., .2, 1.)); hR = .6; hSpec = .2;
  for (int k = 0; k < 2; k++) {
    vec3 a = o, e = d; if (k == 1) { a -= HINGE + SLIDE; a = vec3(a.x, a.y * cos(th) + a.z * sin(th), a.z * cos(th) - a.y * sin(th)) + HINGE; e = vec3(e.x, e.y * cos(th) + e.z * sin(th), e.z * cos(th) - e.y * sin(th)); }
    float Z = (k == 0 ? .0968 : .0935) + mouthZ, K = 26., A = K * e.x * e.x, B = e.z + 2. * K * a.x * e.x, C = a.z - Z + K * a.x * a.x, D = B * B - 4. * A * C;
    if (D < 0.) continue; float t = 2. * C / (-B + sqrt(D)); if (t < 0. || t > best) continue; vec3 h = a + e * t; float ax = abs(h.x);
    float w = k == 0 ? (ax < .0083 ? ax / .0083 : ax < .0148 ? (ax - .0083) / .0065 : ax < .0222 ? (ax - .0148) / .0074 : fract((ax - .0222) / .0072)) : (ax < .0052 ? ax / .0052 : ax < .0110 ? (ax - .0052) / .0058 : ax < .0176 ? (ax - .0110) / .0066 : fract((ax - .0176) / .0070)), edge = min(w, 1. - w);
    float tip = k == 0 ? mouthY - .0020 - .0034 * star * smoothstep(-.002, .003, lift) + .0070 * agape + .010 * pucker + .0022 * pow(ax / .02, 2.) + (mix(.0005, .0014, close) * pow(abs(w - .5) * 2., 4.) + (ax > .0083 && ax < .0148 ? .0009 : 0.)) * (1. - uHall) : mouthY - .0018 - mix(.40, .80, star) * max(gapH - .011, 0.) + .021 * jaw - .012 * pucker - .0060 * smile + .0130 * up - .0085 * agape - .0010 * pow(ax / .02, 2.) - .0006 * pow(abs(w - .5) * 2., 4.);
    float root = k == 0 ? mouthY + .0074 : mix(mouthY - .0098 + .021 * jaw, tip - .0080, max(close, star)), s = k == 0 ? 1. : -1.;
    if ((h.y - tip) * s > 0. && ax < .031) { best = t; bool gum = (h.y - root) * s > -.0012 * pow(abs(w - .5) * 2., 2.); float cov = smoothstep(0., .0008, (h.y - tip) * s); col = gum ? vec3(.36, .12, .11) : mix(vec3(1.02, .95, .88), vec3(.95, .76, .70), close) * mix(vec3(1.), vec3(.56, .50, .46), uHall) * mix(smoothstep(mix(-.16, -.05, star), mix(.06, .16, close), edge), 1., .8 * uHall) * mix(1., .5, smoothstep(.012, .03, ax)) * mix(1., k == 0 ? .30 : .55, star * smoothstep(.0085, .0150, ax) * smoothstep(.012, .017, gapH)) * mix(1., 1.30, star) * mix(1., .10, star * smoothstep(.0120, .0175, ax)); col = mix(vec3(.030, .007, .006), col, cov);
      hN = normalize(vec3(2. * K * h.x + sign(h.x) * (w - .5) * .7 * (1. - uHall), k == 0 ? .1 : -.1, 1.)); hR = .28; hSpec = mix(1., .2, uHall); col *= mix(1., .62, smoothstep(.0, .012, t)); }
  }
  if (best > 1e2) { vec3 a = o - HINGE - SLIDE; a = vec3(a.x, a.y * cos(th) + a.z * sin(th), a.z * cos(th) - a.y * sin(th)) + HINGE; vec3 e = vec3(d.x, d.y * cos(th) + d.z * sin(th), d.z * cos(th) - d.y * sin(th)), c = vec3(0., mouthY - .0128 + .0045 * smile + .0090 * max(up, close * smoothstep(.25, .45, smile)) - .0045 * agape, .0650 + .0050 * smile), r = vec3(.0188, .0106, .0255) * (1. + .12 * up), m = (a - c) / r, n = e / r; float A = dot(n, n), B = dot(m, n), D = B * B - A * (dot(m, m) - 1.);
    if (D > 0. && star * pucker < .3) { float t = (-B - sqrt(D)) / A; vec3 h = m + n * t; col = mix(mix(vec3(.36, .115, .115), vec3(.33, .105, .125), star), vec3(.40, .180, .215), close) * smoothstep(-.9, .95, h.z) * (1. - .22 * g(h.x, .12)); hN = normalize(h / r); hR = .5; hSpec = .2; } }
  return col;
}
vec3 eyeball(vec3 o, vec3 d, float side, vec2 e, vec2 lid) {
  vec3 c = vec3(EYE.x * side, EYE.yz), m = o - c; float B = dot(m, d), D = B * B - dot(m, m) + EYER * EYER; vec3 n = D > 0. && close + mild < .5 ? normalize(m + d * (-B - sqrt(D))) : normalize(m);   // 真横に近い目では光線が玉を外れるので、まぶたの面の向きで代える
  vec3 gz = normalize(vec3(uB.z - side * conv, uB.w, 1.)); float r = acos(clamp(dot(n, gz), -1., 1.)) * EYER * mix(1., 1.30, close);
  vec3 white = mix(mix(vec3(.40, .335, .315), vec3(.42, .325, .300), star), mix(vec3(.20, .115, .10), vec3(.30, .155, .150), star), smoothstep(.36, .92, abs(e.x + .04))) * (.94 + .08 * noise(n * 90.)) * mix(.24, 1., shine); if (close > 0.) white = mix(vec3(.215, .118, .105), vec3(.105, .030, .024), smoothstep(.12, .82, abs(e.x + .04))); white = mix(white, vec3(.200, .140, .115) * mix(1., .35, fade) * mix(1., .5, smoothstep(.36, .92, abs(e.x + .04))), uHall);
  r /= 1. + .13 * star; r *= 1. + .13 * mild; white *= mix(1., .72, star); white = mix(white, vec3(.36, .215, .200) * mix(1., .55, smoothstep(.45, 1., abs(e.x))), mild); float iris = 1. - smoothstep(.0057, .0064, r), pup = 1. - smoothstep(.0021, .0030, r);
  vec3 ic = mix(mix(vec3(.014, .007, .005), vec3(.040, .018, .011), brown), mix(vec3(.005, .003, .003), vec3(.017, .008, .006), brown), smoothstep(.0030, .0058, r)) * mix(vec3(1.), vec3(1.35, 1., 1.), close) * (.90 + .2 * noise(vec3(atan(n.y - gz.y, n.x - gz.x) * 9., r * 400., 1.)));
  ic = mix(ic, vec3(.090, .027, .0135), .75 * close); ic = mix(ic, vec3(.034, .0115, .0072), mild); float far = star * uFar; white = mix(white, vec3(.40, .215, .175), .80 * far); ic = mix(ic, vec3(.066, .017, .008), far); vec3 col = mix(white, mix(ic, mix(vec3(.003), vec3(.070, .0220, .0115), max(max(close, .42 * mild), .55 * far)), pup), iris), cor = normalize(n + (n - gz) * .55 * iris), R = reflect(d, cor); mat3 toHead = transpose(normalMatrix);
  col *= mix(.45, 1., smoothstep(1., .62, abs(e.x))) * mix(mix(.20, .60, close), 1., smoothstep(-.0002, mix(.0046, .0030, uHall), lid.x - e.y)) * mix(.66, 1., smoothstep(0., .0016, e.y - lid.y));   // 上まぶたの影
  float lit = smoothstep(.0004, .0016, lid.x - e.y); vec3 a = normalize(toHead * vec3(-.56, mix(.17, -.12, star), .80)), b = normalize(toHead * vec3(.56, mix(.17, -.12, star), .80));
  hGlow = vec3(1., .98, .95) * lit * 1.25 * max(shine * shine, .55 * mild) * mix(1., .45, star * uFar) * (smoothstep(mix(.9885, .9950, mild), mix(.9935, .9975, mild), dot(R, a)) + smoothstep(mix(.9885, .9950, mild), mix(.9935, .9975, mild), dot(R, b))) * iris * mix(1., .10, uHall); if (close > 0.) hGlow = vec3(1.05, .92, .84) * smoothstep(.00062, .00028, length((n.xy - gz.xy) * EYER - vec2(.0021, .0014)));   // 横顔の目の光。動画の2コマの4つの目で、黒目の中心から同じだけずれている
  hN = cor; hR = .3; hSpec = mix(.20, .03, iris) * (1. - close); return mix(col * mix(mix(.5, 1., shine), 1., uHall), vec3(.060, .036, .027), .50 * uHall * (1. - .9 * fade));
}
float fpx;   // 1画素が顔の上で占める長さ。細い線や凹凸はこれより細かくしない（遠くの顔でちらつき、しかめ面に見えるため）
float thin(float x, float w) { float k = max(w, fpx); return g(x, k) * w / k; }
vec3 paint() {
  fpx = length(fwidth(vLoc)) * .45;
  away = close * step(0., vLoc.x); star = (1. - close) * (1. - uHall) * step(.9, shine);
  vec3 p = skew(vLoc), r = rest(p), d = normalize(vLoc - vCam); vec3 q = vec3(abs(r.x), r.yz); float side = sign(p.x); vec3 m = mouthEdge(p.x);
  // 口と目のふちは、内側の色を1画素の幅で肌へなじませる
  float aa = max(fpx, .00006), cov = 0., mi = p.z > .06 && gapH > .0008 && abs(p.x) < m.z ? min(m.x - p.y, p.y - m.y) : -1.; vec3 cI = vec3(0.), nI = vec3(0.), sI = vec3(0.);
  if (mi > -aa) { cov = smoothstep(-aa, aa, mi); cI = inside(p - d * .045, d); hAO = smoothstep(0., .0040, m.x - p.y) * smoothstep(0., .0025, p.y - m.y) * .75 + .25; }
  vec2 e = vec2((abs(p.x) - EYE.x) / EYEW, p.y), lid = lidEdge(e.x, blink); lid.y += .0014 * smile;
  float in_ = abs(e.x) < 1. && p.z > .06 ? min(lid.x - e.y, e.y - lid.y) : -1.;
  if (in_ > -aa) { cov = smoothstep(-aa, aa, in_); cI = eyeball(p, d, side, e, lid); }
  if (cov > .99) { hRim = 0.; return cI; } nI = hN; sI = vec3(hR, hAO, hSpec); hGlow *= cov;
  hRim = 1. - g(length(vec2(max(abs(p.x) - m.z, 0.), max(max(p.y - m.x, m.y - p.y), 0.))), .007 + .008 * fade) * step(.06, p.z);   // くちびるの丸みを逆光の縁と取りちがえない
  hN = grad(vLoc, max(.0007, fpx));
  // 近いところの凹みほど暗く
  float ao = 0.; for (int i = 1; i <= 4; i++) { float h = .0022 * float(i * i); ao += (h - head(vLoc + hN * h)) / h * (.42 - .07 * float(i)); } hAO = clamp(1. - ao * mix(.8, .42, uHall), .16, 1.); hAO = mix(hAO, max(hAO, .70), g(length(vec2(abs(p.x) - m.z, p.y - mouthY - corner)), .0060));
  float fine = noise(p * 1300.), mid = noise(p * 260.), big = noise(p * 46.), bl = noise(p * 120. + 7.);
  vec3 c = uSkin * mix(vec3(1.), uGlow, uHall);
  float red = .45 * g(length(q - vec3(0., noseY + .012, noseZ - .01)), .017) + .30 * g(length(q - vec3(.044, -.028, .073)), .022) + mix(.30, .08, star) * g(length(q.xy - vec2(0., chinY + .012)), .014);
  c = mix(c, c * vec3(1.05, .82, .78), red); c = mix(c, c * vec3(.88, .82, .80), .12 * g(length((q.xy - vec2(.032, .002)) * vec2(1., 1.4)), .018));   // 赤み・目のまわりの暗み
  c *= .90 + .15 * big + .06 * mid + .08 * (bl - .5); c *= mix(1., mix(mix(1.22, .86, shine), 1.10, star), smoothstep(-.06, -.10, r.y)); c *= mix(vec3(1.), vec3(.92, 1.03, 1.16), star * smoothstep(-.05, -.09, r.y)); c *= mix(vec3(1.), vec3(.86, .82, .80), smoothstep(.046, .068, q.x)); c *= mix(vec3(1.), vec3(.66, .60, .52), cheekT * smoothstep(-.012, -.055, r.y) * smoothstep(.012, .040, q.x));
  float under = q.y - (lidEdge((q.x - EYE.x) / EYEW, 0.).y - .0054 + .0022 * pow(abs(q.x - .0315) / .015, 2.)); c *= mix(vec3(1.), vec3(.62, .50, .43), .60 * mix(.35, 1., shine) * thin(under, under > 0. ? .0011 : .0024) * g(q.x - .0310, .0145) * step(.05, r.z));   // 涙袋の下の線
  c *= mix(vec3(1.), vec3(.70, .60, .52), .62 * (1. - .85 * close) * mix(.25, 1., shine) * g(length((q.xy - vec2(.0142, .0035)) * vec2(1.25, .85)), .0085) * step(.06, r.z)); c *= mix(vec3(1.), vec3(.90, .84, .72), mix(mix(.25, 1., shine), .15, close) * smoothstep(-.045, -.075, r.y) * smoothstep(.060, .030, q.x) * step(.03, r.z));   // 目頭のわき・口のまわりの日焼け色
  c *= mix(vec3(1.), vec3(.66, .54, .48), min(1., jaw * 5.) * .55 * (1. - .85 * smile) * g(seg(vec2(abs(p.x), p.y), vec2(m.z + .0075, mouthY + corner - .010), vec2(m.z + .0015, m.y - .016)), .0032));   // 口を開くと口の横に縦のすじが出る
  float spots = smoothstep(.76, .86, noise(p * vec3(150., 150., 60.) + 31.)); c = mix(c, c * vec3(.86, .74, .70), spots * age);
  for (int i = 0; i < 8; i++) { float l = length(vec2(p.x, r.y) - uMole[i].xy); c = mix(c, vec3(.022, .009, .007), mix(.95, .30, uHall) * smoothstep(uMole[i].z * 1.05, uMole[i].z * .45, l) * step(.0, r.z) * step(1e-5, uMole[i].z)); }
  float al = length((vec2(q.x, r.y) - vec2(noseW - .0072, noseY + .0076)) * vec2(1., .84)) - .0083; c *= mix(vec3(1.), vec3(.56, .42, .36), .62 * g(al, al < 0. ? .0010 : .0021) * smoothstep(noseW - .0062, noseW - .0020, q.x) * step(.06, r.z));   // 小鼻のきわ
  float nos = smoothstep(.0046, .0022, length((vec2(q.x, r.y) - vec2(.0092 + .10 * (r.y - noseY), noseY + .0012)) * mix(vec2(.92, 1.75), vec2(.80, 1.35), star))) * smoothstep(.088, .094, r.z); c *= mix(vec3(1.), mix(vec3(.10, .05, .045), vec3(.36, .22, .19), max(close, .8 * mild)), nos);
  // 顔の横と鼻筋のわきは日焼け色に沈む
  float face_ = max(dot(hN, -d), 0.); c *= mix(vec3(1.), mix(mix(mix(vec3(.78, .68, .64), vec3(.56, .46, .42), shine), vec3(1.10, 1.04, 1.), close), vec3(1.), smoothstep(.08, .82, face_)), 1. - uHall);
  // 食堂は上と奥からの光なので、目のくぼみ・ほおの下・側面・下を向いた面が沈む
  if (uHall > 0.) { float s = mix(1., .46, smoothstep(.030, -.085, r.y)) * mix(1., .62, g(length((q.xy - vec2(.0310, .0050)) * vec2(.75, 1.35)), .0135) * step(.05, r.z)) * mix(1., .66, smoothstep(.044, .072, q.x)) * mix(1., .66, smoothstep(.15, -.55, hN.y)); c *= mix(vec3(1.), pow(vec3(s), vec3(1., 1.13, 1.26)), uHall * uShade * (1. - min(1., cheekT * 1.12))); }
  c *= mix(vec3(1.), vec3(.74, .64, .55), .60 * mix(.40, 1., shine) * g(q.x - (.0112 + .10 * -r.y), .0052) * smoothstep(.012, -.006, r.y) * smoothstep(noseY + .006, noseY + .020, r.y) * step(.07, r.z)); c *= mix(vec3(1.), mix(vec3(.80, .70, .62), vec3(.94, .72, .64), close * smoothstep(noseY - .0085, noseY - .0035, r.y)), .7 * smoothstep(noseY + .0050, noseY - .0010, r.y) * smoothstep(noseW + .002, noseW - .004, q.x) * smoothstep(.080, .088, r.z));
  c *= mix(vec3(1.), vec3(.74, .54, .46), close * g(length((vec2(q.x, r.y) - vec2(noseW + .0022, noseY + .0080)) * vec2(1., .75)), .0060) * step(.06, r.z));   // 小鼻の横の赤茶の影
  c *= mix(vec3(1.), vec3(.68, .52, .46), close * step(.075, r.z) * max(g(length((vec2(q.x, r.y) - vec2(noseW - .0010, noseY + .0050)) * vec2(1., 1.05)), .0088), .62 * g(seg(vec2(q.x, r.y), vec2(.0105, -.0130), vec2(.0140, noseY + .0110)), .0062)));   // 小鼻と鼻のわきは、まわりより赤茶に沈む
  // ひげ
  float jawz = smoothstep(-.050, -.085, r.y - .25 * (q.x - .02)) * smoothstep(-.004, .03, r.z), lipz = smoothstep(.0085, .002, abs(r.y - (mouthY + noseY) * .5 - .001)) * smoothstep(.036, .022, q.x) * step(.07, r.z);
  float hair = noise(vec3(p.xy * 2600., p.z * 900.));
  c = mix(c, c * vec3(.62, .66, .70), stubble * max(jawz * .85, lipz * 1.2) * (.70 + .5 * hair) * (1. - star)); { float mid2 = (mouthY + noseY) * .5; c = mix(c, c * vec3(.56, .54, .52), star * stubble * (1. - .60 * uFar) * step(.05, r.z) * min(1., g(length((vec2(q.x, r.y) - vec2(.0150, mid2 + .0005)) * vec2(.72, 1.)), .0080) + .75 * g(length(vec2(q.x, r.y) - vec2(mouthW + .0055, mouthY + .0030)), .0085) + .22 * jawz) * (.82 + .30 * hair)); c *= mix(vec3(1.), vec3(.94, .97, .92), star * jawz); }
  float mus = g(r.y - (mouthY + lipU + .0042 - 10. * q.x * q.x), .0043) * mix(.55, 1., smoothstep(.0010, .005, q.x)) * smoothstep(.0335, .026, q.x), side2 = g(seg(q.xy, vec2(.0270, mouthY + .001), vec2(.0290, mouthY - .007)), .0042), goat = g(length((q.xy - vec2(0., chinY + .0145)) * vec2(.75, 1.)), .0125) + .7 * g(length((q.xy - vec2(0., mouthY - lipD - .0065)) * vec2(.8, 1.)), .0038);
  float stroke = noise(vec3((p.x * .94 + p.y * .34 * side) * 2300., (p.y * .94 - p.x * .34 * side) * 420., 3.));
  mus = mix(mus, .85 * g((r.y - (mouthY + lipU + .0044 - 19. * q.x * q.x)) / sqrt(1. + 1444. * q.x * q.x), .0036) * smoothstep(.0010, .0060, q.x) * smoothstep(.0345, .0290, q.x), mild); side2 *= 1. - mild; goat *= 1. - .35 * mild;
  c = mix(c, vec3(.024, .015, .012) + mild * vec3(.030, .014, .008), beard * clamp(max(max(mus, side2 * mix(.55, .1, smoothstep(.004, .014, gapH))), goat * .55) * 1.6, 0., 1.) * step(.05, r.z) * mix(.40 + .60 * smoothstep(.34, .62, stroke * .5 + hair * .5), .72, max(smoothstep(.0003, .0010, fpx), .8 * mild)) * .90);
  // くちびる
  float uu = q.x / mouthW, u = min(uu, 1.), bow = .84 + .20 * g(q.x - .0065, .0050) - .12 * g(q.x, .0032), top = mouthY + lipU * bow * pow(max(1. - pow(u, 2.2), 0.), mix(.8, 1.05, star)), bot = mouthY - lipD * mix(pow(max(1. - pow(u, 2.4), 0.), mix(.62, 1.15, star)), pow(max(1. - pow(u, 1.8), 0.), .85), close * pucker);
  float lips = smoothstep(-.0013 - .0010 * mild, .0014 + .0012 * mild, min(top - r.y, r.y - bot)) * smoothstep(1.05, .95, uu) * step(.07, r.z) * mix(1., smoothstep(.0024, .0004, abs(p.x) - m.z), smoothstep(.002, .008, gapH));
  vec3 lc = uLip * (mix(.80, .91, star) + mix(.34, .10, max(star, .9 * mild)) * noise(vec3(p.x * 900., p.y * 160., 2.))) * (r.y > mouthY ? mix(mix(vec3(.80, .74, .72), vec3(.66, .56, .56), star), vec3(.94, .84, .66), close) : vec3(1.)) * mix(vec3(1.), vec3(.52, .42, .42), close * pucker); lips *= 1. - .85 * close * (1. - pucker) * smoothstep(.50, .98, uu) * step(r.y, mouthY + corner); lc *= mix(vec3(1.), r.y > mouthLine(q.x) ? vec3(.62, .52, .44) : vec3(1.) + .25 * g(length((vec2(q.x, r.y - mouthY + lipD * .5)) * vec2(.55, 1.)), .0045), mild); c = mix(c, lc, lips * mix(mix(.58, .84, shine), .74, mild) * (1. - .34 * star * uFar)); c *= mix(vec3(1.), mix(vec3(.34), vec3(.52, .30, .28), mild), g(r.y - mouthLine(q.x), mix(.0010, .0013, mild)) * smoothstep(1.10, .92, uu) * step(gapH, .002) * step(.06, r.z));
  c *= mix(vec3(1.), vec3(.42, .32, .30), star * g(length(vec2((abs(p.x) - m.z - .0010) * .50, p.y - mouthY - corner)), .0021) * smoothstep(-.0030, .0005, abs(p.x) - m.z) * step(.06, r.z));
  // 食堂で口のまわりに付いたたれ
  float mess = uMess * smoothstep(.002, -.004, length((r.xy - vec2(.002, mouthY - .020)) * vec2(1., .82)) - .029 + .007 * noise(vec3(p.xy * 130., 2.)) + .004 * noise(vec3(p.xy * 420., 5.))) * step(.02, r.z) * smoothstep(.0012, -.0012, r.y - mouthLine(q.x) - .008 * smoothstep(mouthW * .95, mouthW * 1.12, q.x)); c = mix(c, vec3(.34, .150, .008) * (.86 + .28 * noise(vec3(p.xy * 90., 1.))), mess * .94);
  // まゆ: 毛の向きに引き伸ばした濃淡
  float fr = step(0., p.x), bx = q.x - browX * fr, bt = (bx - mix(browS, .0050, close)) / mix(browL, mix(.0555, .0490, step(p.x, 0.)), close), t = clamp(bt, 0., 1.), by = t < browP ? mix(brow0, brow1, smoothstep(0., browP, t)) : mix(brow1, brow2, pow((t - browP) / (1. - browP), 1.7)), bw = browT * mix(mix(.0040, .0046, smoothstep(0., .5, t)), .0012, smoothstep(mix(.55, .80, star), 1., t)) * mix(1., .70, close) * mix(1., 1.25, star * smoothstep(.30, .65, t));
  bw *= 1. + .30 * uHall; float v = (r.y - by + .3 * browX * fr) / bw, bm = smoothstep(mix(mix(1.45, 1.85, close), 1.70, mild), mix(mix(.30, .05, close), .30, mild), abs(v + .10)) * smoothstep(-.05, mix(.24, .40, star), bt + mix(.10, .02, star) * v) * smoothstep(1.0, mix(.74, .88, star), bt) * step(.04, r.z), an = mix(1.05, -.16, smoothstep(0., .55, t)); vec2 bd = vec2(cos(an), sin(an)), bq = vec2(q.x, r.y) + .0006 * vec2(noise(p * 420.), noise(p * 420. + 9.));
  float bh = .6 * noise(vec3(dot(bq, vec2(-bd.y, bd.x)) * 1500., dot(bq, bd) * 210., side * 5.)) + .4 * noise(vec3(dot(bq, vec2(-bd.y, bd.x)) * 3100., dot(bq, bd) * 330., side * 9.)); c = mix(c, mix(vec3(.016, .011, .010) + close * vec3(.020, .011, .009), vec3(.032, .021, .015), uHall), clamp(bm * browD * mix(1., .80, uHall) * mix(mix(.70, 1., smoothstep(0., .35, t)), mix(.12, 1.06, smoothstep(.0, .46, t)) * mix(1., .36, smoothstep(.60, .98, t) * step(p.x, 0.)), close) * (.92 + mix(.45, .16, max(close, mild)) * (bh - .42)) * mix(1., mix(1.10, .70, smoothstep(.10, .75, t)), mild) * mix(1., .55, star * smoothstep(-.2, 1.2, v)) * mix(1., .80 - .30 * smoothstep(.50, .95, t), star * uFar), 0., .96));
  // まつ毛とまぶたの縁
  c *= 1. + close * .34 * g(e.y - lid.y + .0021, .0011) * g(e.x + .15, .62) * step(.06, p.z);   // 下まぶたの明るい帯
  float out_ = smoothstep(1.22 + .60 * fade * step(0., e.x), .96 + .10 * fade * step(0., e.x), abs(e.x)), up = e.y - lid.x, lo = lid.y - e.y, lash = p.z > .06 ? out_ * smoothstep(mix(.0026, .0025, star) + .0006 * uHall, mix(.0007, .0009, star), up) * step(0., up + .0004) * (.60 + .40 * smoothstep(-1., .2, e.x)) : 0.;
  if (p.z > .06) { c = mix(c, mix(mix(vec3(.010, .007, .007), vec3(.055, .017, .012), max(close, .8 * mild)), vec3(.030, .017, .012), uHall), lash * mix(1., mix(.95, .50, smoothstep(.40, .95, abs(e.x))), star * uFar) * mix(1., .90, uHall) * mix(1., .80, mild) * (1. - .6 * close * smoothstep(.1, 1., e.x))); c *= 1. - .42 * crease * smoothstep(1.25, .85, abs(e.x + .1)) * thin(up - .0034 - .0012 * hood, .0006); c = mix(c, mix(vec3(.30, .13, .11), vec3(.16, .052, .042), close), mix(.5, .8, close) * out_ * smoothstep(mix(mix(.0012, .0024, star), .0017, close), .0002, lo) * step(-.0004, lo)); }
  // 髪の生えた頭皮
  float ha = atan(q.x, r.z); ha = abs(ha + sign(p.x) * uSkew * smoothstep(1.117, .803, ha)); float hs = close * (hairY(ha + .035) - hairY(max(ha - .035, 0.))) / (.07 * length(q.xz)), hy = (r.y - hairY(ha)) / sqrt(1. + hs * hs) + (noise(p * 150.) - .5) * .008, sc = mix(mix(smoothstep(-.004, mix(.007, .020, star * uFar), hy), smoothstep(mix(-.013, -.008, close), mix(.019, .015, close), hy + .007 * (noise(vec3(p.xz * 900., p.y * 600.)) - .5)), smoothstep(.055, .025, r.y)), smoothstep(-.016, .017, (hy + .006 * (big - .5)) * mix(1., 2.4 - 1.3 * fade, uHall)), uScalp.y); vec3 scalp = mix(uHair * 1.2 + close * vec3(.020, .010, .008), uHair * 2.6 + vec3(.016, .013, .009) + close * vec3(.030, .015, .012), mix(smoothstep(.30, .80, hair), .30, max(uHall, .6 * mild) * uScalp.y)); c = mix(c, mix(scalp, uHair * .8, 1. - uScalp.y) * mix(1., .34, uHall), sc * mix(uScalp.x, 1., .7 * uHall) * (1. - .19 * fade * smoothstep(1.9, 1.4, abs(ha))));
  float sb = atan(q.x, r.z), rt = step(0., p.x); sb = star * smoothstep(-.06, .06, sb - mix(1.09 + .10 * smoothstep(.004, .014, r.y), .94, rt) - .18 * smoothstep(-.003, -.021, r.y)) * smoothstep(-.007, .005, r.y + mix(.016, .022, rt)) * smoothstep(1.66, 1.52, sb) * mix(1., .66, uFar) * (.94 + .3 * (noise(vec3(p.xz * 700., p.y * 180.)) - .5)); c = mix(c, uHair * mix(.25, .9, uFar), clamp(sb, 0., 1.)); sc = max(sc, sb);   // もみあげ。毛の根元の面は顔の面より1cmほど内側で、植えた毛は顔に埋まるので、顔の面に描く
  c *= mix(vec3(1.), vec3(.34, .19, .15), star * uFar * smoothstep(-.019, -.002, hy) * smoothstep(1.05, .80, ha)) * (1. + .30 * star * uFar * g(length(vec2(q.x - .0135, (r.y - .0255) * 1.3)), .0075));   // 前髪が額へ落とす茶色い陰と、眉の間の上の光
  // つや: 鼻・ひたい・ほお骨・あごはあぶらと汗で光る
  vec2 ap = vec2(q.x - .0378, r.y + .0285); float la = dot(ap, vec2(.55, .835)), lb = dot(ap, vec2(.835, -.55)), al2 = length(vec2(la * .78, lb)), aw = smoothstep(.0215, .0175, al2) * step(.04, r.z);   // ほおの高い所。つやは外側の上へ尾を引く
  float oil = mix(1., .16, close * smoothstep(-.026, -.012, r.y)) * (.05 + .85 * g(length(q - vec3(0., noseY + .0075, noseZ)), .0105)  + mix(.34 * g(length((q.xy - vec2(.020, .040)) * vec2(.7, 1.)), .020), .50 * g(length((q.xy - vec2(.0275, .045)) * vec2(1.3, .70)), .016), star) + mix(.35, .10, star) * g(length(q.xy - vec2(.020, .019)), .008) + .28 * g(length(q.xy - vec2(0., chinY + .008)), .012) + .30 * g(length(q.xy - vec2(0., .002)), .011)) * (1. - smoothstep(.027, .019, al2)) + .52 * mix(1., .34, close) * smoothstep(.0180, .0080, al2); hCR = mix(mix(.23, .34, smoothstep(.024, .018, al2)), .55, star * smoothstep(.012, .028, r.y));
  hCoat = 1.7 * mix(1., .45, mild) * mix(1., .30, smoothstep(.00035, .0014, length(fwidth(p)))) * clamp(oil, 0., 1.) * hAO * hAO * shine * (1. - .85 * star * g(length((q.xy - vec2(.031, .013)) * vec2(.8, 1.)), .011)) * (1. - nos) * (1. - sc) * (1. - .8 * bm) * mix(.70, 1., smoothstep(.25, .60, fine * .3 + mid * .7)) * (1. - mix(.5, .9, uHall) * lips); hR = .52 + .08 * (mid - .5); hR = mix(hR, mix(.34, .50, close), lips); hR = mix(hR, .26, mess); hR = mix(hR, .8, max(sc * uScalp.x, bm * .7)); hSpec = mix(1., .4, sc) * (1. - .9 * nos) * (1. - .75 * bm) * (1. - .95 * lash) * (1. - max(.7 * max(close, .6 * mild), .85 * uHall) * lips); hCoat *= 1. - lash;
  vec3 pore = vec3(fine, noise(p * 1300. + 9.), noise(p * 1300. + 19.)) - .5, soft = vec3(mid, noise(p * 260. + 9.), noise(p * 260. + 19.)) - .5; hC = normalize(mix(hN, normalize(vec3((.27 + .55 * la * 9. + .835 * lb * 21.) * side, .47 + .835 * la * 9. - .55 * lb * 21., .84)), .9 * aw) + pore * .012 + soft * .05); hN = normalize(hN + pore * .13 * (1. - .6 * lips) + soft * .06);
  // 食堂の顔。約3万点で動画と描画の色の比を測り、人ごとのゆるやかな面(uTone)と、目鼻まわりの陰の強さ(uForm)に分けて当てはめた補正
  if (uHall > 0.) { vec2 a = vec2(q.x, r.y), t = clamp(vec2(r.y, p.x) * 10., vec2(-1.2, -.7), vec2(.6, .7)); c *= exp(uTone[0] + uTone[1] * t.x + uTone[2] * t.y + uTone[3] * t.x * t.x + uTone[4] * t.x * t.y + uTone[5] * t.y * t.y + smoothstep(.0, .03, r.z) * (uForm[0] * g(length((a - vec2(.031, .0085)) * vec2(.55, 1.3)), .0085) + uForm[1] * g(length((a - vec2(.031, -.0105)) * vec2(.6, 1.)), .0055) + uForm[2] * g(length((a - vec2(.032, -.0045)) * vec2(.36, 1.)), .0034) + uForm[3] * g(length((a - vec2(.032, -.0008)) * vec2(.36, 1.)), .0038) + uForm[4] * g(length((a - vec2(.0185, -.0002)) * vec2(.6, 1.)), .0036) + uForm[5] * g(length((a - vec2(.0470, -.0008)) * vec2(.55, 1.)), .0032) + uForm[6] * g((a.y - .0222 + 26. * (a.x - .036) * (a.x - .036)) / sqrt(1. + 2704. * (a.x - .036) * (a.x - .036)), .0066) * g(a.x - .0165, .0095) + uForm[7] * g(length((a - vec2(.0385, .0085)) * vec2(.65, 1.2)), .0058) + uForm[8] * g(length((a - vec2(0., .0085)) * .8), .0095) + uForm[9] * g(a.x, .0045) * smoothstep(-.042, -.034, a.y) * smoothstep(.010, -.002, a.y) + uForm[10] * g(a.x - .0115, .0048) * smoothstep(-.040, -.030, a.y) * smoothstep(.006, -.006, a.y) + uForm[11] * g(length((a - vec2(0., noseY + .0035)) * vec2(.75, 1.)), .0055) + uForm[12] * g(a.y - noseY + .0050, .0036) * smoothstep(.024, .014, a.x) + uForm[13] * g(a.y - (mouthY + noseY) * .5, .0050) * smoothstep(.026, .016, a.x) + uForm[14] * g(length((a - vec2(0., mouthY + .0050)) * vec2(.28, 1.)), .0042) + uForm[15] * g(length((a - vec2(0., mouthY - .0075)) * vec2(.55, 1.)), .0050) + uForm[16] * g(length((a - vec2(0., mouthY - .0170)) * vec2(.5, 1.)), .0050) + uForm[17] * g(length(a - vec2(mouthW + .002, mouthY - .002)), .0055) + uForm[18] * g(length(a - vec2(.040, -.026)), .0130) + uForm[19] * g(length((a - vec2(0., chinY + .013)) * vec2(.8, 1.)), .0100) + uForm[20] * g(length((a - vec2(0., .042)) * vec2(.6, 1.)), .0140) + uForm[21] * g(length((a - vec2(.060, .020)) * vec2(1., .7)), .0110))); }
  if (star > .5) { const vec4 P[29] = vec4[29](vec4(.0115, -.018, .0055, .012), vec4(.014, .003, .005, .008), vec4(0., -.02, .006, .014), vec4(0., -.036, .009, .006), vec4(.021, -.04, .006, .006), vec4(0., -.051, .012, .005), vec4(.013, -.058, .012, .006), vec4(.031, -.067, .009, .01), vec4(0., -.09, .016, .005), vec4(0., -.104, .018, .01), vec4(.028, -.099, .012, .012), vec4(.048, -.095, .01, .014), vec4(.045, -.062, .014, .016), vec4(.029, -.05, .006, .009), vec4(.039, -.037, .009, .008), vec4(.056, -.026, .01, .015), vec4(.034, -.012, .014, .004), vec4(.02, -.017, .007, .007), vec4(.034, .01, .014, .005), vec4(.025, .023, .008, .005), vec4(.048, .02, .01, .006), vec4(0., .018, .01, .009), vec4(0., .045, .018, .014), vec4(.026, .047, .009, .012), vec4(.055, .038, .01, .016), vec4(0., -.08, .018, .005), vec4(0., -.066, .02, .003), vec4(.05, 0., .007, .006), vec4(0., 0., .006, .008)); const vec3 KA[34] = vec3[34](vec3(-.12, -.06, -.04), vec3(-.25, -.33, -.39), vec3(-.29, -.28, -.34), vec3(-.26, -.44, -.57), vec3(-.23, -.07, -.20), vec3(-.59, -.87, -1.26), vec3(-.13, -.14, -.47), vec3(-.58, -.92, -1.12), vec3(.05, .21, .24), vec3(-.38, -.48, -.65), vec3(.02, .25, .37), vec3(-.20, -.22, -.17), vec3(.29, .45, .50), vec3(.10, -.12, -.07), vec3(.28, .45, .73), vec3(.04, .15, .18), vec3(-.51, -.56, -.63), vec3(.15, .14, .07), vec3(.18, .22, .20), vec3(.14, -.05, .11), vec3(.22, .11, .15), vec3(-.36, -.34, -.39), vec3(.43, .69, .92), vec3(-.41, -.43, -.46), vec3(.64, 1.03, 1.45), vec3(-.45, -.26, -.10), vec3(.36, .40, .60), vec3(.18, .19, .25), vec3(.10, .14, .19), vec3(-.13, -.25, -.35), vec3(.42, .22, .49), vec3(-.23, -.18, -.43), vec3(-.66, -.60, -.67), vec3(.10, .17, .14)); const vec3 KB[34] = vec3[34](vec3(-.01, -.01, -.03), vec3(-.05, -.06, -.08), vec3(.10, .11, .13), vec3(.15, .04, -.09), vec3(.01, .17, .01), vec3(-.36, -.64, -.78), vec3(.20, .20, .17), vec3(-.48, -.61, -.78), vec3(-.02, .03, -.05), vec3(.06, .05, .01), vec3(.45, .53, .52), vec3(-.61, -.59, -.54), vec3(.43, .56, .73), vec3(.18, .10, .27), vec3(-.39, -.20, -.01), vec3(-.45, -.38, -.30), vec3(-.32, -.42, -.53), vec3(.04, .12, .17), vec3(-.02, .04, .07), vec3(.15, .14, .26), vec3(.21, .27, .39), vec3(-.13, -.16, -.18), vec3(.16, .22, .25), vec3(-.22, -.12, -.15), vec3(.49, .78, .92), vec3(-.69, -.83, -.95), vec3(.20, .47, .60), vec3(-.13, -.07, .05), vec3(-.24, -.39, -.38), vec3(-.10, -.16, -.21), vec3(.18, .42, .49), vec3(-.04, -.05, -.07), vec3(-.23, -.26, -.30), vec3(-.03, .06, .07)); float t = clamp(r.y * 10., -1.2, .6), s = clamp(p.x * 10., -.65, .65); vec3 k = vec3(0.); for (int i = 0; i < 34; i++) { vec2 d = i < 5 ? vec2(0.) : (vec2(q.x, r.y) - P[i - 5].xy) / P[i - 5].zw; k += mix(KA[i], KB[i], uFar) * (i > 4 ? exp(-dot(d, d)) : i == 0 ? 1. : i == 1 ? t : i == 2 ? s : i == 3 ? t * t : s * s); } c *= exp(k * smoothstep(.0, .03, r.z)); }   // センターの正面の顔。動画と描画の色の比を頭の座標で測り、鼻の脇・ひげ・目の下などの陰の型の強さとして当てはめた補正。KA=最初の大写し KB=引き
  if (mild > 0.) { float w = step(.5, beard), y = clamp(r.y * 10., -1.1, .6), s = clamp(p.x * mix(10., -10., w), -.45, .72); c *= exp(mix(vec3(0.186, 0.345, 0.604), vec3(0.184, 0.278, 0.457), w) + mix(vec3(-0.115, -0.287, -0.499), vec3(-0.234, -0.367, -0.500), w) * y + mix(vec3(-1.083, -1.463, -1.684), vec3(-0.140, -0.396, -0.506), w) * s + mix(vec3(-0.327, -0.568, -1.053), vec3(-0.530, -0.602, -0.909), w) * y * y + mix(vec3(-0.199, -0.322, -0.111), vec3(0.796, 1.209, 1.576), w) * y * s + mix(vec3(0.541, 0.498, 0.129), vec3(-0.209, -0.023, -0.348), w) * s * s); }   // 大写しの2人。動画と描画の色の比を約500点で測り、ゆるやかな面として当てはめた補正
  if (close > 0.) { vec2 t = clamp(p.yz, vec2(-.118, .026), vec2(.068, .104)) * 10.; c *= exp(vec3(0.530, 0.766, 0.650) + vec3(0.540, 0.980, 1.349) * t.x + vec3(-1.333, -1.868, -1.791) * t.y + vec3(-0.178, -0.259, -0.290) * t.x * t.x + vec3(-0.911, -1.583, -1.953) * t.x * t.y + vec3(0.729, 1.048, 1.161) * t.y * t.y);   // 横顔のカットの5コマ、約900点で動画と描画の色の比を測り、ゆるやかな面として当てはめた補正
    // 同じ点の比で、面では追えない所: 小鼻から口の横へ下りるひだの明るい山、まゆの間、あごの前、ほお骨、耳たぶの下のかげ
    float ft = (p.y + .051) / -.053, fw = smoothstep(-.12, .12, ft) * smoothstep(1.15, .82, ft), fx = q.x - .0385 + .0045 * ft + .0105 * ft * ft * ft * ft + .0040 * smile + (1. - smile) * (.0020 + .0060 * ft), fold = mix(mix(.70, .40, pucker), 1., smile) * fw * g(fx, .0052), chk = (1. - pucker) * fw * smoothstep(.10, .35, ft) * g(fx - .0125, .0070), phil = (1. - pucker) * g(r.y - mouthY - .0150, .0085) * smoothstep(.037, .027, q.x) * step(.06, r.z);
    c *= exp((.42 * g(length(vec2(q.x, r.y) - vec2(.0205, .0120)), .0085) + .84 * fold - .26 * chk + .48 * g(q.x, .012) * smoothstep(-.012, .004, r.y) * smoothstep(.036, .016, r.y) + .34 * g(q.x, .014) * smoothstep(-.102, -.090, p.y) * smoothstep(-.072, -.082, p.y) + .24 * g(length(q - vec3(.058, -.036, .052)), .017) - .28 * g(length(q - vec3(.068, -.056, .030)), .015)) * vec3(.75, 1.05, 1.12) + (.32 + .12 * smile) * phil); }
  // 横顔でほおとひたいに残る光の点。3コマとも頭の上の同じ場所にあった
  vec2 gp = vec2(abs(p.x), p.y); hGlow += close * (1. - cov) * step(.06, p.z) * vec3(.31, .235, .245) * (.6 + .8 * smoothstep(.35, .75, fine * .5 + mid * .5)) * (g(length(gp - vec2(.0287, -.0270)), .0030) + .6 * g(length(gp - vec2(.0450, -.0275)), .0032) + .34 * g(seg(gp, vec2(.0455, -.0265), vec2(.0550, -.0100)), .0036) + .7 * g(length(gp - vec2(.0134, .0473)), .0046) + .8 * g(length(gp - vec2(.0172, .0258)), .0042) + .6 * g(length(gp - vec2(.0270, .0095)), .0030));
  if (cov > 0.) { c = mix(c, cI, cov); hN = normalize(mix(hN, nI, cov)); hR = mix(hR, sI.x, cov); hAO = mix(hAO, sI.y, cov); hSpec = mix(hSpec, sI.z, cov); hCoat *= 1. - cov; hRim *= 1. - cov; }
  return c;
}
`;

/** 肌は光が中を回るので、影との境に赤みがにじむ */
const SKIN = `
#if NUM_DIR_LIGHTS > 0
for (int k = 0; k < NUM_DIR_LIGHTS; k++) { float nl = dot(normal, directionalLights[k].direction); reflectedLight.directDiffuse += diffuseColor.rgb * directionalLights[k].color * vec3(.0634, .027, .0166) * max(0., (nl + .45) / 1.45 - max(nl, 0.)) * cAO; }
#ifdef HALLRIM
{ float f = 1. - abs(dot(normal, normalize(vViewPosition))), u = dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz); reflectedLight.directDiffuse += hRim * uHall * vec3(.30, .22, .13) * f * f * f * f * smoothstep(-.5, .4, u) * cAO; reflectedLight.directDiffuse += hRim * uHall * uFill * diffuseColor.rgb * smoothstep(.25, 1., dot(normal, normalize((viewMatrix * vec4(.85, -.1, .5, 0.)).xyz))) * cAO; }
#endif
{ float dn = .5 - .5 * dot(normal, (viewMatrix * vec4(0., 1., 0., 0.)).xyz); reflectedLight.directDiffuse += diffuseColor.rgb * vec3(.10, .15, .19) * dn * dn * cAO; }
#endif
`;
const earMat = i => { const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(FACES[i].skin).multiply(new THREE.Color(1, .84, .80)), roughness: .46, vertexColors: true }); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <aomap_fragment>', 'const float cAO = 1.;\n' + SKIN); }; m.customProgramCacheKey = () => 'ear'; return m; };

/** 頭ひとつ。userData.set(...表情) の並びは uE・uB・uX の順。省いた分は 0 */
/** 三角形を [細かい面 | ひもとボタン | 粗い面] の順に並べる。大写しは前の2つ、遠目は後ろの2つ、影は粗い面だけを描く。頂点の計算が重く、全部を細かく描くと1コマの時間が倍になる */
const layered = (g, fine, trim, low) => { const F = fine.length, T = trim.length, L = low.length; g.setIndex(fine.concat(trim, low)); g.userData = { near: [0, F + T], far: [F, T + L], dark: L ? [F + T, L] : [0, F + T] }; return g; };
/** 遠目かどうかは group.userData.far で決める */
const layer = (mesh, group) => { const g = mesh.geometry, d = g.userData; mesh.onBeforeShadow = () => g.setDrawRange(...d.dark); mesh.onBeforeRender = () => g.setDrawRange(...(group.userData.far ? d.far : d.near)); };
window.makeFace = (i, hair, key, hallHair = hair, sideHair = hair) => {
  const A = FACES[i], B = { ...A, ...A.hall }, col = c => new THREE.Color(c), S = 168, R = 150, W = S + 1, v = [], ix = [], low = [];
  for (let a = 0; a <= R; a++) for (let b = 0; b <= S; b++) {
    const s = (b / S - .5) * 2 * Math.PI, az = s - .62 * Math.sin(s), t = (a / R - .5) * Math.PI, e = t - .22 * Math.sin(2 * (t + .32)) * FRONT + .14;
    const c = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, a === 0 ? -9 : a === R ? 9 : e)); v.push(Math.sin(az) * Math.cos(c), Math.sin(c), Math.cos(az) * Math.cos(c));
    if (a < R && b < S) for (const [list, d] of [[ix, 1], [low, 2]]) if (a % d + b % d === 0) { const k = a * W + b; list.push(k, k + d, k + d * W, k + d, k + d * W + d, k + d * W); }
  }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); layered(geo, ix, [], low);
  const U = { F: { value: NAMES.map(n => A[n]) }, uE: { value: new THREE.Vector4() }, uB: { value: new THREE.Vector4() }, uX: { value: new THREE.Vector4() }, uSkin: { value: col(A.skin) }, uLip: { value: col(A.lip) }, uHair: { value: col(hair.color) }, uScalp: { value: new THREE.Vector2(hair.scalp ?? 1, hair.stubble ?? 0) }, H: { value: hair.line }, A: { value: ANG }, uMess: { value: 0 }, uHall: { value: 0 }, uFill: { value: 0 }, uShade: { value: 1 }, uSkew: { value: 0 }, uFar: { value: 0 }, uGlow: { value: new THREE.Vector3(1.78, 1.68, 1.36) }, uTone: { value: Array.from({ length: 6 }, () => new THREE.Vector3()) }, uForm: { value: Array.from({ length: 22 }, () => new THREE.Vector3()) }, uMole: { value: Array.from({ length: 8 }, (_, k) => new THREE.Vector3(...(A.moles?.[k] || [0, 0, 0]))) } };
  const skin = new THREE.MeshPhysicalMaterial({ color: '#fff', roughness: .5, clearcoat: 1, clearcoatRoughness: .23 });
  skin.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = HEAD + 'varying vec3 vLoc, vCam;\n' + s.vertexShader.replace('#include <beginnormal_vertex>', 'vLoc = surf(position); vCam = (inverse(modelViewMatrix) * vec4(0., 0., 0., 1.)).xyz; vec3 objectNormal = grad(vLoc, .002);').replace('#include <begin_vertex>', 'vec3 transformed = vLoc;');
    s.fragmentShader = '#define HALLRIM\n' + s.fragmentShader.replace('void main() {', HEAD + LINE + PAINT + 'void main() {')
      .replace('#include <map_fragment>', 'diffuseColor.rgb = paint();')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(hR, .05, 1.);').replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.clearcoat = hCoat; material.clearcoatRoughness = hCR;').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += hGlow;')
      .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal = normalize(normalMatrix * hN); nonPerturbedNormal = normalize(normalMatrix * hC);')
      .replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse *= mix(vec3(hAO), pow(vec3(hAO), vec3(.55, .9, 1.)), .8); reflectedLight.indirectSpecular *= hAO * hAO * hSpec; reflectedLight.directSpecular *= hAO * hSpec; reflectedLight.directDiffuse *= mix(1., hAO, .55); float cAO = hAO;\n' + SKIN);
  };
  const depth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
  depth.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = HEAD + s.vertexShader.replace('#include <begin_vertex>', 'vec3 transformed = surf(position);'); };
  const m = new THREE.Mesh(geo, skin); m.customDepthMaterial = depth; m.frustumCulled = false; m.castShadow = m.receiveShadow = true;
  const head = new THREE.Group(); head.add(m); layer(m, head);
  const look = [[A, hair], [B, hallHair], [{ ...A, ...A.side, ...A.solo }, sideHair]].map(([X, h]) => ({ X, line: h.line, skew: (h.skew || 0) * Math.PI / 180, ang: h.ang || ANG, hair: col(h.color), lip: col(X.lip), mole: Array.from({ length: 8 }, (_, k) => new THREE.Vector3(...(X.moles?.[k] || [0, 0, 0]))), scalp: new THREE.Vector2(h.scalp ?? 1, h.stubble ?? 0) }));
  head.userData = { U, face: A, side: false, set(...v) {
    const on = U.uHall.value > 0, { X, ...t } = look[on ? 1 : this.side ? 2 : 0], thin = 1 - .30 * (v[10] || 0); NAMES.forEach((k, j) => U.F.value[j] = X[k] * (k === 'lipU' || k === 'lipD' ? thin : 1)); U.H.value = t.line; U.uSkew.value = t.skew; U.A.value = t.ang; U.uHair.value = t.hair; U.uLip.value = t.lip; U.uScalp.value = t.scalp; U.uMole.value = t.mole;
    if (on) v[9] = (v[9] || 0) * (1 + (X.open ?? .2)) - (X.open ?? .2);   // 食堂の顔は小さく写るので、目をふだんより開けて描く
    [U.uE, U.uB, U.uX].forEach((u, k) => u.value.set(...[0, 1, 2, 3].map(j => v[k * 4 + j] || 0))); } };
  return head;
};
window.FACE = { HEAD, ANG, NAMES, FACES, KEYS, SKIN, earMat, layered, layer };
})();
