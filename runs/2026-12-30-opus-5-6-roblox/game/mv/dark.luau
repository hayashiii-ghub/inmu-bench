-- 暗いホール。黒いつやの床に札が散る。踊る人は原点のあたりで +z を向く。奥は -z
set "dark"
slab(-13, -.2, -14, 13, 0, 16, M.SmoothPlastic, "0e0f12", { Reflectance = .14 }) slab(-13, 0, -14.3, 13, 7, -14, M.Concrete, "4a4a48") slab(-13.3, 0, -14, -13, 7, 16, M.Concrete, "38383a") slab(13, 0, -14, 13.3, 7, 16, M.Concrete, "38383a") slab(-13, 7, -14, 13, 7.3, 16, M.Concrete, "242426")
for k = -4, 4 do slab(k * 3 - .12, 6.6, -14, k * 3 + .12, 7, 16, M.Concrete, "1c1c1e") end for k = -3, 4 do slab(-13, 6.7, k * 3.4 - .1, 13, 7, k * 3.4 + .1, M.Concrete, "1c1c1e", FLAT) end for k = 0, 3 do slab(-9 + k * 5 - .9, .6, -13.98, -9 + k * 5 + .9, 5.4, -13.9, M.Concrete, "565654", FLAT) end
for i = -2, 2 do for j = -2, 2 do pole(V(i * 3.4, 6.62, j * 3.4 - 1), V(i * 3.4, 6.56, j * 3.4 - 1), .09, M.Neon, "f4f2e6", FLAT) end end
for _, g in { -.24, .24 } do for _, h in { 0, .30 } do slab(g - .13, 6.40, -2.0 - h - .10, g + .13, 6.46, -2.0 - h + .10, M.Neon, "ffffff", FLAT) end end
-- 札。床に散る物と、舞う物
local function bill(p, extra) local b = box(V(.156, .003, .068), p, M.SmoothPlastic, vary("b9bda2", .05), extra or FLAT) return b end
for k = 0, 259 do local a, d = rng:NextNumber(0, 6.28), math.sqrt(rng:NextNumber()) * 7.5 bill(CF(sin(a) * d, .004 + k * .00003, cos(a) * d * .9 + .6) * A(rng:NextNumber(-.05, .05), rng:NextNumber(0, 6.28), rng:NextNumber(-.05, .05))) end
group "bills" for k = 1, 90 do bill(CF()) end close()
group "note" slab(-.312, -.132, -.002, .312, .132, .002, M.SmoothPlastic, "b4b698") for _, g in { 1, -1 } do local z = g * .003 slab(-.29, .098, z - .001, .29, .112, z + .001, M.SmoothPlastic, "5c6a50") slab(-.29, -.112, z - .001, .29, -.098, z + .001, M.SmoothPlastic, "5c6a50") slab(-.29, -.112, z - .001, -.276, .112, z + .001, M.SmoothPlastic, "5c6a50") slab(.276, -.112, z - .001, .29, .112, z + .001, M.SmoothPlastic, "5c6a50") pole(V(0, 0, z - .0012), V(0, 0, z + .0012), .080, M.SmoothPlastic, "d9d8c0") for _, x in { -.19, .19 } do slab(x - .05, -.05, z - .001, x + .05, .05, z + .001, M.SmoothPlastic, "7f8b70") pole(V(x, 0, z - .0015), V(x, 0, z + .0015), .032, M.SmoothPlastic, "c9cab0") end for k = -2, 2 do slab(-.125, k * .032 - .004, z - .0008, -.095, k * .032 + .004, z + .0008, M.SmoothPlastic, "7f8b70") slab(.095, k * .032 - .004, z - .0008, .125, k * .032 + .004, z + .0008, M.SmoothPlastic, "7f8b70") end end close()
-- 光の筋・ぼけた灯・あふれる光・もや・しぶき
group "rays" for k = 1, 10 do shaft(6.5, .35, k <= 2 and 2.6 or 1.5, "f1f3ec", k <= 2 and .8 or .66) end close()
group "flares" for _, w in { 1.7, 1.2, .7 } do puff(V(), w, "ffffff", 1) puff(V(), w * 1.5, "f2f8fa", .8) end close()
group "burst" for k = 1, 8 do puff(V(), k <= 4 and 4.6 or 7.5, "fffaf0", k <= 4 and .95 or .5) end close()
group "haze" for k = 0, 6 do puff(V((k - 3) * 1.7, 2.3 + k % 2 * .8, -5.2 - k % 3 * .5), 6, "a39d8e", .22) end close()
group "fog" for k = 0, 4 do puff(V((k - 2) * 2.2, 2.2 + k % 2 * .7, -2.9 - k % 2 * .4), 7, "a4aaa6", .6) end close()
group "mistjet" for k = 0, 27 do puff(V(), .35 + (k // 4) * .22, "f2f0e6", .34 - (k // 4) * .025) end close()
group "spray" for k = 1, 120 do ball(V(), rng:NextNumber(.008, .024), M.Neon, "f2f2ea", { Transparency = .25, CastShadow = false }) end close()
group "bottles" for k = 1, 4 do pole(V(0, -.13, 0), V(0, .05, 0), .038, M.Glass, "1f3a26") pole(V(0, .05, 0), V(0, .15, 0), .016, M.Glass, "1f3a26") end close()
glow(V(-4.5, 3.6, -11), 10, .8, "d8d4c8", { Shadows = false }) glow(V(4.5, 3.6, -11), 10, .8, "d8d4c8", { Shadows = false }) glow(V(0, 3.0, 8.2), 6, 1.1, "e8e4d8", { Shadows = false })
for _, g in { -1, 1 } do spot(V(g * 5.2, 6.2, -9.5), V(g * .6, .4, 1.0), 58, 17, 4.2, "f2f4ee") end spot(V(0, 6.3, -3.0), V(0, 0, .4), 60, 9, 2.4, "fffaf0") glow(V(0, 3.4, 5.2), 12, .62, "ffeeda", { Shadows = false }) glow(V(-5.5, 3.2, 3.0), 9, .35, "cfe0ea", { Shadows = false }) glow(V(5.5, 3.2, 3.0), 9, .35, "ffe6cc", { Shadows = false })
return finish()
