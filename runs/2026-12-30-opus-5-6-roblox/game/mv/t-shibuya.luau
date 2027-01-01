-- ───── 渋谷の交差点（2回目のサビ）: 116.88〜143.17 秒 ─────
MOOD.shibuya = { Lighting = { ClockTime = 13, GeographicLatitude = 40, Brightness = 1.55, ExposureCompensation = .32, Ambient = rgb(122, 123, 126), OutdoorAmbient = rgb(158, 160, 164), ColorShift_Top = rgb(255, 250, 244), EnvironmentDiffuseScale = .12, EnvironmentSpecularScale = .3 },
	Atmosphere = { Density = .22, Offset = .1, Color = rgb(214, 218, 224), Decay = rgb(196, 202, 210), Glare = 0, Haze = 2.2 }, ColorCorrectionEffect = { Contrast = .12, Saturation = .06, Brightness = 0, TintColor = rgb(254, 254, 255) }, BloomEffect = { Intensity = .2, Size = 24, Threshold = 1.8 } }
local R = Random.new(17)
local STROLL = loop(20, function(u) return walk(stand { p = { 0, .92, 0 }, h = { 0, 4, 0 } }, u, .34) end)
--- まわりを囲む人の輪と、横に並ぶ列
local RING, ROWS = {}, {}
for k, r in { 3.75, 4.5, 5.3 } do local n = floor(r * 2 * PI / .86) for i = 0, n - 1 do local a = (i + (k % 2) * .5) / n * 2 * PI RING[#RING + 1] = { KINDS[R:NextInteger(1, #KINDS)], sin(a) * r + R:NextNumber(-.1, .1), cos(a) * r + R:NextNumber(-.1, .1), math.deg(a) + 180 + R:NextNumber(-14, 14), .5 * R:NextNumber(.9, 1.15), R:NextNumber(), i % 10 < 7 } end end
for k = 0, 2 do for i = 0, 15 do ROWS[#ROWS + 1] = { KINDS[R:NextInteger(1, #KINDS)], (i - 7.5) * .84 + (k % 2) * .4 + R:NextNumber(-.1, .1), -k * .8 + R:NextNumber(-.1, .1), -(i - 7.5) * 2.4 + R:NextNumber(-10, 10), .5 * R:NextNumber(.9, 1.15), R:NextNumber(), i % 10 < 7 } end end
local function ring(t, skip) for _, q in RING do if not (skip and skip(q)) then waver(q, t) end end end
local function rows(t, z, bow, tight) for i, q in ROWS do local p = table.clone(q) p[3] += z waver(p, t, bow) end end
--- 遠くの大勢。list は { x, z, 向き }。1つずつ、拍に合わせてゆれる
local FIELD, AROUND = {}, {}
for r = 0, 5 do local n = 7 + r % 2 for i = 0, n - 1 do FIELD[#FIELD + 1] = { (i - (n - 1) / 2) * 6.3, -r * 4.15, -(i - (n - 1) / 2) * 5 } end end
for k, r in { 8.4, 12.6 } do local n = floor(r * 2 * PI / 6.0) for i = 0, n - 1 do local a = (i + k * .5) / n * 2 * PI AROUND[#AROUND + 1] = { sin(a) * r, cos(a) * r, math.deg(a) + 180 } end end
local MID = props["shibuya.sea"][1][1]:GetAttribute("Center") * S
local function sea(list, t, x, z, sink) each("sea", function(i) local q = list[i] if not q then return nil end local w = t * BPS * PI + i * 1.9 return stop(q[1] + (x or 0) + .16 * sin(w), q[2] + (z or 0), q[3], .06 * math.abs(cos(w)) - (sink or 0)) * A(.22 * (sink or 0), 0, 0) * CF(MID) end) end
-- 頭のうしろで手を組み、腰を落として横にゆれる
local function sway(t, k, deep) local b = t * BPS + (k or 0) local w, side = .5 + .5 * cos(b * 2 * PI), sin(b * PI) return stand { a = "head", p = { .06 * side, .80 - .07 * w - (deep or 0), 0 }, c = { 6 * side, 6, 5 * side }, r = { 0, 4, -3 * side }, h = { 0, -2, -3 * side }, L = { .25, 0, 0 }, R = { -.25, 0, 0 }, Lt = { 38, 0 }, Rt = { 38, 0 }, k = { 34, 34 } } end
--- 自転車と、こぐ人。turn は車輪の回った角度
local function ride(cf, turn, pose, mouth)
	prop("bike", cf) prop("wheelF", cf * CF(0, .335 * S, .55 * S) * A(turn, 0, 0)) prop("wheelR", cf * CF(0, .335 * S, -.53 * S) * A(turn, 0, 0)) local a = turn * .42 prop("crank", cf * CF(0, .29 * S, -.05 * S) * A(a, 0, 0))
	local s = pose or stand { r = { 0, 16, 0 }, c = { 0, 16, 0 }, h = { 0, -20, 0 } } s.p = { 0, .985, -.18 } s.k = { 4, 4 } s.Lt, s.Rt = { 2, 0 }, { 2, 0 }
	for g, n in { [1] = "L", [-1] = "R" } do s[n] = { g * .115, .29 - .16 * g * sin(a) - .075, -.09 + .16 * g * cos(a) } end
	if not pose or pose.wL[4] == 0 then s.wL = { .27, 1.03, .13, 1 } s.aL = { 0, 0, .4, .5, -.7, -.4, 0, -.1, 1, -1, .2, 0, .9, .3, 0 } end if not pose then s.wR = { -.27, 1.03, .13, 1 } s.aR = { 0, 0, .4, .5, -.7, -.4, 0, -.1, 1, -1, .2, 0, .9, .3, 0 } end
	act("elder", cf, s, mouth)
end

cut(116.88, "shibuya", function(t, s)
	chorus("c3", t, 3, stop(0, 0, 62 - 14 * s), lip(t), true) sea(FIELD, t, 0, -13)
	view({ .02 + .10 * s, 1.50, 1.22, .05, 1.67, 0, 27 }, 1.0, .7)
end)
cut(118.58, "shibuya", function(t, s)
	chorus("c3", t, 3, stop(-.50, -.5, 0)) chorus("purple", t, 3, stop(.72, -.6, 0))
	for i = 0, 27 do local g = i % 2 * 2 - 1 local x = ((i * 1.37 + t * 1.15 * (1 + i % 3 * .2)) % 18 - 9) * g mob(KINDS[i % #KINDS + 1], stop(x, -7.5 - (i % 5) * 1.1, 90 * g), STROLL(t * 1.7 + i * .3)) end
	each("walk", function(i) if i > 6 then return nil end return stop((i - 3.5) * 9 + s * (i % 2 * 2 - 1), -20 - i % 2 * 5, i * 50) * CF(props["shibuya.walk"][1][1]:GetAttribute("Center") * S) end)
	view({ .12, .36, 3.05, .11, .35, 0, 22 }, 3.0, .5)
end)
local PAVE = {} do local r = Random.new(5) for k = 0, 29 do local a = k * 2.39996 local d = k < 12 and 19 + r:NextNumber(-2, 3) or 28 + r:NextNumber(-4, 6) PAVE[k + 1] = { sin(a) * d, cos(a) * d, r:NextNumber(0, 360), r:NextNumber(.5, 1.1) } end end
cut(120.08, "shibuya", function(t, s)
	chorus("c3", t, 3, stop(-.55, 0, 20)) chorus("purple", t, 3, stop(.65, 0, 20)) local c = props["shibuya.walk"][1][1]:GetAttribute("Center") * S
	each("walk", function(i) local q = PAVE[i] return stop(q[1], q[2], q[3]) * CF(0, 0, q[4] * s * S) * CF(c) end)
	view({ 15 - .8 * s, 47, 37, 1.5, 0, -4, 37 }, 60, 0)
end)
cut(121.17, "shibuya", function(t, s)
	chorus("c3", t, 3, stop(-.40, 0, 5), "glum") chorus("purple", t, 3, stop(.56, .12, -6)) rows(t, -1.7) sea(FIELD, t, 0, -7)
	flying({ { -1.15, 1.02, 1.15, 1.1, 0 }, { .15, .98, 1.3, .9, .4 }, { 1.05 - .5 * s, 1.18, 1.25, 1.2, .7 } }, t)
	view({ .12, 1.50, 2.15, .08, 1.46, 0, 34 }, 2.0, .4)
end)
-- 正面の引き。うしろの人は、白いシャツで布を持って踊る
local BAND = {} do local r = Random.new(3) for i = 0, 25 do local far = i // 10 local n = far == 0 and 10 or 8 local k = i % 10 BAND[i + 1] = { ({ "mobD", "mobA", "mobD", "mobD", "mobA", "mobB", "mobD" })[i % 7 + 1], (k - 4.5) * (far == 0 and 1.02 or 1.15) + (k < 5 and -.75 or .75) * (far == 0 and 1 or .2) + r:NextNumber(-.12, .12), -.9 - far * 1.25 - r:NextNumber(0, .4), r:NextNumber(-8, 8), .5, i * .5, i % 2 == 0 } end end
cut(121.96, "shibuya", function(t, s)
	local z = smooth(s / 3.7) chorus("c3", t, 3, stop(-.72, 0, 3), "glum") chorus("purple", t, 3, stop(.72, 0, -3)) for _, q in BAND do waver(q, t) end
	each("walk", function(i) if i > 7 then return nil end return stop((i - 4) * 8, -13 - i % 2 * 6, i * 50) * CF(props["shibuya.walk"][1][1]:GetAttribute("Center") * S) end)
	view({ .05, 1.42, lerp(5.7, 3.9, z), .06, lerp(1.46, 1.26, z), 0, 41 }, lerp(5.7, 3.9, z), .08)
end)
-- 赤いフリースの男と。カメラが左から後ろへ回って、正面へ戻る
local ORBIT = rail { { 125.7, 0, 6.5, 2.75, 1.05 }, { 126.5, -4, 5.3, 2.35, 1.10 }, { 127.2, -26, 3.7, 1.75, 1.20 }, { 127.75, -110, 2.35, 1.55, 1.35 }, { 128.3, -178, 2.0, 1.55, 1.40 }, { 128.75, -248, 2.15, 1.5, 1.38 }, { 129.25, -338, 2.7, 1.52, 1.34 }, { 129.8, -358, 2.95, 1.50, 1.32 }, { 130.75, -360, 2.75, 1.48, 1.34 } }
local SHOOT = keys { { 129.0, aL = { -.06, -.16, .30, .6, -.8, -.3, -.4, .3, .8, .2, .9, .2, .7, .4, 0 }, aR = { -.02, -.14, .30, .6, -.8, -.3, -.3, .3, .9, .2, .9, .2, .8, .4, 0 }, h = { 0, 12, 0 }, c = { 0, 6, 0 } }, { 129.7 }, { 130.05, aL = { -.12, .10, .36, .6, -.8, -.2, -.5, .3, .7, .1, .9, .1, .6, .4, 0 }, aR = { .0, .02, .30, .7, -.8, -.2, -.3, .5, .8, .1, .9, -.3, .8, .4, 0 }, h = { 0, 0, 0 }, c = { 0, 0, 0 }, p = { 0, .90, 0 } }, { 134 } }
cut(125.71, "shibuya", function(t)
	local q = ORBIT(t) local a = q[1] * D local sings = t > 129
	act("c3", stop(-.62, 0, 4), sings and groove(stand { aL = "low", aR = t > 129.9 and "guard" or "low", c = { 0, t > 129.9 and 12 or 2, 0 }, p = { 0, .9, 0 } }, t, 1) or sway(t), t > 129.9 and "shout" or sings and lip(t) or "glum")
	local f = stop(.62, 0, -4) if t < 129 then act("fleece", f, sway(t)) else local B = rig2(groove(SHOOT(t), t, .3)) act("fleece", f, B) local up = smooth((t - 129.75) / .35) prop("cam", f * CF(V(lerp(0, .0, up), lerp(1.17, 1.60, up), lerp(.34, .31, up)) * S)) end
	ring(t, function(p) return t < 127 and p[3] > 3.0 and math.abs(p[2]) > 5 end) sea(AROUND, t)
	if t > 126.6 and t < 129.7 then flying({ { sin(a) * (q[2] - .75) - .3, 1.42, cos(a) * (q[2] - .75), 1.1, 0 }, { sin(a + .3) * (q[2] - .9), 1.16, cos(a + .3) * (q[2] - .9), .9, .4 }, { sin(a - .35) * (q[2] - .8), 1.10, cos(a - .35) * (q[2] - .8), 1, .7 } }, t) elseif t >= 129.7 then flying({ { .95, .98, 1.7, 1, .2 }, { -1.3, .85, 1.75, .9, .6 } }, t) end
	view({ sin(a) * q[2], q[3], cos(a) * q[2], 0, q[4], 0, 40 }, q[2] - .1, .16)
end)
-- 肩ごし。青がカメラを指さし、えんじのポロシャツの人が自転車で目の前を横切る
local PASS = rail { { 130.75, 3.4, 1.15 }, { 131.3, 2.35, 1.2 }, { 131.8, 1.45, 1.35 }, { 132.3, .60, 1.72 }, { 132.6, .14, 2.32 }, { 132.75, .04, 2.50 }, { 132.92, -.10, 2.54 } }
cut(130.75, "shibuya", function(t, s)
	local jab = .5 + .5 * cos(t * BPS * PI) act("c3", stop(.16, -.55, 0), groove(stand { aR = "aim", aL = "low", c = { 14, 6 + 4 * jab, 0 }, r = { 0, 4, 0 }, h = { 0, 0, 5 }, L = { .14, 0, .1 }, R = { -.12, 0, -.12 } }, t, 1), "shout")
	local f = stop(-.53, 2.36, 172, -.12) act("fleece", f, SHOOT(131)) prop("cam", stop(-.21, 1.92, 176, 1.32)) rows(t, -2.6) sea(FIELD, t, 0, -8)
	local p = PASS(t) if t > 130.9 then local lean = smooth((t - 131.7) / .5) ride(stop(p[1], p[2], -90 + 62 * lean, .30 * smooth((t - 132.35) / .3)), -s * 7) end
	view({ .02, 1.56, 2.92, .10, 1.26, 0, 35 }, 3.3, .3)
end)
-- カーキのシャツの人と、両腕を広げて
cut(132.92, "shibuya", function(t, s)
	local w = sin(t * BPS * PI) local function fly(g) return groove(stand { aL = { .46, .02 + .10 * w * g, .02, 0, -.45, -1.05, 1, .1 * w * g, .1, .1, 0, 1, .12, .2, .15 }, aR = { .46, .02 - .10 * w * g, .02, 0, -.45, -1.05, 1, -.1 * w * g, .1, .1, 0, 1, .12, .2, .15 }, p = { .10 * w * g, .86, 0 }, c = { 0, -2, 7 * w * g }, h = { 0, -4, 4 * w }, L = { .17, 0, 0 }, R = { -.17, 0, .04 }, Lt = { 26, 0 }, Rt = { 26, 0 }, k = { 20, 20 } }, t, 1.2) end
	act("c3", stop(-.72, .05, 5), fly(1), lip(t)) local k = stop(.78, 0, -4) local B = rig2(fly(-1)) act("khaki", k, B) prop("rose", k * B[3] * CF(V(.02, -.062, .165) * S))
	ride(stop(-3.0 + 2.2 * s, -1.35, 90), s * 6.5) rows(t, -3.0) sea(FIELD, t, 0, -8.5)
	flying({ { -.95, .74, 2.5, 1, 0 }, { .9, .70, 2.7, .9, .4 }, { .1, .66, 2.9, 1.1, .7 }, { 1.6, .85, 2.4, 1, .2 } }, t)
	view({ -.05, 1.70, 4.55, .02, 1.04, 0, 33 }, 4.5, .2)
end)
-- 地面すれすれ。人の列のあいだを自転車が来て、カメラを越える
cut(134.63, "shibuya", function(t, s)
	for i = 0, 23 do local g = i % 2 * 2 - 1 local z = 3.9 - (i // 2) * .72 waver({ KINDS[(i * 5) % #KINDS + 1], g * (.98 + .10 * (i // 2 % 2) + .02 * (i // 2)), z, -90 * g + 20, .5, i * .37, true }, t) end
	local u = s / 1.45 local z = -13 + 17.6 * u ^ 1.15 local y = 1.35 * smooth((z - .2) / 3.6) ride(stop(0, z, 0, y) * A(-.30 * smooth((z + 1.4) / 1.5), 0, 0), s * 22) sea(FIELD, t, 0, -17)
	view({ 0, .16, 4.55, 0, 1.02, 1.6, 50 }, 3.2, .08)
end)
-- 横から追う
cut(136.08, "shibuya", function(t, s)
	local x = -7 + 8.2 * s local k = smooth((s - .75) / .4) local w = sin(t * 16) * 12
	local p = stand { r = { 0, 18, 0 }, c = { -10 * k, 18 - 8 * k, 0 }, h = { -34 * k, -16, 0 }, aR = "aim", aL = "low" } p.aR = { lerp(.10, .34, k), lerp(-.05, .20, k), lerp(.50, .30, k), .6, -.7, -.2, lerp(.1, .4, k), lerp(0, 1, k), lerp(1, .2, k), -.6 + w * .02, .4, .5, .05, .3, .2 }
	ride(stop(x, 0, 90), s * 25, p, "laugh") for i = 0, 27 do local far = i % 2 waver({ KINDS[(i * 5) % #KINDS + 1], -11 + i * .82, -1.9 - far * .8, R:NextNumber(-3, 3), .5, i * .37, true }, t) end
	for i = 0, 15 do local g = -8.5 + i * 1.35 cloth(stop(g, 1.22 + .15 * sin(i * 7), 0), V(0, 1.02 + .18 * sin(i * 5), 0), t * 9 + i, 1.3) end sea(FIELD, t, -2, -6)
	view({ x + .16, 1.40, 2.75, x + .20, 1.33, 0, 29 }, 2.7, .5)
end)
-- 高めの引き。大勢が一斉におじぎ
local DEEP = keys { { 137.6, a = "idle", p = { 0, .92, 0 } }, { 138.25 }, { 138.6, p = { .04, .68, 0 }, L = { .30, 0, .02 }, R = { -.22, 0, 0 }, Lt = { 40, 0 }, Rt = { 36, 0 }, k = { 36, 34 }, c = { 0, 20, -8 }, r = { 0, 12, 0 }, a = { .10, -.36, .16, .5, -.2, -.8, 0, -.9, .4, 0, .3, .9, .4, .3, 0 } }, { 139.0 }, { 139.35, p = { 0, .92, 0 }, r = { 0, 0, 0 }, c = { 0, 0, 0 }, L = { .1, 0, .01 }, R = { -.1, 0, -.01 }, k = { 8, 8 }, a = "idle" }, { 140.1 } }
cut(137.71, "shibuya", function(t, s)
	local bow = smooth((t - 138.25) / .32) * (1 - smooth((t - 139.05) / .32)) act("c3", stop(-.52, 0, 2), DEEP(t), "glum") act("khaki", stop(.52, .02, -2), DEEP(t - .04)) prop("rose", stop(.52, .02, -2) * rig2(DEEP(t - .04))[3] * CF(V(.02, -.062, .165) * S))
	rows(t, -1.75, bow) for i = 0, 25 do waver({ KINDS[(i * 5) % #KINDS + 1], (i % 13 - 6) * 1.0 + .3 * sin(i * 9), -4.3 - (i // 13) * .85, 0, .5, i * .37, true }, t, bow) end sea(FIELD, t, 0, -8.2, .62 * bow)
	view({ .03, 3.15, 6.3 - .1 * s, .02, .98, -.3, 34 }, 6.4, .04)
end)
cut(140.04, "shibuya", function(t, s)
	act("c2", stop(-.02, 0, 6), groove(stand { a = { .44, .10 + .04 * sin(t * 9), .06, 0, -.45, -1.05, 1, .1, .2, .1, 0, 1, .15, .2, .15 }, c = { 4 * sin(t * 7), -6, 5 * sin(t * 7) }, h = { 0, -2, 0 }, p = { 0, .88, 0 } }, t, 1.2), "laugh") act("c3", stop(1.10 - .25 * s, -.2, -40), stand { a = "low" }) sea(FIELD, t, 0, -10)
	view({ .10, 1.22, 1.62, .07, 1.53, 0, 34 }, 1.5, .4)
end)
-- えんじの手の上で、青が逆立ち
local BASEMAN = keys { { 140.7, p = { 0, .56, 0 }, L = { .40, 0, 0 }, R = { -.40, 0, 0 }, Lt = { 58, 0 }, Rt = { 58, 0 }, k = { 58, 58 }, a = "pray", c = { 0, 2, 0 } }, { 141.35, p = { 0, .50, 0 } }, { 141.75, wL = { .055, 1.63, .10, 1 }, wR = { -.055, 1.63, .10, 1 }, a = { -.1, .5, .1, 1, -.2, .2, -.2, .95, 0, 0, 0, -1, .35, .4, 0 }, h = { 0, -10, 0 } }, { 142.1, p = { 0, .55, 0 } }, { 143.3 } }
ARM.palm = { 0, .5, 0, .6, 0, -.6, 0, 0, -1, -1, 0, 0, .35, .3, 0 }
local LEAP = keys { { 140.7, a = "idle", p = { 0, .92, 0 } }, { 141.2, p = { 0, .74, 0 }, c = { 0, 22, 0 }, r = { 0, 12, 0 }, a = "low" }, { 141.5, p = { 0, 1.55, 0 }, r = { 0, 60, 0 }, a = "up", L = { .12, .75, -.35 }, R = { -.12, .85, -.45 } }, { 141.72, p = { 0, 2.35, 0 }, r = { 180, 150, 0 }, c = { 0, -4, 0 }, L = { .16, 2.60, .55 }, R = { -.16, 2.55, .20 }, a = "palm" }, { 141.98, p = { 0, 2.70, 0 }, r = { 180, 180, 0 }, c = { 0, -8, 4 }, h = { 0, -22, 0 }, aR = "palm", aL = { .20, .02, .10, .8, .3, -.4, -.7, -.5, .3, 0, .6, .8, .5, .3, 0 }, L = { .66, 3.18, .20 }, R = { -.46, 3.38, -.16 }, k = { 24, 24 } }, { 142.5, L = { .60, 3.28, .10 }, R = { -.60, 3.18, -.06 } }, { 142.95, L = { .66, 3.16, .24 }, R = { -.44, 3.40, -.2 } }, { 143.3 } }
cut(140.75, "shibuya", function(t, s)
	act("c2", stop(0, 0, 0), BASEMAN(t), "half") local j = LEAP(t) local go = smooth((t - 140.8) / 1.05) if t > 141.8 then j.wR = { -.02, 1.70 + (BASEMAN(t).p[2] - .5), .12, 1 } j.r[3] = 3 * sin(t * 6) end
	act("c3", stop(lerp(-1.75, 0, go), lerp(-.25, 0, go), 60 * (1 - smooth((t - 141.3) / .4))), j, t > 142 and "wide" or "shut")
	rows(t, -2.4) sea(FIELD, t, 0, -8) for i = 0, 7 do waver({ KINDS[(i * 5) % #KINDS + 1], (i - 3.5) * .92 + .15 * sin(i * 9), 2.55 + .3 * (i % 2), 180, .5, i * .37, true, -.78 }, t) end
	flying({ { -1.6, .98, 3.2, 1, 0 }, { 1.5, .92, 3.1, .9, .4 } }, t)
	view({ .04, 1.52, 5.5 - .12 * s, .02, 1.93, 0, 34 }, 5.5, .15)
end)
