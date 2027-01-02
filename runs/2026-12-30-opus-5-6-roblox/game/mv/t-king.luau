-- ───── 銀行・石の街・トカゲの部屋・墓穴・王の間: 143.17〜167.54 秒 ─────
MOOD.bank = { Lighting = { ClockTime = 13, GeographicLatitude = 58, Brightness = 2.3, ExposureCompensation = .22, Ambient = rgb(106, 108, 114), OutdoorAmbient = rgb(140, 146, 158), ColorShift_Top = rgb(255, 248, 236), EnvironmentDiffuseScale = .1, EnvironmentSpecularScale = .5 },
	Atmosphere = { Density = .12, Offset = .1, Color = rgb(180, 206, 236), Decay = rgb(160, 190, 224), Glare = 0, Haze = .6 }, ColorCorrectionEffect = { Contrast = .12, Saturation = .12, Brightness = 0, TintColor = rgb(255, 254, 250) }, BloomEffect = { Intensity = .2, Size = 24, Threshold = 1.8 } }
MOOD.jeru = { Lighting = { ClockTime = 9.7, GeographicLatitude = 52, Brightness = 1.9, ExposureCompensation = .20, Ambient = rgb(118, 114, 106), OutdoorAmbient = rgb(150, 146, 138), ColorShift_Top = rgb(255, 238, 208), EnvironmentDiffuseScale = .1, EnvironmentSpecularScale = .2 },
	Atmosphere = { Density = .20, Offset = .1, Color = rgb(226, 220, 208), Decay = rgb(214, 204, 188), Glare = 0, Haze = 1.6 }, ColorCorrectionEffect = { Contrast = .12, Saturation = .06, Brightness = 0, TintColor = rgb(255, 251, 243) }, BloomEffect = { Intensity = .2, Size = 24, Threshold = 1.8 } }
MOOD.toko, MOOD.cave, MOOD.throne = indoors(-.10, rgb(112, 112, 112), rgb(254, 254, 252), .12, .06), indoors(.30, rgb(92, 85, 78), rgb(250, 248, 246), .18, -.06), indoors(-.18, rgb(108, 102, 92), rgb(255, 249, 236), .14, .02)

