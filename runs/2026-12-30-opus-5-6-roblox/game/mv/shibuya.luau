-- 渋谷の交差点。踊る人は原点で +z を向き、正面のカメラは +z 側。中央の横断歩道は z の向き
set "shibuya"
slab(-75, -.3, -100, 75, 0, 70, M.Asphalt, "383a3e", { CanCollide = false })
local function zebra(cx, cz, yaw, len, w) local at = CF(cx, .004, cz) * A(0, math.rad(yaw), 0) for k = 0, floor(len) - 1 do box(V(w, .010, .50), at * CF(0, 0, k - len / 2 + .5), M.Concrete, vary("dedfdb", .02), FLAT) end end
zebra(0, -2.75, 0, 28, 8.6) zebra(-20, 1, 24, 28, 6) zebra(18, -17, -58, 22, 6) zebra(13, 21, 74, 24, 6) zebra(-12, -23, 66, 20, 6)
for _, q in { { -46, -46, 45, 46 }, { 46, -46, 45, 46 }, { -48, 44, 45, 46 }, { 46, 46, 45, 46 } } do   -- 四すみの歩道
	local at = CF(q[1], 0, q[2]) * A(0, math.rad(q[3]), 0) box(V(q[4], .14, q[4]), at * CF(0, .07, 0), M.Concrete, hex "bcb5a8") box(V(q[4] + .5, .12, q[4] + .5), at * CF(0, .06, 0), M.Concrete, hex "d8d6d0", FLAT)
	box(V(q[4] - 1.6, .010, .5), at * CF(0, .15, (q[2] < 0 and 1 or -1) * (q[4] / 2 - 1.3)), M.SmoothPlastic, hex "d8b23a", FLAT) box(V(5, .012, 3), at * CF(8, .15, (q[2] < 0 and 1 or -1) * (q[4] / 2 - 3.6)), M.Concrete, hex "b8604a", FLAT)
end

-- 青い画面。赤と黄の炎の玉が2つ並ぶ印
local MARK = image(256, 160, function(x, y)
	local u, v, best = (x + .5) / 160 - .8, (y + .5) / 160 - .53, 0
	for _, g in { -1, 1 } do local dx, dy = (u - g * .172) / .215, v / (v < 0 and .33 or .235) local d = math.sqrt(dx * dx + dy * dy) best = math.max(best, 1 - d + .26 * noise(u * 9 + g * 5, v * 7, g) + .10 * noise(u * 24, v * 20, 5)) end
	if best > .52 then return 255, 250, 196 elseif best > .32 then return 255, 206, 44 elseif best > .15 then return 246, 82, 18 elseif best > .02 then return 128, 10, 16 end
	return 10, 14, 244
end)
local function screen(cf, w, h, bare)
	if not bare then box(V(w + .5, h + .5, .3), cf * CF(0, 0, -.18), M.Metal, hex "23252b", FLAT) end
	local p = box(V(w, h, .1), cf, M.SmoothPlastic, hex "0a0ef4", FLAT)
	local g = Instance.new("SurfaceGui") g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence, g.Brightness, g.MaxDistance = Enum.NormalId.Back, Enum.SurfaceGuiSizingMode.PixelsPerStud, 8, 0, 1.15, 5000 g.Parent = p
	local i = Instance.new("ImageLabel") i.Size, i.BackgroundColor3, i.BorderSizePixel, i.ScaleType, i.ImageContent = UDim2.fromScale(1, 1), rgb(10, 14, 244), 0, Enum.ScaleType.Fit, MARK i.Parent = g
