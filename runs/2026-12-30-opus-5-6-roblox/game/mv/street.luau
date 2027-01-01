-- 家の前。道は x の向き、家は -z の側。門から石段を上がった左に、金の格子の黒い扉
set "street"
slab(-60, -.4, -40, 60, -.02, 40, M.Concrete, "8f8d88") slab(-60, -.02, 1.25, 60, 0, 9.1, M.Asphalt, "5b5c60") slab(-60, 0, 1.05, 60, .10, 1.25, M.Concrete, "a5a39d") slab(-60, -.02, 1.62, 60, .004, 1.76, M.SmoothPlastic, "d6d6d2") slab(-60, 0, 9.1, 60, .12, 9.3, M.Concrete, "a5a39d")
for k = 0, 40 do slab(-20 + k, 0, .62, -19.98 + k, .012, 1.05, M.Concrete, "77756f") end pole(V(4.6, 0, 6.2), V(4.6, .006, 6.2), .32, M.DiamondPlate, "6a675f")
-- 青灰のトタンの家
slab(-6.6, 0, -5, 1.55, 3.05, 0, M.Metal, "7288a0") for k = 0, 66 do local x = -6.56 + k * .121 if x < -2.95 or x > -1.35 then slab(x, .05, 0, x + .045, 3.02, .028, M.Metal, k % 7 == 0 and "687c93" or "7c92aa") end end
slab(-6.8, 3.05, -5.2, 1.75, 3.17, .35, M.CorrodedMetal, "5b6068") slab(-6.8, 2.96, .28, 1.75, 3.08, .38, M.Metal, "8a8d90")
slab(-2.98, .02, -.02, -1.32, 2.52, .05, M.Metal, "d9dcda") for k = 0, 24 do slab(-2.92, .08 + k * .098, .05, -1.38, .105 + k * .098, .066, M.Metal, "b5bab9") end slab(-3.05, 2.52, -.02, -1.25, 2.70, .12, M.Metal, "c3c7c6")
slab(-5.5, 1.25, .0, -4.3, 2.15, .05, M.Metal, "454c55") slab(-5.42, 1.32, .04, -4.38, 2.08, .06, M.Glass, "2a323c", GLASS)
slab(-6.8, 3.16, -4.6, 1.6, 3.7, -1.2, M.Concrete, "77736b")
for k = 0, 15 do bush(V(-6.8 + (k % 4) * .28, .5 + k * .19, .18), V(1.1, .8, .5)) end for k = 0, 17 do bush(V(-6.6 + k * .42, 2.98 + .14 * sin(k * 2.1), .25), V(.9, .55 + .3 * (k % 3), .45)) end for k = 0, 6 do bush(V(-.95 + .12 * sin(k), .5 + k * .38, .12), V(.42, .55, .22)) end for k = 0, 6 do bush(V(.35 + .5 * (k % 2), .12, .3), V(.6, .4, .4)) end
-- さびた鉄骨の柱と、庭木
slab(1.62, 0, .12, 1.80, 3.75, .30, M.CorrodedMetal, "7a4326") slab(1.55, 1.9, .08, 1.87, 2.0, .34, M.CorrodedMetal, "6a3820")
-- 門と石段
slab(2.15, 0, -.35, 2.62, 1.72, .72, M.Concrete, "a9a8a3") slab(4.72, 0, -.35, 5.22, 1.85, .72, M.Concrete, "b1b0ab") slab(2.28, 1.2, .72, 2.5, 1.36, .735, M.SmoothPlastic, "2a2c30") slab(2.24, .72, .72, 2.54, 1.0, .74, M.Metal, "c7c9cb")
for k = 0, 11 do slab(2.62, 0, -.55 - k * .36, 4.72, .19 * (k + 1), -.18 - k * .36, M.Concrete, k % 2 == 0 and "a59a86" or "9c917e") slab(2.62, .19 * (k + 1) - .035, -.18 - k * .36, 4.72, .19 * (k + 1), -.155 - k * .36, M.Concrete, "c2b69f") end
for k = 0, 9 do for j = 0, 3 do slab(2.70 + k * .20, 0, .75 - j * .22, 2.885 + k * .20, .012, .955 - j * .22, M.Brick, vary("b9a486", .03)) end end
local TOP = 2.28   -- 踊り場の高さ
slab(2.0, 0, -9.6, 5.4, TOP, -4.51, M.Concrete, "a59a86")
slab(2.40, 0, -4.4, 2.62, 3.1, -.35, M.Concrete, "adaca7") slab(4.72, 0, -4.4, 4.94, 2.25, -.35, M.Concrete, "a6a5a0") slab(4.72, 0, -9.6, 4.94, 3.2, -4.4, M.Concrete, "a6a5a0")
for k = 0, 27 do slab(4.75, 2.2 + (k > 13 and .9 or .1), -.45 - k * .145, 4.80, 3.35 + (k > 13 and .9 or 0), -.35 - k * .145, M.Metal, k % 2 == 0 and "c9ccce" or "aab0b4") end
-- 門の右の、穴のあいた鉄の戸（開いている）
slab(2.62, .1, .60, 2.70, 1.75, .74, M.Metal, "1a1b1e") slab(2.64, .12, -.62, 2.68, 1.70, .60, M.DiamondPlate, "9da3a6") slab(4.60, .1, .60, 4.70, 1.75, .74, M.Metal, "1a1b1e") slab(4.66, .15, -.7, 4.70, 1.75, .60, M.Metal, "202226") for k = 0, 9 do slab(4.60, .2, -.66 + k * .13, 4.66, 1.7, -.63 + k * .13, M.Metal, "17181b") end
-- 白い塗り壁のとなりの家と、かわら屋根
slab(1.6, 2.7, -4.3, 2.40, 5.0, -.9, M.Concrete, "eceae4") for k = 0, 9 do box(V(1.35, .08, .37), CF(1.95, 5.05 + .02 * (k % 2), -.95 - k * .37) * A(0, 0, .28), M.Slate, hex(k % 2 == 0 and "4b535c" or "566069")) end
-- れんが色のタイルの壁と、金の格子の黒い扉（+x を向く）
slab(2.0, TOP, -9.6, 2.62, 5.6, -4.45, M.SmoothPlastic, "c9a283") for k = 0, 40 do slab(2.62, TOP + k * .08, -9.6, 2.626, TOP + .008 + k * .08, -4.45, M.Concrete, "8f6f56", FLAT) end for k = 0, 22 do for j = 0, 1 do slab(2.62, TOP + j * 1.6, -9.6 + k * .23, 2.626, TOP + 1.6 + j * 1.6, -9.594 + k * .23, M.Concrete, "9c7a60", FLAT) end end
slab(2.56, TOP, -7.35, 2.70, TOP + 2.45, -5.55, M.Metal, "0d0d10")
group("frontdoor", true)
slab(2.70, TOP + .02, -7.25, 2.75, TOP + 2.35, -5.65, M.SmoothPlastic, "101013")
for _, z in { -7.0, -6.62, -6.14, -5.86 } do slab(2.745, TOP + .30, z - .015, 2.765, TOP + 2.1, z + .015, M.Metal, "c79a3c", { Reflectance = .2 }) end for _, q in { { -7.0, -6.62 }, { -6.14, -5.86 } } do slab(2.747, TOP + .32, q[1], 2.752, TOP + 2.08, q[2], M.Glass, "3d5470", GLASS) for k = 0, 4 do slab(2.745, TOP + .30 + k * .445, q[1], 2.765, TOP + .325 + k * .445, q[2], M.Metal, "c79a3c", { Reflectance = .2 }) end end
slab(2.80, TOP + .90, -6.42, 2.84, TOP + 1.36, -6.36, M.Metal, "d0a448", { Reflectance = .3 }) for _, y in { .95, 1.30 } do slab(2.74, TOP + y, -6.405, 2.81, TOP + y + .03, -6.375, M.Metal, "d0a448", { Reflectance = .3 }) end
close()
-- 正面の、こはく色の明かりの戸口（帰りに出てくる）
slab(2.62, TOP, -9.8, 4.72, TOP + 3.3, -9.6, M.SmoothPlastic, "c9a283") slab(2.62, TOP + 2.45, -9.6, 4.72, TOP + 3.3, -8.2, M.SmoothPlastic, "c49b7c") for k = 0, 40 do slab(2.62, TOP + k * .08, -8.2, 4.72, TOP + .008 + k * .08, -8.194, M.SmoothPlastic, k * .08 > 2.45 and "9c7a60" or "c49b7c", { Transparency = k * .08 > 2.45 and 0 or 1, CastShadow = false }) end slab(2.62, TOP, -9.6, 2.95, TOP + 2.45, -8.2, M.SmoothPlastic, "c49b7c") slab(4.40, TOP, -9.6, 4.72, TOP + 2.45, -8.2, M.SmoothPlastic, "c49b7c") slab(2.95, TOP, -9.59, 4.40, TOP + 2.45, -9.5, M.Wood, "d29a4c") slab(2.95, TOP + 2.40, -9.6, 4.40, TOP + 2.45, -8.2, M.SmoothPlastic, "e2b56a") glow(V(3.67, TOP + 2.2, -9.0), 2.6, .7, "ffbe62") slab(4.5, TOP + 2.55, -8.2, 4.62, TOP + 2.66, -8.0, M.SmoothPlastic, "e8e8e8")
group "amber" glow(V(3.67, TOP + 2.1, -8.1), 3.2, 1.25, "ffd398") slab(2.96, TOP + .02, -9.49, 4.39, TOP + 2.4, -9.47, M.SmoothPlastic, "b39264") close()
-- うしろのコンクリートの家
slab(-4.6, 0, -14, 3.2, 6.4, -8.4, M.Concrete, "9a9489") slab(-3.6, 6.4, -13.4, 2.2, 9.2, -9.4, M.Concrete, "a59f93") slab(-4.6, 6.3, -8.5, 3.6, 6.5, -7.5, M.Concrete, "a8a297") for k = 0, 18 do slab(-4.5 + k * .44, 6.5, -7.6, -4.45 + k * .44, 7.15, -7.55, M.Metal, "6d6a64") end slab(-4.6, 7.12, -7.62, 3.6, 7.18, -7.53, M.Metal, "6d6a64")
slab(1.6, 0, -15, 6.2, 11.2, -10, M.Concrete, "ab988a") for _, q in { { -3.2, 3.9 }, { -.8, 3.9 }, { 1.0, 3.9 }, { -2.6, 6.7 }, { .2, 6.7 } } do slab(q[1], q[2], -8.42, q[1] + 1.2, q[2] + 1.2, -8.36, M.Metal, "3e4146") slab(q[1] + .06, q[2] + .06, -8.38, q[1] + 1.14, q[2] + 1.14, -8.34, M.Glass, "2c353f", GLASS) end for _, q in { { 2.4, 6.6 }, { 4.2, 6.6 }, { 4.2, 4.4 } } do slab(q[1], q[2], -10.02, q[1] + 1.1, q[2] + 1.3, -9.96, M.Glass, "2c353f", GLASS) end
-- 右の木と家、左の電柱と木
for _, q in { { 6.6, -1.4, 5.2, 1.7 }, { 8.6, -.8, 4.4, 1.5 }, { 7.2, -4.4, 7.4, 2.2 }, { 10.6, -2.4, 6.0, 2.0 }, { -8.6, -1.6, 4.6, 1.7 }, { -11, -.8, 3.8, 1.5 }, { -9.6, -5, 6.4, 2.2 } } do tree(table.unpack(q)) end
for k = 0, 9 do bush(V(5.6 + k * .55, .5 + .2 * (k % 2), .35), V(.9, .9, .7)) end slab(5.22, 0, .1, 16, 1.0, .35, M.Concrete, "9a9993") slab(11.5, 0, -9, 19, 6.8, -3.5, M.WoodPlanks, "6f6a62") slab(11.2, 6.8, -9.4, 19.4, 7.05, -3, M.Slate, "4a4d52") for k = 0, 2 do slab(12.3 + k * 2, 3.8, -3.52, 13.5 + k * 2, 5.0, -3.45, M.Glass, "333c46", GLASS) end
slab(-22, 0, -10, -12.5, 5.6, -3, M.Concrete, "b4aea2") slab(-22.4, 5.6, -10.4, -12.1, 5.9, -2.6, M.Slate, "50555b") slab(-30, 0, -.3, -7.2, 1.3, 0, M.Concrete, "9d9c96")
for _, x in { -7.9, 13.5, -24 } do pole(V(x, 0, .75), V(x, 9.5, .75), .15, M.Concrete, "8f8d87") for _, y in { 8.9, 8.3 } do slab(x - 1, y, .70, x + 1, y + .09, .80, M.Metal, "74777a") end pole(V(x + .3, 6.7, .75), V(x + .3, 7.5, .75), .22, M.Metal, "9a9da0") end
for k, q in { { 8.95, .55 }, { 8.95, .75 }, { 8.95, .95 }, { 8.35, .55 }, { 8.35, .95 }, { 7.0, .75 }, { 6.6, .78 } } do for _, s in { { -24, -7.9 }, { -7.9, 13.5 }, { 13.5, 40 } } do for j = 0, 5 do local function p(i) local u = i / 6 return V(s[1] + (s[2] - s[1]) * u, q[1] - 1.0 * u * (1 - u) * 2, q[2]) end pole(p(j), p(j + 1), .014, M.SmoothPlastic, "1c1d20", FLAT) end end end for k = 0, 3 do pole(V(-7.9, 8.4 - k * .4, .75), V(4 + k, 6.6 + k * .3, -8.6), .012, M.SmoothPlastic, "1c1d20", FLAT) end
-- 向かい側: 白い塀、植えこみ、灰色のアパートと家
slab(-30, 0, 9.75, 30, 1.95, 10.0, M.Concrete, "e2e1db") slab(-30, 1.95, 9.7, 30, 2.05, 10.05, M.Concrete, "c6c5bf") for k = 0, 13 do slab(-28 + k * 4.2, 0, 9.73, -27.9 + k * 4.2, 1.95, 9.76, M.Concrete, "c9c8c2") end
for k = 0, 30 do local p = bush(V(-15 + k + rng:NextNumber(-.3, .3), 2.3 + rng:NextNumber(0, .5), 10.7), V(1.7, 1.4, 1.2)) if k % 5 == 0 then p.Color = hex("c0603a") end end tree(-7, 11.6, 5.2, 1.5) tree(9, 11.8, 6.4, 1.7) tree(1.5, 12, 4.6, 1.2)
local function flats(x0, x1, h, z, color, n, floors) slab(x0, 0, z, x1, h, z + 7, M.Concrete, color) slab(x0 - .15, h, z - .2, x1 + .15, h + .2, z + 7, M.Concrete, "77756f") for f = 0, floors - 1 do for k = 0, n - 1 do local w = (x1 - x0) / n local x, y = x0 + w * k + w * .2, .9 + f * 2.75 slab(x, y, z - .04, x + w * .6, y + 1.35, z + .02, M.Metal, "e6e7e6") slab(x + .06, y + .06, z - .06, x + w * .3 - .02, y + 1.29, z - .03, M.Glass, "54626f", GLASS) slab(x + w * .3 + .02, y + .06, z - .06, x + w * .6 - .06, y + 1.29, z - .03, M.Glass, "465360", GLASS) if (k + f) % 2 == 0 then slab(x - .05, y - .1, z - .42, x + w * .6 + .05, y + .5, z - .38, M.Metal, "c9cbca") end end end end
flats(-13, -2.2, 8.4, 14.5, "bcb9b0", 4, 3) flats(-.6, 7.8, 6.2, 14.8, "d8d3c6", 3, 2) flats(9.5, 21, 8.8, 14, "a9a69e", 4, 3) flats(-26, -14.6, 6.4, 14, "cfc8ba", 4, 2)
for k = 0, 11 do box(V(9.2, .09, .62), CF(3.6, 6.35 + k * .20, 14.6 + k * .56) * A(-.34, 0, 0), M.Slate, hex(k % 2 == 0 and "4a5563" or "55606e")) end
-- 松
for _, q in { { 6.4, -2.7, 2.0 }, { 7.4, -4.9, 2.8 } } do local x, z, h = q[1], q[2], q[3] pole(V(x, 0, z), V(x - .3, h, z + .1), .11, M.Wood, "4a3a2e") pole(V(x - .3, h, z + .1), V(x + .15, h + 1.3, z), .09, M.Wood, "4a3a2e") for k = 0, 6 do local a = k * 2.2 local p = bush(V(x + sin(a) * .75, h + k * .22, z + cos(a) * .6), V(1.35, .36, 1.1)) p.Color = hex("9db08a") end end
-- 帰りの場面の、手前の茶色い木の柵
group "fence" for k = 0, 9 do slab(-.05 + k * .42, 0, -.05, .06 + k * .42, 1.12, .05, M.Wood, "7a2f20") end for _, y in { .25, .95 } do slab(-.1, y, -.03, 3.95, y + .10, .03, M.Wood, "8a3826") end for k = 0, 8 do beam(V(.0 + k * .42, .3, .02), V(.42 + k * .42, .95, .02), .06, .03, M.Wood, "8a3826") beam(V(.42 + k * .42, .3, -.02), V(.0 + k * .42, .95, -.02), .06, .03, M.Wood, "8a3826") end close()
car("sedan") car("patrol", "police")
return finish()