-- 3人がそろって、空を指す
local LOOKUP = keys { { 143.1, a = "idle", h = { 0, -14, 0 }, c = { 0, -2, 0 } }, { 143.65 }, { 143.95, aR = { -.03, .47, .20, 1, .1, .1, .12, .90, .30, -1, 0, 0, .55, .1, 0 }, h = { 8, -26, 0 }, c = { -8, -8, -5 } }, { 147.4 } }
local TRIO = { { "c3", -.78, 0, 6, 0 }, { "glass", -.02, .05, 0, .04 }, { "redT", .74, .02, -5, .02 } }
cut(143.17, "bank", function(t, s)
	for _, q in TRIO do act(q[1], stop(q[2], q[3], q[4]), LOOKUP(t - q[5]), q[1] ~= "c3" and "calm" or nil) end
	for i, q in { { "mobA", -1.45, -2.6 }, { "mobC", .38, -3.0 }, { "mobB", -.4, -3.6 }, { "mobD", 1.5, -3.2 } } do mob(q[1], stop(q[2], q[3], i * 7 - 14), rig2(stand { a = "aim", h = { 0, -8, 0 } })) end
	view({ .02 - .05 * s, 1.24, 2.55, .02, 1.66 + .04 * smooth((s - .5) / .4), 0, 37 }, 2.5, .25)
end)
local FANS = {} do local r = Random.new(8) for i = 0, 15 do FANS[i + 1] = { KINDS[i % #KINDS + 1], 1.7 + (i % 6) * .72 + r:NextNumber(-.15, .15), 1.4 - (i // 6) * 1.5 - (i % 6) * .16 + r:NextNumber(-.2, .2), -112 + r:NextNumber(-10, 10), i % 3 } end end
cut(144.83, "bank", function(t, s)
	for _, q in TRIO do act(q[1], stop(q[2] * .72 - .12, q[3] - .9, q[4] - 40), LOOKUP(147)) end local arms = { "sky", "aim", "sky" }
	for i, q in FANS do mob(q[1], stop(q[2], q[3], q[4]), rig2(stand { aR = arms[q[5] + 1], aL = q[5] == 1 and "aim" or "idle", h = { 0, -16, 0 }, c = { 0, -4, 2 * sin(t * 4 + i) } })) end
	for i, q in { { "mobB", -4.3, 1.2, 70, "aim" }, { "mobA", -5.2, .2, 80, "sky" }, { "mobC", -3.9, -1.2, 60, "aim" } } do mob(q[1], stop(q[2], q[3], q[4]), rig2(stand { a = q[5], h = { 0, -16, 0 } })) end
	view({ .75 - .08 * s, 1.30, 4.3 + .12 * s, .10, 2.42, -1.2, 55 }, 5, .04)
end)

-- 石の街。両わきの人の列のあいだを、王が奥へ歩く
local WAY = {} do local r = Random.new(12) for i = 0, 57 do local g, k = i % 2 * 2 - 1, i // 4 local far = (i // 2) % 2 WAY[i + 1] = { KINDS[r:NextInteger(1, #KINDS)], g * (3.42 + far * .72 + r:NextNumber(-.08, .08)), 3.7 - k * .92 + far * .4 + r:NextNumber(-.12, .12), -g * 90 + g * 22 + r:NextNumber(-12, 12), .5 * r:NextNumber(.9, 1.1), r:NextNumber(), i % 5 ~= 4 } end end
local WAIT = stand { aR = { .06, .48, .10, 1, 0, .3, 0, 1, 0, -.9, 0, .4, .3, .2, .1 }, h = { 0, -4, 0 } }
local function hail(t, k) return groove(stand { aR = { .08 + .10 * sin(t * 6 + k), .46, .12, 1, 0, .3, .1 * sin(t * 6 + k), 1, 0, -.9, 0, .4, .9, .2, 0 }, c = { 0, -3, 4 * sin(t * 3 + k) }, h = { 0, -5, 0 } }, t, .5) end
cut(147.29, "jeru", function(t, s)
	for _, q in WAY do waver(q, t) end for i, q in { { "c1", -2.35, 6 }, { "c2", -1.45, 4 }, { "c4", .95, -4 }, { "c5", 1.75, -6 } } do local cf = stop(q[2], -7.4, q[3]) act(q[1], cf, i % 2 == 0 and hail(t, i) or stand { a = "low" }, "laugh") end prop("pal", stop(-.45, -7.3, 0))
	if not s then return end   -- 歩くときは秒を渡さずに呼んで、通りの人だけを出す。王は walk.luau が歩かせる
	king(stop(.0, .2 - .55 * s, 180), walk(stand { a = "idle", h = { 0, 4, 0 } }, s * .95, .30))
	view({ .02, 1.78, 5.3 - .25 * s, 0, 1.62, -6, 41 }, 6.5, .02)
end)
-- 手を振る仲間の前を、王が横切る。カメラは -x を向く
local BACKROW = {} do local r = Random.new(31) for i = 0, 25 do BACKROW[i + 1] = { KINDS[r:NextInteger(1, #KINDS)], -3.55 - (i // 9) * .62 + r:NextNumber(-.08, .08), .2 - (i % 9) * .82 - (i // 9 % 2) * .4 + r:NextNumber(-.1, .1), 90 + r:NextNumber(-12, 12), .5 * r:NextNumber(.9, 1.1), r:NextNumber(), i % 5 ~= 4 } end end
local function parade(from, list, pal, zEye) return function(t, s)
	for _, q in BACKROW do waver(q, t) end for i, q in list do local cf = stop(q[2], q[3], 90 + q[4]) local s1 = q[5] and hail(t, i) or stand { aR = "guard", c = { 0, 0, 3 * sin(t * 5) } } act(q[1], cf, s1, "laugh") if q[5] then cloth(cf, rig2(s1)[12].Position / S + V(0, .06, .02), t * 8 + i, 1.3) end end
	if pal then prop("pal", stop(-2.55, zEye + pal, 90 + 6 * sin(t * 4))) end
	local z = zEye + 1.65 - (s - .55) * 2.6 if s > .3 then king(stop(-1.15, z, 180), walk(stand { a = "idle" }, s * 1.6, .30)) end
	view({ .35, 1.52, zEye, -2.6, 1.34, zEye, 38 }, 2.9, .22, true)
end end
cut(149.04, "jeru", parade(149.04, { { "c1", -2.55, -3.05, 4, true }, { "c2", -2.62, -3.95, 0, true }, { "c4", -2.50, -4.85, -4, false } }, nil, -3.95))
cut(150.54, "jeru", function(t, s) parade(150.54, { { "c5", -2.60, -2.85, 6, true }, { "purple", -2.55, -4.85, -6, true } }, .02, -3.85)(t, s * .82) end)

-- トカゲを、うしろから抱く
local HUG = stand { p = { -.17, .90, -.02 }, r = { 0, 18, 0 }, c = { 8, 26, 8 }, h = { 10, 4, -12 }, L = { .56, 0, .16 }, R = { -.60, 0, .16 }, Lt = { 30, 0 }, Rt = { 30, 0 }, k = { 42, 42 }, aL = { -.22, -.14, .34, .9, -.4, .2, -.95, 0, .2, 0, .4, -.9, .35, .3, .1 }, aR = { -.20, -.04, .36, .9, -.4, .2, -.95, 0, .2, 0, .4, -.9, .35, .3, .1 } }
local function lizard(t) return stand { p = { .02 * sin(t * 3), .54, 0 }, L = { .15, 0, .10 }, R = { -.15, 0, .10 }, Lt = { 18, 0 }, Rt = { 18, 0 }, k = { 16, 16 }, c = { 0, 4, 3 * sin(t * 3) }, h = { 4 * sin(t * 2), -6, 6 }, a = { -.06, -.22, .20, .5, -.4, -.7, -.3, -.4, .8, .2, .8, .3, .3, .4, .2 } } end
local STRUM = keys { { 0, a = { -.10, -.24, .30, .6, -.7, -.3, -.6, .2, .6, .1, .8, -.2, .6, .4, 0 } }, { 1 } }
local function trio(t)
	local w = sin(t * BPS * 2 * PI) act("aloha", stop(.92, -.95, -10), groove(stand { aL = { .20, .02, .30, .7, -.7, -.3, -.3, .7, .6, .4, .6, -.4, .7, .4, 0 }, aR = { -.08, -.26 + .04 * w, .28, .7, -.6, -.4, -.6, -.1, .7, .2, .8, .2, .55, .4, 0 }, c = { 6, -2, 3 * sin(t * BPS * PI) } }, t, .8), "laugh")
	for i, q in { { "cap", 1.66, -.85, -14 }, { "stripe", 2.30, -.55, -26 } } do local k, a = .5 + .5 * cos(t * BPS * 2 * PI + i), {} for n = 1, 15 do a[n] = lerp(ARM.clapA[n], ARM.clapB[n], k) end a[2] += .06 act(q[1], stop(q[2], q[3], q[4]), groove(stand { a = a }, t, .7), "laugh") end
end
cut(152.83, "toko", function(t, s)
	prop "flapL" prop "flapR" trio(t) local sq = .015 * sin(t * 9) local h, a = stand(HUG), stop(-.06, -.40, 8) h.p[2] += sq h.c[3] += 3 * sin(t * 4) h.wL = near(a, V(-.10, .95 + sq, .40)) h.wR = near(a, V(.12, 1.04 + sq, .42)) act("c3", a, h, "shut") act("lizard", stop(.06, .10, 4), lizard(t), "laugh")
	view({ .34 + .04 * s, 1.30, 3.55 - .05 * s, .42 + .05 * s, 1.02, 0, 36 }, 3.5, .04)
end)
cut(155.92, "jeru", function(t, s)
	local z = 1 act("knit", stop(.22, 29.15, -4), stand { h = { -26 + 52 * smooth(s / 1.5), 0, 0 }, c = { -4 + 8 * smooth(s / 1.5), 2, 0 } })
	king(stop(-1.04 + 1.38 * s, 30.35, 90), walk(stand { a = "idle", h = { 0, 2, 0 } }, s * 1.5, .30))
	view({ .02, 1.52, 31.35, .06, 1.44, 29.1, 36 }, 2.2, .1, true)
end)
cut(157.71, "jeru", function(t, s)
	for i, q in { { "mask1", -1.22, 8, 0 }, { "mask2", -.36, 10, 0 }, { "mask3", .48, 4, 0 }, { "mask4", 1.26, -4, 0 } } do local kx = -1.0 + 1.0 * s act(q[1], stop(q[2], 29.1 + .04 * (i % 2), q[3]), stand { h = { clamp((kx - q[2]) * 24, -30, 30), 0, 0 } }) end
	king(stop(-.62 + 1.02 * s, 30.2, 90), walk(stand { a = "idle", h = { 0, 2, 0 } }, s * 1.3, .30)) view({ .02, 1.50, 31.75, .04, 1.36, 29.1, 36 }, 2.6, .06, true)
end)
-- 床がひらいて、落ちる
cut(160.04, "toko", function(t, s)
	local open = smooth((s - .22) / .14) local fall = math.max(0, s - .30) trio(t) for g, n in { [1] = "flapR", [-1] = "flapL" } do prop(n, CF(V(g * .94, 0, 0) * S) * A(0, 0, g * 1.45 * open) * CF(V(-g * .94, 0, 0) * S)) end
	local h = stand(HUG) if fall > 0 then for i, v in ARM.up do h.aL[i] = lerp(h.aL[i], v, smooth(fall / .1)) h.aR[i] = lerp(h.aR[i], v, smooth(fall / .1)) end h.L[2], h.R[2] = .03, .03 h.L[1], h.R[1] = lerp(.56, .16, smooth(fall / .12)), lerp(-.60, -.16, smooth(fall / .12)) else h.wL, h.wR = near(stop(0, -.40), V(-.10, .95, .66)), near(stop(0, -.40), V(.12, 1.04, .68)) end
	act("c3", stop(0, -.40, 0, -4.9 * fall * fall * 1.6 - fall * 1.2), h) act("lizard", stop(.0, .42, 0), lizard(t), "laugh") view({ .02, .50, 2.35, .0, .34, 0, 34 }, 2.0, .1)
end)

-- 墓穴。ひつぎの中へ落ちて、ふたが閉まる
local function lid(a) prop("lid", CF(V(-.40, .485, 0) * S) * A(0, 0, a * D)) end
local DROP = keys { { 160.7, a = "up", p = { 0, .95, 0 }, r = { 0, 0, 0 }, L = { .10, .05, 0 }, R = { -.10, .05, 0 } }, { 161.0 }, { 161.16, r = { 0, -78, 0 }, c = { 0, 14, 0 }, p = { 0, .30, -.10 }, h = { 0, 20, 0 }, L = { .12, .42, .62 }, R = { -.16, .50, .55 }, k = { 20, 20 }, a = { .05, .30, .34, .8, 0, -.4, -.3, .8, .4, -.4, .4, .2, .3, .2, .2 } }, { 161.45, p = { 0, .24, -.12 }, r = { 0, -86, 0 }, c = { 0, 4, 0 }, h = { 0, 6, 0 }, L = { .16, .52, .58 }, R = { -.12, .30, .66 }, a = { -.10, .26, .22, .8, .1, -.4, -.5, .8, .2, -.4, .2, .6, .3, .2, .2 } }, { 161.85, L = { .10, .12, .72 }, R = { -.10, .14, .70 }, a = { .02, -.40, .16, .6, 0, -.6, 0, -1, .1, 0, .2, .9, .3, .2, 0 } }, { 162.3 } }
local function coffinPose(s) return CF(V(0, 0, .02) * S) end
cut(160.71, "cave", function(t, s)
	prop "hole" prop "shaft" prop "beamlight" prop "warmlight" lid(112 - 14 * smooth((s - 1.1) / .4)) local y = math.max(0, 2.4 - 26 * s * s) act("c3", stop(0, .08, 0, y), DROP(t), s > .4 and s < .9 and "shout" or "glum")
	view({ .42, 3.05 - .12 * s, 1.75, .02, .15, -.02, 38 }, 3.2, .1)
end)
cut(162.21, "cave", function(t, s)
	prop "hole" prop "shaft" prop "beamlight" lid(100 * (1 - smooth((s + .12) / .32)) - 2 * math.exp(-((s - .26) / .05) ^ 2)) if s < .16 then act("c3", stop(0, .08, 0), DROP(162.3), "glum") end
	view({ 2.35 - .10 * s, 1.50, 3.55, .10, .55, -.35, 46 }, 4, .06)
end)

-- 王の間
local BACKS = {} do local r = Random.new(44) for i = 0, 13 do local g = i % 2 * 2 - 1 BACKS[i + 1] = { KINDS[(i * 4) % #KINDS + 1], g * (1.35 + (i // 2) * .30 + r:NextNumber(-.06, .06)), 3.9 - (i // 2) * .98 + r:NextNumber(-.1, .1), 180 + g * 12, .5 * r:NextNumber(.9, 1.1), r:NextNumber(), true } end for i = 0, 9 do local g = i % 2 * 2 - 1 BACKS[#BACKS + 1] = { KINDS[(i * 4 + 2) % #KINDS + 1], g * (3.1 + (i // 2) * .42), 3.0 - (i // 2) * .95, 180 + g * 16, .5, r:NextNumber(), i % 3 ~= 0 } end end
local SEAT = stand { p = { 0, .59, 0 }, r = { 0, -3, 0 }, c = { 0, 0, 0 }, L = { .17, 0, .38 }, R = { -.17, 0, .38 }, Lt = { 12, 0 }, Rt = { 12, 0 }, k = { 12, 12 }, aL = { .20, -.30, .24, .6, -.3, -.7, .05, -.1, 1, -.3, .8, 0, .35, .4, .05 }, aR = { .20, -.30, .24, .6, -.3, -.7, .05, -.1, 1, -.3, .8, 0, .35, .4, .05 } }
-- 手をひじ掛けに置く。腕の長さがちがう人形でも、手は同じ所に来る
do local C = rig2(SEAT)[2] for g, n in { [1] = "wL", [-1] = "wR" } do local p = C * (V(g * .39, -.30, .24) * S) / S SEAT[n] = { p.X, p.Y, p.Z, 1, 1 } end end
local CHAIR = V(0, .85, -7.10)
local function enthroned(s) local cf = CF(CHAIR * S) king(cf, s or SEAT) prop("lap", cf * CF(V(0, .55, -.02) * S)) end
local LINE = { { "c1", -1.08 }, { "c2", -.38 }, { "c4", .40 }, { "c5", 1.10 } }
local function fires(f) each("fire", function(i) local p = f((i - 1) % 5 + 1) return p and CF(p * S) * A(i + p.Z * 2, i * 2, 0) end) each("ember", function(i) local p = f(i) return p and CF(p * S) end) end
local OFFER = { .12, .02, .26, .5, -.8, -.4, -.05, .45, .8, .7, .6, -.3, .15, .4, .1 }
cut(162.96, "throne", function(t, s)
	for _, q in BACKS do waver(q, t) end for i, q in LINE do act(q[1], stop(q[2], -2.7, 0), stand { aR = OFFER, aL = "low", c = { 0, 0, 2 * sin(t * 4 + i) } }, "laugh") end prop("pal", stop(-1.85, -2.6, 8))
	fires(function(i) local q = LINE[i] if q then return V(q[2] - .30, 1.56, -2.36) end return V(-2.25, 1.42, -2.5) end)
	local sit = smooth((s - .55) / .5) if sit < 1 then local b = blend(CF(V(0, .85, -6.2) * S) * A(0, (180 - 160 * smooth((s - .3) / .5)) * D, 0), rig2(stand { a = "idle" }), CF(CHAIR * S), rig2(SEAT), sit) b.wL, b.wR = { 0, 0, 0, sit, 1 }, { 0, 0, 0, sit, 1 } king(CF(), b) else enthroned() end
	view({ .02, 1.55, 5.1 - .2 * s, 0, 1.72, -4, 40 }, 7.6, .04)
end)
-- 横から。炎の玉を玉座へ投げる
cut(164.79, "throne", function(t, s)
	local throw = smooth((s - .22) / .22) for i, n in { "c5", "c4", "c2", "c1" } do local arm = {} for k = 1, 15 do arm[k] = lerp(OFFER[k], ({ .02, .10, .50, .5, -.6, -.4, 0, .5, .9, .4, .8, 0, .05, .3, .2 })[k], throw) end arm[2] -= .22 * math.exp(-((s - .16) / .1) ^ 2) act(n, stop(-.55 + i * .32, 1.55 - i * .44, 186), stand { a = arm, c = { 0, 6 - 10 * throw, 0 }, h = { 0, -4 * throw, 0 }, p = { 0, .92, 0 } }, "laugh") end prop("pal", stop(.1, -1.0, 180))
	fires(function(i) local z0, x0 = 1.0 - i * .40, -.55 + i * .30 local u = (s - .34 - i * .035) / .92 if u <= 0 then return V(x0, 1.42 + .1 * u, z0) end local far = -4.4 - i * .42 local floorY = .115 + clamp(floor((-z0 * 0 - far - 3.5) / .44 + 1), 0, 5) * .17
		if u < 1 then return V(lerp(x0, .1 * i - .3, u), lerp(1.45, floorY, u) + 8.2 * u * (1 - u), lerp(z0, far, u)) end local w = u - 1 return V(.1 * i - .3, floorY + math.abs(sin(w * 14)) * .28 * math.exp(-w * 5), far - w * .5) end)
	enthroned() view({ 6.2, 1.50, -1.55, -2.2, 1.98, -3.25, 47 }, 6.5, .02)
end)
cut(166.33, "throne", function(t, s) enthroned(stand({ h = { 0, 1 + .6 * sin(t * 2), 0 } }, SEAT)) view({ .0, 2.13, -4.98 - .20 * s, 0, 2.06, -7.1, 34 }, 2.05, .06) end)