end
--- 四角いビル。窓の帯は、1階ぶんずつ胴を巻く。signs は、正面（+z 側）から見た { 右の面か, x, y, 幅, 高さ, 色か nil（青い画面） }
local function tower(x, z, yaw, w, d, h, wall, glass, signs, step)
	local at, st = CF(x, 0, z) * A(0, math.rad(yaw), 0), step or 3.5
	local function b(sx, sy, sz, cx, cy, cz, mat, c, e) return box(V(sx, sy, sz), at * CF(cx, cy, cz), mat, hex(c), e) end
	b(w, h, d, 0, h / 2, 0, M.Concrete, wall)
	for k = 1, floor(h / st) - 1 do b(w + .06, st * .58, d + .06, 0, k * st + st * .45, 0, M.SmoothPlastic, vary(glass, .015), { Reflectance = .10, CastShadow = false }) end
	b(w + .10, 3.0, d + .10, 0, 1.6, 0, M.SmoothPlastic, "2c3036", { Reflectance = .08, CastShadow = false }) b(w + .7, .35, d + .7, 0, 3.4, 0, M.Metal, "d9d9d6", FLAT)
	local n = math.max(2, floor(w / 2.6)) for k = 0, n do b(.22, h - 3.6, .16, (k / n - .5) * w, h / 2 + 1.8, d / 2 + .08, M.Concrete, wall, FLAT) end
	n = math.max(2, floor(d / 2.6)) for _, g in { 1, -1 } do for k = 0, n do b(.16, h - 3.6, .22, g * (w / 2 + .08), h / 2 + 1.8, (k / n - .5) * d, M.Concrete, wall, FLAT) end end
	b(w + .3, .7, d + .3, 0, h + .3, 0, M.Concrete, vary(wall, .03), FLAT) b(w * .4, 2.2, d * .4, -w * .1, h + 1.6, 0, M.Concrete, "8d9095") b(1.6, 1.4, 1.6, w * .3, h + 1.2, d * .1, M.Metal, "a7abb0")
	for _, s in signs or {} do
		local cf = at * (s[1] == 0 and CF(s[2], s[3], d / 2 + .35) or CF(s[1] * (w / 2 + .35), s[3], s[2]) * A(0, s[1] * PI / 2, 0))
		if s[6] then box(V(s[4], s[5], .3), cf, M.SmoothPlastic, hex(s[6]), FLAT) box(V(s[4] * .5, s[5] * .74, .32), cf, M.SmoothPlastic, hex(s[6] == "f2f2ee" and "d23a36" or "f6f4ee"), FLAT) else screen(cf, s[4], s[5]) end
	end
end
-- 右手前の、丸いガラスのビル
do
	local x, z, r, h = 17.5, -36, 11.5, 30 local at = CF(x, 0, z)
	pole(V(x, 0, z), V(x, h, z), r, M.SmoothPlastic, "8fa3ae", { Reflectance = .16 }) pole(V(x, h, z), V(x, h + 1.4, z), r + .35, M.Metal, "d4d8da") pole(V(x, h + 1.4, z), V(x, h + 3, z), r - 2, M.Concrete, "9aa0a4")
	for k = 1, 9 do pole(V(x, k * 3 - .18, z), V(x, k * 3 + .18, z), r + .12, M.Metal, "c9d0d3", FLAT) end
	for k = 0, 43 do local a = k / 44 * 2 * PI box(V(.16, h, .22), at * A(0, a, 0) * CF(0, h / 2, r + .08), M.Metal, hex "dfe4e6", FLAT) end
	pole(V(x, 0, z), V(x, 3.2, z), r + .2, M.SmoothPlastic, "2a2e34", FLAT) pole(V(x, 3.2, z), V(x, 3.6, z), r + .9, M.Metal, "e4e6e6", FLAT)
	screen(at * A(0, math.rad(-32), 0) * CF(0, 10.6, r + 1.1), 10, 6.6) screen(at * A(0, math.rad(-26), 0) * CF(0, 21.5, r + 1.1), 12, 8)
	for _, q in { { 14, 9, 3, 6 } } do screen(at * A(0, math.rad(q[1]), 0) * CF(0, q[2], r + .6), q[3], q[4]) end
