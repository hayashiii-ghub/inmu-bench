local function lerp0(a, b, k) return a + (b - a) * k end
-- 地下の墓穴と、ひつぎ。ひつぎは原点、頭は -z、ふたは左（-x）のちょうつがいで開く
set "cave"
do   -- 土の床
	local m = new(3) m:grid(48, 40, function(u, v) local x, z = (u - .5) * 13, (v - .5) * 11 local r = math.sqrt((x / 5.4) ^ 2 + (z / 4.6) ^ 2) return V(x, -.02 + .10 * noise(x * .9, z * .9, 3) + .04 * noise(x * 3, z * 3, 5) - .06 * (1 - smooth(math.abs(x) - .4)) + 1.1 * smooth((r - .82) / .5), z) end) m:done(M.Ground, hex "5a4430")
	-- 壁と天井。上に穴
	local w = new(3) w:grid(56, 26, function(u, v) local a, b = -u * 2 * PI, (.16 + v * .92) * PI / 2 local k = 1 + .16 * noise(sin(a) * 2.2, v * 4, cos(a) * 2.2) + .07 * noise(sin(a) * 7, v * 13, cos(a) * 7) return V(.9 * (1 - v) + sin(a) * sin(b) * 6.0 * k, -.3 + cos(b) * 5.0 * (1 + .10 * noise(sin(a) * 4, v * 6, cos(a) * 4)), -.4 + cos(a) * sin(b) * 5.2 * k) end, nil, true) w:done(M.Ground, hex "4a382a", { DoubleSided = true })
end
for k = 0, 34 do local a, d = rng:NextNumber(0, 6.28), rng:NextNumber(1.6, 4.4) local s = rng:NextNumber(.05, .22) box(V(s * 1.4, s, s), CF(sin(a) * d * 1.1, .03, cos(a) * d * .9) * A(rng:NextNumber(0, 3), rng:NextNumber(0, 3), 0), M.Slate, vary("5c4a3a", .04)) end
for k = 0, 25 do   -- 根
	local a, pts = k / 26 * 2 * PI, {} local x, y, z = .5 + sin(a) * rng:NextNumber(1.6, 4.0), 3.9, -.4 + cos(a) * rng:NextNumber(1.0, 3.6) local dx, dz = sin(a) * .22, cos(a) * .22
	for n = 1, 8 do pts[n] = V(x, y, z) x += dx + rng:NextNumber(-.14, .14) z += dz + rng:NextNumber(-.14, .14) y -= rng:NextNumber(.06, .24) end local m = new() m:cord(pts, rng:NextNumber(.012, .04)) m:done(M.Wood, vary("5a4430", .03), { DoubleSided = true })
end
for _, q in { { -3.4, -.6, .95, .34, .10 }, { -2.7, 1.5, .72, -.3, .16 }, { -2.2, -2.9, .85, .2, -.10 }, { 3.0, -2.2, .72, -.3, .08 }, { 3.5, .7, 1.05, .4, -.14 }, { 1.2, -3.5, .6, .1, .06 }, { -4.0, -2.4, .7, .5, -.12 }, { 2.4, 2.4, .6, -.4, .12 } } do   -- 墓石
	local at = CF(q[1], 0, q[2]) * A(-.10, q[4], q[5]) box(V(.62, q[3], .15), at * CF(0, q[3] / 2, 0), M.Slate, vary("6e675c", .03)) box(V(.15, .62, .62), at * CF(0, q[3], 0) * A(0, PI / 2, 0), M.Slate, vary("6e675c", .02)).Shape = Enum.PartType.Cylinder
