-- 骨で曲がる服（上着・縁のひも・シャツ・ズボン）。編集画面で作った骨つきの形は「プレイ」で描かれないので、プレイ中は遊ぶ人の側でも同じ物を作る
local function mid(a, b, lo, hi) return function(p) return a, b, smooth((lo - p.Y) / (lo - hi)) end end
local waist = mid("C", "P", 1.25, 1.03)

-- ───── 上着 ─────
local N, TH = 4.4, .011   -- 角の立ち方、布の厚み
local BODY = { { 1.499, .066, .064, .050, 0 }, { 1.497, .072, .068, .050, 1 }, { 1.489, .122, .086, .054, 1 }, { 1.474, .178, .103, .060, 1 }, { 1.448, .207, .116, .066, 1 }, { 1.40, .217, .125, .074, 1 }, { 1.30, .218, .130, .084, 1 }, { 1.24, .214, .128, .087, 1 }, { 1.19, .209, .126, .089, 1 }, { 1.14, .205, .124, .092, 1 }, { 1.09, .203, .123, .098, 1 }, { 1.04, .203, .124, .104, 1 }, { .98, .207, .128, .114, 1 }, { .92, .213, .134, .128, 1 }, { .872, .218, .139, .139, 1 }, { .868, .217, .138, .140, 0 } }
local function front(x, y) local _, hw, hd = rowY(BODY, y) return hd * (1 - math.min(1, math.abs(x) / hw) ^ N) ^ (1 / N) end
local function open(y) local _, _, _, ow = rowY(BODY, y) return ow end
local function skirt(p)   -- すそは、ももに少しつられて動く
	if p.Y > 1.0 then return waist(p) end
	return "P", p.X > 0 and "JL" or "JR", .5 * smooth((1.0 - p.Y) / .13) * smooth((p.Z + .10) / .20)