end
tower(-25, -35, 22, 17, 14, 33, "c9c5bd", "39424e", { { 0, 1.5, 21, 10, 7 }, { 0, -3.4, 10.5, 6.4, 5 }, { 0, 5.2, 9, 2.0, 9, "f2f2ee" }, { 1, 2, 17, 4, 12 }, { 1, -4, 9, 2, 8, "d23a36" } })
tower(-43, -27, 34, 14, 14, 27, "b7b2aa", "4a525c", { { 0, 0, 17, 9, 6 }, { 1, 0, 14, 5, 9 } })
tower(44, -31, -36, 15, 14, 31, "c2c4c6", "3c4652", { { 0, -2, 20, 8, 7 }, { 0, 4.5, 11, 3, 9 }, { -1, 0, 16, 5, 10 } })
tower(-10.5, -57, 6, 9, 12, 25, "d6d2ca", "525c66", { { 0, .5, 17, 6, 5 }, { 0, -2.6, 8.5, 2, 7, "e8c23a" }, { 0, 2.4, 8.5, 2.6, 6 } }) tower(-19, -62, 10, 8, 12, 31, "a9adb2", "3b444e", { { 0, 0, 22, 5, 6 }, { 1, 2, 14, 3, 12 } })
tower(-1.5, -76, 0, 10, 12, 23, "cfcac2", "4b5560", { { 0, 0, 15, 7.5, 5.4 }, { 0, -2.6, 8, 2.4, 6 }, { 0, 2.8, 8, 2.2, 6, "f2f2ee" } }) tower(7.6, -66, -6, 8, 12, 27, "b9bcbe", "414a55", { { 0, 0, 19, 5.6, 6 }, { -1, 3, 12, 3, 10 }, { 0, -1.6, 9.5, 3, 5 } })
-- 右（上から見たときの、画面が3つ重なるビル）と、うしろ側
tower(33.5, 1, -90, 20, 12, 30, "c7c9ca", "3f4853", { { 0, 2.6, 22, 11, 7 }, { 0, 2.6, 14, 11, 7 }, { 0, 2.6, 6.2, 11, 6.4 }, { 0, -6.5, 15, 3, 14, "f2f2ee" } })
tower(-22, 50, 160, 18, 12, 24, "c8c2b8", "4a535d", { { 0, 0, 15, 9, 6 } }) tower(6, 60, 180, 22, 12, 28, "b4b8bb", "3e4751", { { 0, 3, 18, 10, 7 }, { 0, -7, 12, 4, 10 } }) tower(38, 48, 215, 16, 12, 26, "cdc8be", "47505b", { { 0, 0, 17, 9, 6 } }) tower(-46, 22, 95, 18, 12, 27, "bdbbb6", "434c57", { { 0, 0, 17, 9, 6 }, { 0, -6, 10, 3, 8, "d23a36" } })
for _, q in { { -18.5, -21, 7.5, 2.8 }, { -22.5, -19, 8.5, 3.2 }, { -29, -17, 9, 3.4 }, { 23, -19, 7, 2.6 }, { 28, -17, 8.5, 3.2 }, { -5, -47, 7, 2.6 }, { 1.5, -50, 7.5, 2.8 }, { 7, -48, 6.5, 2.4 }, { 21, 24, 9, 3.8 }, { 27, 28, 8, 3.2 }, { -24, 24, 9, 3.6 }, { -30, 30, 9, 3.6 }, { -31, -8, 8, 3 }, { 4, 40, 8, 3.2 }, { -8, 42, 8.5, 3.2 } } do tree(q[1], q[2], q[3], q[4], .1) end
for _, q in { { -10.5, -20 }, { 11, -21 }, { 17, 13 }, { -17, 17 } } do   -- 信号と街灯
	pole(V(q[1], 0, q[2]), V(q[1], 6.4, q[2]), .09, M.Metal, "7d8186") pole(V(q[1], 5.6, q[2]), V(q[1] - math.sign(q[1]) * 2.4, 5.7, q[2]), .05, M.Metal, "7d8186", FLAT)
	slab(q[1] - math.sign(q[1]) * 2.4 - .55, 5.45, q[2] - .1, q[1] - math.sign(q[1]) * 2.4 + .55, 5.85, q[2] + .1, M.Metal, "d6d8d8", FLAT) for k = -1, 1 do ball(V(q[1] - math.sign(q[1]) * 2.4 + k * .34, 5.65, q[2] + .08), .13, k == 1 and M.Neon or M.SmoothPlastic, k == 1 and "ff3a2a" or k == 0 and "5a4a20" or "1e4a3a", FLAT) end
	slab(q[1] - .7, 6.3, q[2] - .12, q[1] + .7, 6.45, q[2] + .12, M.Metal, "a5a9ad", FLAT)