end
-- ひつぎ。上から見て六角形。PTS は、頭から時計回りの角
local PTS = { { -.26, -1.05 }, { .26, -1.05 }, { .38, -.52 }, { .22, 1.05 }, { -.22, 1.05 }, { -.38, -.52 } }
local function ringOf(y0, y1, grow, thick, mat, color, extra) for i, p in PTS do local q = PTS[i % 6 + 1] local a, b = V(p[1] * grow, 0, p[2] * (1 + (grow - 1) * .4)), V(q[1] * grow, 0, q[2] * (1 + (grow - 1) * .4)) local d = b - a box(V(thick, y1 - y0, d.Magnitude + thick * .5), CFrame.lookAt((a + b) / 2 + V(0, (y0 + y1) / 2, 0), b + V(0, (y0 + y1) / 2, 0)), mat, hex(color), extra) end end
--- 六角形の板
local function lidShape(y0, y1, grow, mat, color, extra) local m = new() for s, y in { y1, y0 } do m:grid(2, 24, function(u, v) local z = -1.05 + v * 2.10 local half = z < -.52 and .26 + (z + 1.05) / .53 * .12 or .38 - (z + .52) / 1.57 * .16 return V((s == 1 and 1 or -1) * (u - .5) * 2 * half * grow, y, z * (1 + (grow - 1) * .4)) end) end m:done(mat, hex(color), extra) end
local BLACK, STUD = { Reflectance = .10 }, "c8ccd0"
ringOf(.02, .44, 1.08, .05, M.Wood, "17171a", BLACK) ringOf(.42, .47, 1.10, .075, M.Metal, "9a9ea4", { Reflectance = .2 }) ringOf(.10, .43, .98, .05, M.Fabric, "7c1420") lidShape(.02, .06, 1.05, M.Wood, "17171a")
do local m = new() m:grid(20, 44, function(u, v) local z = -1.0 + v * 2.0 local half = z < -.52 and .26 + (z + 1.05) / .53 * .12 or .38 - (z + .52) / 1.57 * .16 local q = math.abs(sin((u * 5 + v * 11) * PI)) * math.abs(sin((u * 5 - v * 11) * PI)) return V((u - .5) * 2 * half * .97, .085 + .035 * q ^ .5, z) end) m:done(M.Fabric, hex "8e1826") end   -- 赤いふとん
box(V(.40, .11, .26), CF(0, .15, -.86) * A(.22, 0, 0), M.Fabric, hex "9c1c2c")
for i, p in PTS do local q = PTS[i % 6 + 1] local n = math.max(3, floor(V(q[1] - p[1], 0, q[2] - p[2]).Magnitude / .085)) for k = 0, n - 1 do local u = k / n ball(V(lerp0(p[1], q[1], u) * 1.10, .475, lerp0(p[2], q[2], u) * 1.04), .014, M.Metal, STUD, { Reflectance = .3, CastShadow = false }) end end
for _, z in { -.7, .1, .75 } do for _, g in { 1, -1 } do local x = z < -.52 and .37 or .38 - (z + .52) / 1.57 * .16 pole(V(g * (x * 1.08 + .05), .27, z - .10), V(g * (x * 1.08 + .05), .27, z + .10), .014, M.Metal, STUD, { Reflectance = .3 }) end end pole(V(0, .25, 1.10), V(0, .25, 1.125), .07, M.Metal, STUD, { Reflectance = .3 })
group "lid" do   -- ちょうつがい（左のふち）が原点。閉じた形で組む
	local at = home local before = here here = here * CF(V(.40, 0, 0) * S)
	lidShape(.0, .07, 1.10, M.Wood, "151518", { Reflectance = .16 }) ringOf(.0, .055, 1.10, .05, M.Metal, "8f9398", { Reflectance = .2 }) lidShape(-.022, -.004, 1.0, M.Fabric, "8a1624") lidShape(.05, .10, .80, M.Wood, "1b1b1f", { Reflectance = .16 })
	slab(-.022, .10, -.80, .022, .125, -.12, M.Metal, "c9b27a", { Reflectance = .25 }) slab(-.15, .10, -.60, .15, .125, -.555, M.Metal, "c9b27a", { Reflectance = .25 }) for i, p in PTS do local q = PTS[i % 6 + 1] local n = math.max(3, floor(V(q[1] - p[1], 0, q[2] - p[2]).Magnitude / .10)) for k = 0, n - 1 do local u = k / n ball(V(lerp0(p[1], q[1], u) * 1.06, .072, lerp0(p[2], q[2], u) * 1.02), .012, M.Metal, STUD, { Reflectance = .3, CastShadow = false }) end end
	for r = 0, 9 do for c = -1, 1 do ball(V(c * .16 + (r % 2) * .08 - .04, -.02, -.85 + r * .19), .05, M.Fabric, "94182a", FLAT) end end here = before
end close()
group "shaft" for k = 0, 5 do local a = k * 1.05 beam(V(1.25 + .15 * sin(a), 4.9, -1.4 + .15 * cos(a)), V(.1 + .75 * sin(a), 0, -.1 + .75 * cos(a)), .5, .5, M.Neon, "dfe6ea", { Transparency = .955, CastShadow = false }) end close()
group "chips" for k = 0, 33 do box(V(rng:NextNumber(.02, .07), rng:NextNumber(.01, .03), rng:NextNumber(.05, .22)), CF(), M.Wood, vary("241c18", .03)) end close()
group "hole" slab(-.2, 4.72, -2.4, 2.4, 4.8, -.2, M.Neon, "f4f8fa", { CastShadow = false }) close()
group "beamlight" spot(V(1.2, 4.6, -1.3), V(0, 0, -.1), 42, 10, 3.2, "e8eef2") glow(V(-2.6, 1.7, 1.6), 7, .5, "ffd9b0", { Shadows = false }) glow(V(2.8, 1.6, -1.8), 7, .5, "ffd9b0", { Shadows = false }) glow(V(.4, 2.6, -2.6), 7, .5, "ffe2c4", { Shadows = false }) close()
group "warmlight" glow(V(.1, 2.8, 1.4), 9, .9, "ffe6cc", { Shadows = false }) close()
return finish()