end
local suit = new(.34)
suit:grid(100, #BODY - 1, function(u, v)
	local y, hw, hd, ow, solid = row(BODY, v * (#BODY - 1))
	local t = TH * clamp((u - .49) / .02, 0, 1) * clamp((1 - u) / .02, 0, 1) * solid + (1 - solid) * TH / 2
	local k = u <= .49 and u / .49 or u < .51 and 1 or u <= .98 and 1 - (u - .51) / .47 or 0
	local a0 = math.asin(clamp(ow / hw, 0, 1) ^ (N / 2)) local a = a0 + (2 * PI - 2 * a0) * k
	return V(bend(sin(a), N) * (hw - t), y, bend(cos(a), N) * (hd - t))
end, skirt, true)
-- 下えりと上えり。角のある1枚の板を、前の開きに沿わせる
local LAPEL = { { 1.496, .078 }, { 1.45, .118 }, { 1.416, .142 }, { 1.404, .121 }, { 1.398, .122 }, { 1.386, .163 }, { 1.36, .158 }, { 1.30, .143 }, { 1.22, .117 }, { 1.13, .094 } }
local function lapel(g) return function(u, v)
	if g < 0 then u = 1 - u end
	local y, xo = row(LAPEL, v * (#LAPEL - 1)) local xi = math.min(open(y) - .004, xo - .002)
	local k, up = clamp((u - .1) / .8, 0, 1), (u < .05 or u > .95) and 0 or 1
	local x = xi + (xo - xi) * k
	return V(x * g, y, front(x, y) + .002 + .011 * up * (1 - .35 * k))
end end
for _, g in { 1, -1 } do suit:grid(10, (#LAPEL - 1) * 3, lapel(g), waist) end
-- そで
local SLEEVE = { { 1.479, 0, 0 }, { 1.478, .026, .034 }, { 1.470, .047, .056 }, { 1.452, .064, .071 }, { 1.42, .076, .080 }, { 1.32, .078, .080 }, { 1.22, .075, .077 }, { 1.19, .074, .076 }, { 1.165, .074, .076 }, { 1.141, .073, .076 }, { 1.117, .073, .075 }, { 1.09, .072, .074 }, { 1.06, .071, .073 }, { .98, .064, .069 }, { .912, .060, .068 }, { .906, .059, .067 }, { .906, .053, .061 }, { .94, .050, .058 } }
for s, g in { L = 1, R = -1 } do suit:tube(SLEEVE, .245 * g, 4, mid("S" .. s, "E" .. s, 1.20, 1.08)) end

-- ───── 縁の白いひも ─────
local trim, R = new(), .0036
local function along(n, f) local l = {} for i = 0, n do l[#l + 1] = f(i / n) end return l end
for s, g in { L = 1, R = -1 } do
	trim:cord(along(30, function(t) local y = 1.13 - .262 * t local x = open(y) return V(x * g, y, front(x, y) + .003) end), R, skirt)
	trim:cord(along(54, function(t) local y, x = row(LAPEL, t * (#LAPEL - 1)) return V(x * g, y, front(x, y) + .010) end), R, waist)
	trim:cord(along(24, function(t) local x = .213 - .078 * t local y = 1.345 - .055 * sin(t * PI * .5) - .018 * sin(t * PI) return V(x * g, y, front(x, y) + .003) end), R, waist)
	trim:cord(along(48, function(t) local k = t * 4 local e, m = k // 1, k % 1 local x, y = .118 + .076 * (e == 0 and m or e == 1 and 1 or e == 2 and 1 - m or 0), 1.030 - .034 * (e == 0 and 0 or e == 1 and m or e == 2 and 1 or e == 3 and 1 - m or 0) return V(x * g, y + .006 * (x - .118) / .076, front(x, y) + .003) end), R * .75, skirt)
	trim:cord(along(40, function(t) local a = t * 2 * PI local y = .955 + .028 * (1 - math.abs(sin(a / 2))) return V(.245 * g + bend(sin(a) * g, 4) * .0645, y, -bend(cos(a), 4) * .0715) end), R, function() return "E" .. s end)
end
-- 背中のヨーク
trim:cord(along(70, function(t)
	local a = PI * (.5 + t) local y = 1.335 - .040 * math.abs(sin(t * PI * 2)) ^ .8 + (math.abs(t - .5) < .06 and -.02 * (1 - math.abs(t - .5) / .06) or 0)
	local _, hw, hd = rowY(BODY, y) return V(bend(sin(a), N) * (hw + .003), y, bend(cos(a), N) * (hd + .003))
end), R, waist)

-- ───── シャツ・ズボン ─────
local shirt = new(.34)
local INNER = { { 1.482, 0, 0 }, { 1.480, .052, .050 }, { 1.468, .105, .074 }, { 1.44, .160, .094 }, { 1.38, .188, .106 }, { 1.28, .190, .110 }, { 1.22, .187, .108 }, { 1.17, .184, .106 }, { 1.12, .181, .105 }, { 1.07, .180, .104 }, { 1.0, .182, .105 }, { .97, .180, .103 }, { .96, 0, 0 } }
shirt:tube(INNER, 0, 4, waist, 48)
local function chest(x, y) local _, hw, hd = rowY(INNER, y) return hd * (1 - math.min(1, math.abs(x) / hw) ^ 4) ^ .25 end
local NECK = { { 1.490, .056, .050 }, { 1.468, .074, .050 }, { 1.43, .080, .036 }, { 1.395, .062, .022 }, { 1.372, .034, .012 } }   -- シャツのえり: 高さ, 外側, 内側
for _, g in { 1, -1 } do shirt:grid(8, (#NECK - 1) * 3, function(u, v)
	if g < 0 then u = 1 - u end
	local y, xo, xi = row(NECK, v * (#NECK - 1)) local k = clamp((u - .12) / .76, 0, 1) local x = xi + (xo - xi) * k
	return V(x * g, y, chest(x, math.min(y, 1.46)) + (y > 1.46 and -.4 * (y - 1.46) or 0) + ((u < .06 or u > .94) and 0 or .012 - .004 * k))
end, waist) end
for s, g in { L = 1, R = -1 } do shirt:tube({ { .93, .044, .054 }, { .904, .049, .058 }, { .888, .049, .058 }, { .884, .046, .055 }, { .886, .020, .030 } }, .245 * g, 4, function() return "E" .. s end) end
for _, y in { 1.29, 1.21, 1.13, 1.05 } do shirt:grid(12, 3, function(u, v) local r, a = ({ 0, .0062, .0066, .0066 })[math.round(v * 3) + 1], u * 2 * PI return V(sin(a) * r, y + cos(a) * r, chest(0, y) + (v < .9 and .0045 or 0)) end, waist) end

local pants = new(.34)
pants:tube({ { 1.006, 0, 0 }, { 1.004, .170, .096 }, { .985, .184, .107 }, { .93, .188, .114 }, { .87, .187, .114 }, { .845, .172, .104 }, { .838, 0, 0 } }, 0, 4, function() return "P" end, 40)
for s, g in { L = 1, R = -1 } do pants:tube({ { 1.02, 0, 0 }, { 1.017, .042, .050 }, { 1.0, .070, .082 }, { .96, .085, .100 }, { .90, .0885, .104 }, { .80, .088, .101 }, { .68, .084, .094 }, { .60, .081, .089 }, { .57, .080, .087 }, { .54, .0795, .086 }, { .512, .079, .085 }, { .484, .079, .085 }, { .455, .079, .085 }, { .42, .079, .085 }, { .30, .080, .086 }, { .17, .083, .089 }, { .076, .086, .092 }, { .070, .085, .091 }, { .070, .074, .080 }, { .12, .070, .076 } }, .095 * g, 4, mid("J" .. s, "K" .. s, .575, .449)) end

-- ───── 布の目と、ゆるいしわ ─────
local W = 256
local height, rng = table.create(W * W), Random.new(3)
for y = 0, W - 1 do for x = 0, W - 1 do
	local a, b = x / W * 2 * PI, y / W * 2 * PI   -- 端がつながるよう、輪の上の点で乱数を引く
	height[y * W + x + 1] = noise(cos(a) * .9 + 5, sin(a) * .9 + cos(b) * .5, sin(b) * .5) * 13 + noise(cos(a) * 2 + 9, sin(a) * 2 + cos(b), sin(b)) * 5 + rng:NextNumber(-.05, .05)
end end
local weave = image(W, W, function(x, y)
	local h = height[y * W + x + 1]
	local nx, ny = h - height[y * W + (x + 1) % W + 1], height[(y + 1) % W * W + x + 1] - h
	local l = 127.5 / math.sqrt(nx * nx + ny * ny + 1) return 127.5 + nx * l, 127.5 + ny * l, 127.5 + l
end)
local function gray(v) return image(8, 8, function() return v end) end
local COTTON, VELVET = gray(205), gray(225)
local function cloth(rough) return look({ NormalMap = weave, RoughnessMap = rough }) end

local soft = { suit = suit:done(M.SmoothPlastic, Color3.new(1, 1, 1)), pants = pants:done(M.SmoothPlastic, Color3.new(1, 1, 1)), shirt = shirt:done(M.SmoothPlastic, Color3.new(1, 1, 1)), pipe = trim:done(M.SmoothPlastic, Color3.new(1, 1, 1), { CastShadow = false }) }
for _, k in { "suit", "pants", "shirt" } do cloth(COTTON).Parent = soft[k] end