end

-- 遠くの大勢。1枚の形に何十人もまとめる。sea は布を振って前（+z）を向く人、walk はあちこちへ歩く人
local TOPS, LOWS, HAIRS = { "f0f1f3", "e8e9ec", "8c8f96", "1e1f24", "f2efe8", "a9b6c4", "6f7a86", "d9b9b4", "c9bfa8", "2f3440" }, { "2b2f3a", "8a7a5e", "1b1c20", "5a6478", "bfae8c" }, { "17151a", "221a1a", "2e2220", "131217" }
local function patch(name, list, waving)
	local m, ink, r = new(), {}, Random.new(#name * 7 + 1)
	for _, q in list do
		local T = CF(q[1], 0, q[2]) * A(0, q[3], 0) local function p(x, y, z) return T * V(x, y, z) end
		local function dab(color, f) local from, c = #m.v, hex(color) f() for i = from + 1, #m.v do ink[i] = c end end
		local function tube(seg, rows) m:grid(seg, #rows - 1, function(u, v) local e, a = rows[floor(v * (#rows - 1) + .5) + 1], u * 2 * PI return p(e[1] + sin(a) * e[4], e[2], e[3] + cos(a) * e[5]) end, nil, true) end
		local function pick(L) return L[r:NextInteger(1, #L)] end
		local h, step = r:NextNumber(-.06, .06), waving and 0 or .16
		dab(pick { "cf9c80", "deb096", "c8937a" }, function() tube(8, { { 0, 1.79 + h, .01, 0, 0 }, { 0, 1.76 + h, .01, .115, .115 }, { 0, 1.60 + h, .01, .125, .12 }, { 0, 1.53 + h, .01, .09, .09 }, { 0, 1.46 + h, 0, .06, .06 } }) end)
		dab(pick(HAIRS), function() local long = r:NextNumber() < .35 and .20 or .05 tube(8, { { 0, 1.845 + h, -.01, 0, 0 }, { 0, 1.815 + h, -.015, .11, .11 }, { 0, 1.73 + h, -.022, .142, .125 }, { 0, 1.66 + h - long, -.05, .125, .10 } }) end)
		dab(pick(TOPS), function() tube(8, { { 0, 1.48 + h, 0, .06, .05 }, { 0, 1.44 + h, 0, .20, .11 }, { 0, 1.18, 0, .20, .13 }, { 0, .94, 0, .19, .13 } }) end)
		dab(pick(LOWS), function() for _, g in { 1, -1 } do tube(5, { { g * .09, .96, 0, .10, .11 }, { g * .09, .5, g * step * .6, .08, .09 }, { g * .09, .02, g * step * 1.6, .08, .10 } }) end end)
		if waving then
			local two, sw = r:NextNumber() < .3, r:NextNumber(-.12, .12)
			for _, g in { 1, -1 } do dab("d6a68c", function() if g == 1 or two then tube(5, { { g * .20 + sw, 1.99 + h, .08, .035, .04 }, { g * .25, 1.70 + h, .03, .045, .05 }, { g * .21, 1.42 + h, 0, .06, .06 } }) else tube(5, { { g * .23, 1.42, 0, .055, .06 }, { g * .26, 1.15, 0, .05, .055 }, { g * .25, .88, .05, .035, .04 } }) end end) end
			dab(pick { "7f9dbd", "8fb0d2", "7394b8", "9dbad8" }, function() local a, pts = r:NextNumber(0, 6.28), {} for k = 0, 6 do local s = (k / 6 - .25) * .86 pts[k + 1] = p(.20 + sw + sin(a) * s, 2.06 + h + .10 * sin(k * 1.1 + a * 3) - .10 * math.abs(s), .08 + cos(a) * s) end m:cord(pts, .078) end)
		else dab("d6a68c", function() for _, g in { 1, -1 } do tube(4, { { g * .23, 1.42, 0, .055, .06 }, { g * .25, .86, -g * step * .8, .035, .04 } }) end end) end
	end
	local k = 0 m.paint = function() k += 1 return ink[k] end
	return m:done(M.SmoothPlastic, WHITE, { CastShadow = false })
end
local rs, sea, away = Random.new(21), {}, {}
for k = 0, 39 do sea[k + 1] = { (k % 8 - 3.5) * .78 + rs:NextNumber(-.12, .12), (k // 8 - 2) * .82 + rs:NextNumber(-.12, .12), rs:NextNumber(-.4, .4) } end
for k = 0, 27 do away[k + 1] = { rs:NextNumber(-7, 7), rs:NextNumber(-7, 7), rs:NextNumber(0, 6.28) } end
group "sea" do local p = patch("sea", sea, true) for _ = 2, 52 do p:Clone().Parent = home end end close()
group "walk" do local p = patch("walkers", away) for _ = 2, 30 do p:Clone().Parent = home end end close()

-- 自転車。+z が前。車輪とペダルは別に回す
local function wheel(name) group(name) local m = new() m:grid(28, 8, function(u, v) local a, b = u * 2 * PI, -v * 2 * PI local r = .315 + .020 * cos(b) return V(.017 * sin(b), r * cos(a), r * sin(a)) end) m:done(M.SmoothPlastic, hex "141416")
	for _, x in { 1, -1 } do for k = 0, 13 do local a = k / 14 * 2 * PI pole(V(x * .02, 0, 0), V(0, .30 * cos(a + x * .1), .30 * sin(a + x * .1)), .0022, M.Metal, "c4c8cc", FLAT) end end pole(V(-.045, 0, 0), V(.045, 0, 0), .022, M.Metal, "a8acb0") close() end
wheel "wheelF" wheel "wheelR"
group "crank" pole(V(-.05, 0, 0), V(.05, 0, 0), .035, M.Metal, "8c9094") pole(V(.055, 0, 0), V(.062, 0, 0), .10, M.Metal, "9a9ea2") for _, g in { 1, -1 } do beam(V(g * .07, 0, 0), V(g * .07, 0, g * .16), .016, .022, M.Metal, "b4b8bc") slab(g * .07 - (g > 0 and 0 or .10), -.012, g * .16 - .035, g * .07 + (g > 0 and .10 or 0), .012, g * .16 + .035, M.SmoothPlastic, "1a1a1c") end close()
group "bike" do
	local K, dk = "17181b", { Reflectance = .08 } local head, seat, crank = V(0, .80, .36), V(0, .80, -.19), V(0, .29, -.05)
	pole(V(0, .66, .41), crank, .021, M.Metal, K, dk) pole(V(0, .78, .37), V(0, .40, -.12), .016, M.Metal, K, dk) pole(crank, seat, .018, M.Metal, K, dk) pole(V(0, .60, .43), V(0, 1.00, .30), .019, M.Metal, K, dk)
	for _, g in { 1, -1 } do pole(V(g * .045, .335, .55), V(g * .03, .66, .41), .013, M.Metal, "c9ccd0") pole(V(g * .05, .335, -.53), V(g * .02, .30, -.05), .011, M.Metal, K) pole(V(g * .05, .335, -.53), V(g * .015, .66, -.17), .010, M.Metal, K)
		pole(V(0, 1.00, .30), V(g * .22, 1.03, .30), .012, M.Metal, "c9ccd0") pole(V(g * .22, 1.03, .30), V(g * .27, 1.01, .14), .012, M.Metal, "c9ccd0") pole(V(g * .262, 1.012, .19), V(g * .272, 1.008, .10), .018, M.SmoothPlastic, "141416") pole(V(g * .16, .36, -.62), V(g * .05, .335, -.53), .006, M.Metal, "8c9094") end
	box(V(.15, .055, .25), CF(0, .875, -.20), M.SmoothPlastic, hex "1c1a19") box(V(.10, .05, .12), CF(0, .872, -.06), M.SmoothPlastic, hex "1c1a19") pole(seat, V(0, .86, -.20), .014, M.Metal, "c9ccd0")
	for k = -4, 8 do local a = k / 10 * PI box(V(.052, .008, .115), CF(0, .335, -.53) * A(-a, 0, 0) * CF(0, .355, 0), M.Metal, hex "2a2b2f", FLAT) box(V(.052, .008, .115), CF(0, .335, .55) * A(-a + .5, 0, 0) * CF(0, .355, 0), M.Metal, hex "2a2b2f", FLAT) end   -- 泥よけ
	pole(V(0, .74, .52), V(0, .74, .60), .045, M.Metal, "d4d7da") pole(V(0, .74, .60), V(0, .74, .605), .038, M.Neon, "fff6dc") slab(-.15, .72, -.78, .15, .735, -.36, M.Metal, "8c9094", FLAT) slab(-.03, .56, -.93, .03, .62, -.90, M.SmoothPlastic, "c02020", FLAT)
end close()
-- 大きいビデオカメラ。レンズは +z
group "cam" do
	local K = "17181b" slab(-.055, -.07, -.17, .055, .075, .13, M.SmoothPlastic, K) slab(-.045, -.055, -.30, .045, .06, -.17, M.SmoothPlastic, "232428") pole(V(0, .0, .13), V(0, .0, .25), .055, M.SmoothPlastic, "101114") pole(V(0, 0, .25), V(0, 0, .32), .070, M.SmoothPlastic, "1b1c1f") pole(V(0, 0, .315), V(0, 0, .323), .058, M.Glass, "2a3a58", { Reflectance = .35 })
	slab(-.078, -.062, .30, .078, .062, .37, M.SmoothPlastic, "141518") slab(-.060, -.046, .366, .060, .046, .372, M.SmoothPlastic, "1c2840", { Reflectance = .3 }) slab(-.014, .125, -.12, .014, .15, .12, M.SmoothPlastic, K) for _, z in { -.11, .11 } do slab(-.012, .07, z - .012, .012, .14, z + .012, M.SmoothPlastic, K) end
	pole(V(-.075, .05, -.02), V(-.075, .05, .22), .021, M.SmoothPlastic, "26272b") pole(V(.02, .115, -.02), V(.02, .115, -.20), .030, M.SmoothPlastic, "1b1c1f") pole(V(.02, .115, -.20), V(.02, .115, -.235), .038, M.SmoothPlastic, "0c0c0e") slab(-.057, -.03, -.08, -.054, .03, .06, M.SmoothPlastic, "8a8e94") slab(.054, .0, -.02, .058, .02, .04, M.Neon, "e8281e")
end close()
group "rose" do local R = "c01424" pole(V(-.13, 0, 0), V(.10, .004, .004), .0055, M.SmoothPlastic, "2f6a2a") for _, q in { { 0, 0, 0, .030 }, { .012, .016, .010, .024 }, { .012, -.015, .008, .024 }, { .014, .004, -.018, .024 }, { .024, .004, .010, .018 } } do ball(V(.115 + q[1], q[2], q[3]), q[4], M.SmoothPlastic, vary(R, .04)) end box(V(.05, .004, .026), CF(.045, .022, 0) * A(0, 0, .6), M.SmoothPlastic, hex "3a7a30") box(V(.05, .004, .024), CF(.01, -.02, 0) * A(0, 0, -.7), M.SmoothPlastic, hex "3a7a30") end close()
return finish()
