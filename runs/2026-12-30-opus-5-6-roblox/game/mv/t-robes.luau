-- ───── 暗い部屋（87.29〜94.54、100〜102.25）と、踊り場（167.54〜174.46） ─────
MOOD.room = { Lighting = { ClockTime = 0, GeographicLatitude = 40, Brightness = 0, ExposureCompensation = .45, Ambient = rgb(104, 97, 90), OutdoorAmbient = rgb(104, 97, 90), ColorShift_Top = rgb(255, 240, 220), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .15 },
	Atmosphere = { Density = 0, Offset = 0, Color = rgb(120, 116, 110), Decay = rgb(100, 96, 90), Glare = 0, Haze = 0 }, ColorCorrectionEffect = { Contrast = .16, Saturation = .02, Brightness = 0, TintColor = rgb(255, 246, 234) }, BloomEffect = { Intensity = .4, Size = 22, Threshold = 1.4 } }
MOOD.club = { Lighting = { ClockTime = 0, GeographicLatitude = 40, Brightness = 0, ExposureCompensation = .30, Ambient = rgb(86, 92, 108), OutdoorAmbient = rgb(86, 92, 108), ColorShift_Top = rgb(255, 240, 255), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .2 },
	Atmosphere = MOOD.room.Atmosphere, ColorCorrectionEffect = { Contrast = .18, Saturation = .12, Brightness = 0, TintColor = rgb(238, 242, 255) }, BloomEffect = { Intensity = .7, Size = 26, Threshold = 1.1 } }
local RAP4 = keys { { 87.2, aR = { -.02, -.06, .50, .5, -.85, 0, -.1, .2, .95, -.4, .9, 0, .45, .3, .1 }, c = { 6, 10, 0 } }, { 87.75, aR = "low" }, { 88.3, aL = { .10, -.12, .46, .5, -.85, 0, .1, .3, .9, -.2, .9, 0, .35, .3, .1 }, c = { -8, 8, 4 } }, { 88.9, aL = "low", c = { 6, 12, -4 } }, { 89.5, aR = "fist", c = { 0, 16, 0 }, h = { 0, -6, 6 } }, { 90.1, h = { 0, -10, -6 }, c = { -6, 20, 0 } }, { 90.7, a = "low", h = { 0, 0, 0 }, c = { 0, 8, 0 } }, { 91.4 } }
local RAP5 = keys { { 91.2, aR = { .10, -.02, .44, .5, -.85, 0, .05, .95, .28, -1, 0, .1, .55, .1, 0 }, c = { 4, 6, 0 } }, { 92.35 }, { 92.8, aR = "low", c = { -6, 6, 5 } }, { 93.4, aL = "guard", c = { 6, 4, -5 } }, { 93.9, aL = "low" }, { 94.3, h = { 0, -12, 0 }, c = { 0, 2, 0 } }, { 94.6 } }
local near4 = rail { { 87.2, .56 }, { 87.9, .62 }, { 88.7, .52 }, { 89.4, .58 }, { 90.0, .40 }, { 90.6, .50 }, { 91.4, .60 } }
local far5 = rail { { 91.2, .72 }, { 92.3, .66 }, { 93.2, 1.12 }, { 93.7, 1.02 }, { 94.3, .56 }, { 94.6, .54 } }
cut(87.29, "room", function(t)
	local turn = 90 * smooth((t - 90.95) / .5) local sx, sy = shake(t, .022)
	if t < 91.35 then act("r4", stop(0, 0, 0), groove(RAP4(t), t, .6), t > 89.8 and t < 90.35 and "grit" or rap(t)) end
	local ex, ez = 0, .15 + near4(math.min(t, 91.1))[1]
	if t > 91.05 then act("r5", stop(ex + .15 + far5(t)[1], ez, -90), groove(RAP5(t), t, .6), rap(t)) end
	local a = turn * D view({ ex + sx, 1.60 + sy, ez, ex + sx + sin(a), 1.585 + sy, ez - cos(a), 55 }, .6, .3)
end)
local MASS = {} do local r = Random.new(33) for k = 0, 23 do MASS[k + 1] = { k % 2 == 0 and "robeA" or "robeB", -3.3 + (k % 8) * .94 + r:NextNumber(-.2, .2), -.95 - (k // 8) * .75 + r:NextNumber(-.15, .15), r:NextNumber(-10, 10), PUMP, .5, r:NextNumber(0, .16) } end end
local FOUR = { { "r2", -1.16, 0, 8 }, { "r1", -.40, -.12, 3 }, { "r4", .38, -.05, -3 }, { "r5", 1.14, .05, -8 } }
local function punch(t, lag, arm) local w = .5 + .5 * cos((t * BPS / 2 - lag) * 2 * PI) w = w ^ .7 return { .10 - .05 * w, .20 + .30 * w, .18 - .08 * w, 1, -.3 * (1 - w), .1, 0, 1, 0, -1, 0, .1, 1, .2, 0 }, w end
cut(100.0, "room", function(t, s)
	for i, q in FOUR do local arm, w = punch(t, i * .035) act(q[1], stop(q[2], q[3], q[4]), stand { aR = arm, aL = "idle", p = { 0, .90 + .03 * w, 0 }, c = { 10, 4 - 4 * w, 3 }, h = { 0, -4, 0 } }, rap(t + i * .02)) end
	gang(MASS, t) flash = 1.1 * math.exp(-((t - 100.7) / .07) ^ 2)
	view({ -.35 + .22 * s, 1.30, 3.25 - .42 * s, -.05 + .10 * s, 1.40, 0, 46 }, 2.8, .12)
end)

-- 踊り場
local function mirror(t)
	prop("ball", stop(0, .4, t * 40, 2.38)) prop "club" local tone = ({ hex "4fc3d6", hex "d653b0", hex "5a86e0", hex "e0a04a" })[floor(t * BPS / 2) % 4 + 1]   -- 2拍ごとに、光の色を変える
	for _, q in ipairs(props["room.club"]) do q[1]:FindFirstChildOfClass("PointLight").Color = tone:Lerp(WHITE, .72) end
	each("rays", function(i, q) q.Color = i % 3 == 0 and hex "e8f0f8" or tone local a, e = i * 2.4 + t * .5, .25 + (i % 6) * .16 local d = V(sin(a) * cos(e), -sin(e), cos(a) * cos(e)) return CFrame.lookAt((V(0, 2.38, .4) + d * 1.5) * S, (V(0, 2.38, .4) + d * 3) * S) end)
	each("dots", function(i) local e, a = math.acos(1 - 2 * (i - .5) / 130), i * 2.39996 + t * .55 local d, o = V(sin(e) * sin(a), cos(e), sin(e) * cos(a)), V(0, 2.38, .4) local best, n = 99, nil
		for _, q in { { d.X, d.X > 0 and 4.58 or 4.58, Vector3.xAxis }, { d.Y, d.Y > 0 and .50 or 2.37, Vector3.yAxis }, { d.Z, d.Z > 0 and 4.18 or 4.58, Vector3.zAxis } } do local k = q[2] / math.max(1e-6, math.abs(q[1])) if k < best then best, n = k, q[3] * -math.sign(q[1]) end end
		local p = o + d * best return CFrame.lookAt(p * S, (p + n) * S, math.abs(n.Y) > .5 and Vector3.zAxis or Vector3.yAxis) end)
end
local function floorshow(name, at, look, f) return { name, at, look, f } end
-- 黒い服の人。先の9人は奥、あとの8人は手前（引きのときだけ）
local PARTY, FRONT = {}, {} do local r = Random.new(9) for k = 0, 8 do local x = -3.5 + k * .875 PARTY[k + 1] = { "samue", x + r:NextNumber(-.15, .15), -3.0 + .5 * math.abs(x / 3.5) + (k % 2) * .5, -x * 6 + r:NextNumber(-20, 20), k % 3 == 0 and CHEER or k % 3 == 1 and PUMP or SQUAT, .5, r:NextNumber() } end
	for k = 0, 7 do local a = (k - 3.5) / 3.5 * 1.25 FRONT[k + 1] = { "samue", sin(a) * 2.9 + r:NextNumber(-.1, .1), -.9 + cos(a) * 1.9 + r:NextNumber(-.1, .1), math.deg(a) + 180 + r:NextNumber(-15, 15), SQUAT, .5, r:NextNumber() } end end
cut(167.54, "room", function(t, s)
	mirror(t) gang(PARTY, t) gang(FRONT, t)
	for i, q in FOUR do act(q[1], stop(q[2] * .92, q[3] - 1.5, q[4]), groove(stand { aR = i % 2 == 0 and "fist" or "open", aL = i % 2 == 0 and "low" or "fist", c = { 14 * sin(t * BPS * PI + i), 4, 0 } }, t, 1.4), rap(t + i * .03)) end
	view({ .3 - .2 * s, 2.02, 4.1 - .2 * s, 0, 1.32, -1.5, 46 }, 5, .1)
end, "club")
for i, q in { { 168.54, "r2", "aim", 16 }, { 169.33, "r1", "open", -14 }, { 170.1, "r4", "fist", 10 }, { 171.2, "r5", "fist", -12 } } do cut(q[1], "room", function(t, s)
	mirror(t) gang(PARTY, t) local both = q[2] == "r4"
	act(q[2], stop(0, .35, 0), groove(stand { aR = q[3], aL = both and "fist" or "low", c = { q[4] * cos(s * 5), 8, 4 }, h = { 0, -2, 0 } }, t, 1.3), rap(t))
	view({ .12 * (i % 2 * 2 - 1) + .06 * s, 1.58, 1.55 - .12 * s, 0, 1.50, .35, 44 }, 1.2, .25)
end, "club") end
cut(171.75, "room", function(t, s)
	mirror(t) gang(PARTY, t)
	-- 走り寄って、抱きついて、持ち上がる
	local k, lift = smooth(s / .22), smooth((s - .14) / .2) local w = 4 * sin(t * BPS * PI)
	local low, high = { -.16, -.10, .36, .9, -.4, .1, -.9, .2, .3, 0, .7, -.7, .3, .3, .1 }, { -.18, .10, .36, .9, -.2, .1, -.9, .1, .3, 0, .7, -.7, .3, .3, .1 }
	mob("samue", stop(lerp(-.52, -.17, k), .5, 82), rig2(stand { a = low, c = { 0, 6, w }, h = { -20 * k, -6 * lift, 0 }, p = { 0, .90, 0 }, L = { .14, 0, .10 }, R = { -.14, 0, -.10 } }))
	mob("samue", stop(lerp(.56, .19, k), .5, -82, .24 * lift), rig2(stand { a = high, c = { 0, 8, w }, h = { 24 * k, 8, 0 }, p = { 0, .90, 0 }, L = { .15, .05 + .22 * lift, -.12 * lift + .05 }, R = { -.15, .05 + .22 * lift, -.12 * lift + .05 }, k = { 20, 20 } }))
	view({ .15 + .1 * s, 1.52, 2.05, 0, 1.36, .5, 42 }, 1.5, .2)
end, "club")
cut(172.54, "room", function(t, s) mirror(t) view({ .25, 1.35, 1.35, 0, 2.30, 0, 44 }, 1.5, .1) end, "club")
cut(172.96, "room", function(t, s)
	mirror(t) gang(PARTY, t) local u = clamp((s - .12) / .62, 0, 1) local up = 4 * u * (1 - u) local open = smooth(u * 3)
	for i, q in FOUR do act(q[1], stop(q[2] * 1.05, q[3] - .8, q[4]), stand { p = { 0, .84 + .10 * open + .34 * up, 0 }, aR = between("fist", "punch", open), aL = between("guard", "wide", open), L = { .12 + .07 * open, .38 * up, 0 }, R = { -.12 - .07 * open, .38 * up, 0 }, Lt = { 30, 0 }, Rt = { 30, 0 }, k = { 24, 24 }, c = { 0, -4, 0 } }, "laugh") end
	view({ .1, .95, 3.0, 0, 1.36, -.8, 47 }, 3.6, .1)
end, "club")

-- ───── 大理石の聖堂: 94.54〜100 ─────
MOOD.chapel = { Lighting = { ClockTime = 0, GeographicLatitude = 40, Brightness = 0, ExposureCompensation = .25, Ambient = rgb(84, 80, 76), OutdoorAmbient = rgb(84, 80, 76), ColorShift_Top = rgb(255, 244, 224), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .3 },
	Atmosphere = MOOD.room.Atmosphere, ColorCorrectionEffect = { Contrast = .16, Saturation = .06, Brightness = 0, TintColor = rgb(255, 248, 234) }, BloomEffect = { Intensity = .55, Size = 30, Threshold = 1.2 } }
local function crowning(cf, head, k, gap) return { wL = near(cf, head + cf:VectorToWorldSpace(Vector3.xAxis) * gap, k), wR = near(cf, head - cf:VectorToWorldSpace(Vector3.xAxis) * gap, k) } end
cut(94.54, "chapel", function(t, s)
	local lift = .13 * (1 - smooth((t - 95.7) / 1.2)) local a, k = stop(-.27, 0, 82), stop(.36, 0, -90)
	local b = king(k, stand({ a = "pray", h = { 0, 12, 0 }, c = { 0, 8, 0 } }, KNEEL), "sleep", lift) local head = crest(k, b, V(0, .13, 0)) + V(0, lift, 0) local s1 = stand({ r = { 0, 8, 0 }, c = { 0, 12, 0 }, h = { 0, 18, 0 }, aL = { -.02, -.02, .50, .8, -.6, 0, -.3, -.1, 1, .1, .8, 0, .25, .3, .1 }, aR = { -.02, -.02, .50, .8, -.6, 0, -.3, -.1, 1, .1, .8, 0, .25, .3, .1 } }) for n, v in crowning(a, head, 1, .165 * (who.crown.size or 1)) do s1[n] = v end
	act("angel", a, s1)
	view({ -.95 + .32 * s, 1.40, 4.75, .02 + .06 * s, 1.14, 0, 36 }, 4.8, .05)
end)
cut(97.33, "chapel", function(t, s)
	local away = smooth((t - 98.7) / 1.0) local a, k = stop(-.50 - .22 * away, .02, 84), stop(0, 0, 0) local b = king(k, stand({ a = "pray", h = { 0, 15, 0 }, c = { 0, 8, 0 } }, KNEEL), "sleep") local head = crest(k, b, V(0, .115, 0)) + V(-.02 - .5 * away, .05 * away, 0)
	local s1 = stand { r = { 0, 8 - 8 * away, 0 }, c = { 0, 14 - 8 * away, 0 }, h = { 0, 18, 0 }, aL = { -.02, -.02, .50, .8, -.6, 0, -.3, -.1, 1, .1, .8, 0, .3, .3, .1 }, aR = { -.02, -.02, .50, .8, -.6, 0, -.3, -.1, 1, .1, .8, 0, .3, .3, .1 } } for n, v in crowning(a, head, 1 - .6 * away, .165 * (who.crown.size or 1)) do s1[n] = v end
	act("angel", a, s1)
	view({ .34 - .16 * s, 1.16, 1.86 - .13 * s, .02, 1.10, 0, 38 }, 1.6, .3)
end)

-- ───── 石の大聖堂: 102.25〜116.88 ─────
MOOD.nave = { Lighting = { ClockTime = 0, GeographicLatitude = 40, Brightness = 0, ExposureCompensation = .12, Ambient = rgb(94, 91, 88), OutdoorAmbient = rgb(94, 91, 88), ColorShift_Top = rgb(255, 246, 232), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .3 },
	Atmosphere = MOOD.room.Atmosphere, ColorCorrectionEffect = { Contrast = .14, Saturation = .04, Brightness = 0, TintColor = rgb(252, 250, 246) }, BloomEffect = { Intensity = .4, Size = 26, Threshold = 1.3 } }
local TRAY = { -.03, -.17, .36, .5, -.8, -.4, -.35, .05, .95, .9, .4, 0, .15, .5, 0 }
cut(102.25, "nave", function(t, s)
	act("manA", stop(-1.42, 0, 6), stand({ a = "lap" }, KNEEL)) act("manB", stop(1.42, 0, -6), stand({ a = "lap" }, KNEEL))
	local z = -6.4 + .95 * s local function go(name, x, dz, lag) local b = rig2(walk(stand { a = name == "king" and TRAY or "idle" }, (z + 6.4) / .8 + lag, .40, false)) local cf = stop(x, z + dz, 0) if name == "king" then king(cf, b, nil, false) carry("tray1", cf, b, .035, .10) else act(name, cf, b) end end
	go("king", 0, 0, 0) go("r2", -1.02, -.5, .3) go("r1", -.56, -1.1, .6) go("r5", .56, -.8, .2) go("r4", 1.02, -1.3, .5)
	view({ .04, 1.18 + .12 * s, 2.15 + .52 * s, 0, 1.02 + .06 * s, -3, 44 }, 4.5, .05)
end)
local SIP_A = keys({ { 104.3, a = "lap" }, { 104.7, h = { 0, -6, 0 } }, { 105.35, h = { 0, -20, 0 }, c = { 0, -3, 0 } }, { 105.7, h = { 0, 14, 0 }, c = { 0, 10, 0 } }, { 106.15, p = { 0, .47, -.10 }, r = { 0, -26, 8 }, c = { 0, 8, 6 }, h = { 0, 18, 14 }, aR = { .20, -.40, -.25, .3, 0, -.9, .2, -.9, -.4, .3, .1, .9, .1, .2, .2 }, L = { .12, 0, -.2 } }, { 106.75, p = { 0, .18, -.46 }, r = { 0, -78, 26 }, c = { 0, 8, 6 }, h = { 0, 18, 10 }, L = { .18, 0, .24 }, R = { -.02, .10, .34 }, Lt = { 14, 0 }, Rt = { 14, 0 }, aL = { -.10, -.16, .20, .6, -.6, -.3, -.8, .3, .4, 0, .5, .8, .4, .3, 0 }, aR = { .10, .20, .16, .8, 0, .2, .2, .9, .1, .2, 0, .9, .3, .2, 0 } }, { 107.5 } }, KNEEL)
local GIVE = keys { { 104.3, aL = { -.05, -.05, .50, .5, -.85, -.2, -.35, .12, .93, 0, 1, 0, .72, .7, 0 }, aR = "low", r = { 0, 17, 0 }, c = { 0, 26, 0 }, h = { 0, 0, 0 }, L = { .12, 0, .12 }, R = { -.12, 0, -.22 } }, { 105.6 }, { 106.1, r = { 0, 2, 0 }, c = { 0, 6, 0 }, h = { 0, 16, 0 }, a = TRAY }, { 107.5, h = { 0, 24, 0 } } }
cut(104.33, "nave", function(t, s)
	local a, k = stop(-1.10, .15, 90), stop(-.18, .10, -90) act("manA", a, SIP_A(t), t > 105.8 and "sleep" or nil)
	local g = GIVE(t) if t < 105.75 then g.wL = near(k, V(-.80, 1.13 + .02 * smooth(s), .20), 1 - smooth((t - 105.4) / .35)) end local b = king(k, g, nil, false)
	if t < 105.8 then hold("goblet", k, b, "L", .03, .10, A(-.35 * smooth((s - .2) / .8), 0, 0)) else carry("tray2", k, b, .035, .10) end
	local e = smooth((t - 105.7) / .6) do local r = stop(-.62 + .5 * e, -.70 - .3 * e, 6) local br = rig2(stand { a = TRAY, r = { 0, 8, 0 }, c = { 0, 12, 0 }, h = { 0, 16, 0 } }) act("r2", r, br) carry("tray1", r, br, .035, .10) end
	local low = smooth((t - 105.9) / .9) view({ -.46 + .15 * low, 1.36 + .14 * low, 1.95, -.62 - .42 * low, 1.18 - .72 * low, .1, 40 }, 1.9, .15, true)
end)
local SIP_C = keys({ { 107.3, a = "idle" }, { 107.9, h = { 4, 0, 0 } }, { 108.25, h = { 0, -14, 0 } }, { 108.75, h = { 0, -32, 0 }, c = { 0, -8, 0 } }, { 109.05, h = { 0, -44, 0 }, c = { 0, -22, 0 }, r = { 0, -10, 0 } }, { 109.35, h = { 0, -50, 0 }, c = { 0, -30, 0 }, r = { 0, -38, 0 }, p = { 0, .42, -.10 } }, { 109.65, r = { 0, -84, 0 }, c = { 0, -10, 0 }, h = { 0, -10, 0 }, p = { 0, .18, -.40 }, a = "wide" }, { 110.2 } }, KNEEL)
cut(107.38, "nave", function(t, s)
	local a, k = stop(0, -6.35, 0), stop(.05, -5.62, 180) act("manC", a, SIP_C(t), t > 108.9 and "sleep" or nil)
	local up = smooth((t - 107.8) / .7) local back = smooth((t - 109.0) / .5) local g = stand { aL = "carry", aR = { -.05, -.05, .50, .5, -.85, -.2, -.35, .12, .93, 0, 1, 0, .72, .7, 0 }, r = { 0, 8, 0 }, c = { 0, 14 - 6 * back, 0 }, h = { 0, 4, 0 } }
	g.wR = near(k, V(-.02, lerp(1.12, 1.23, up), lerp(-5.98, -6.13, up) + .20 * back), 1) local b = king(k, g, t > 107.6 and t < 108.4 and "talk" or nil, false) hold("goblet", k, b, "R", .03, .10, A(-.75 * up * (1 - back), 0, 0))
	local r = stop(-.30, -4.78, 205) local br = rig2(stand { a = TRAY, c = { 0, 6, 0 } }) act("r5", r, br) carry("tray1", r, br, .035, .16)
	view({ -2.30, 1.36, -5.55, 0, 1.24, -5.68, 36 }, 2.2, .15)
end)
cut(110.13, "nave", function(t, s)
	local m, k = stop(.80, -2.30, -90), stop(-.72, -2.22, 88) local up = smooth(s / .9) act("manB", m, stand { p = { 0, .90, -.10 }, r = { 0, 18, 0 }, c = { 0, 24, 0 }, h = { 0, -16 * up, 0 }, L = { .12, 0, .10 }, R = { -.12, 0, -.24 }, k = { 6, 6 } })
	local g = stand { p = { 0, .56, 0 }, L = { .14, 0, .36 }, R = { -.12, 0, -.44 }, Rt = { 6, -110 }, k = { 14, 6 }, r = { 0, 16, 0 }, c = { 0, 20, 0 }, h = { 0, -26, 0 }, aL = "lap", aR = { -.05, .1, .50, .5, -.85, -.2, -.35, .32, .9, 0, 1, 0, .72, .7, 0 } } g.wR = near(k, V(lerp(-.08, .10, up), lerp(1.16, 1.34, up), -2.08), 1)
	local b = king(k, g, rap(t), false) hold("goblet", k, b, "R", .03, .10, A(-.55 * smooth((s - .8) / .7), 0, 0))
	local r = stop(.02, -4.6, 0) local br = rig2(stand { a = TRAY }) act("r5", r, br) carry("tray1", r, br, .035, .10)
	view({ .02 + .06 * s, .62, .05, .06, 1.42, -2.4, 50 }, 2.4, .1)
end)
--- 口から顔へ吹きかける飲み物と、はねるしずく。M は口、F は顔
local function gush(t, M, F, k)
	local side = (F - M).Unit local function p(u) return M:Lerp(F, u) + V(0, .055 * sin(PI * u) + .010 * noise(u * 5 - t * 14, 3), .012 * noise(u * 5 - t * 14, 8)) end
	each("spray", function(i, q) if k <= 0 then return nil end local a, b = p((i - 1) / 9 * k), p(i / 9 * k) q.Size = V((b - a).Magnitude * 1.25 * S, q.Size.Y, q.Size.Z) return CFrame.lookAt((a + b) / 2 * S, b * S) * A(0, PI / 2, 0) end)
	each("drops", function(i) if k < 1 then return nil end local u = (t * 1.9 + i * .1379) % 1 local r = i * 2.4 local v = side * (.55 + .35 * sin(r)) + V(.12 * cos(r * 3), .30 * sin(r * 1.7) + .12, .34 * cos(r)) return CF((F + v * u * .75 + V(0, -1.3 * (u * .75) ^ 2, 0)) * S) end)
end
local function pour2(m, s, t) return stand({ p = s, r = { 0, 8, 0 }, c = { 0, 12 + 2 * sin(t * 9), 0 }, h = { 0, -4, 0 }, a = "idle" }, KNEEL) end
cut(112.0, "nave", function(t, s)
	local k, m = stop(-.52, -1.62, 14), stop(.60, -1.86, -78) local b = king(k, stand({ a = "low", h = { 10, -6, 0 } }, KNEEL), s < .5 and "open" or "talk", false) local bm = rig2(stand { p = { 0, .80, -.08 }, r = { 0, 14, 0 }, c = { 0, 16, 0 }, h = { 0, -10, 0 }, a = "idle", L = { .12, 0, .16 }, R = { -.12, 0, -.24 }, k = { 6, 6 } }) act("manB", m, bm, "puff")
	local r = stop(.10, -4.4, -3) local br = rig2(stand { a = TRAY }) act("r5", r, br) carry("tray1", r, br, .035, .10) act("r1", stop(-.52, -4.9, 4), stand { a = "low" })
	local M = (m * bm[3] * CF(V(0, -.066, .16) * S)).Position / S soak = .55 * smooth((s - .75) / .6) gush(t, M, crest(k, b, V(0, -.01, .145)), smooth((s - .55) / .16))
	view({ .0, 1.28, .62 - .10 * s, .06, 1.24, -1.7, 40 }, 2.2, .1)
end)
cut(113.38, "nave", function(t, s)
	local k, m = stop(-.60, -.95, 12), stop(.50, -1.10, -82) local bm = rig2(pour2(m, { 0, .60, 0 }, t)) act("manB", m, bm, "puff") local b = king(k, groove(stand({ a = { .10, -.36, .22, .4, -.2, -.8, .1, -.5, .8, .1, .8, .3, .3, .3, .1 }, h = { 6, -4, 0 } }, KNEEL), t, .4), rap(t), false)
	soak = .55 + .4 * smooth(s / 2.4) gush(t, (m * bm[3] * CF(V(0, -.066, .16) * S)).Position / S, crest(k, b, V(0, -.01, .145)), 1)
	act("r2", stop(-2.30, -1.75, 22), stand { a = "low", h = { 6, 6, 0 } }) act("r4", stop(-1.78, -2.35, 16), stand { a = "pray" }) act("r1", stop(-1.22, -3.1, 10), stand { a = "low", h = { 0, 6, 0 } })
	local r = stop(1.62, -2.1, -14) local br = rig2(stand { a = TRAY }) act("r5", r, br) carry("tray1", r, br, .035, .10)
	act("manA", stop(-.30, -5.6, 74), SIP_A(107.4), "sleep") act("manC", stop(.62, -5.9, -70), SIP_C(110.1), "sleep")
	local z = smooth(s / 3.6) view({ .04, lerp(1.16, 1.32, z), lerp(2.55, 1.02, z), lerp(-.05, -.06, z), lerp(1.08, 1.20, z), -1.0, 44 }, lerp(3.4, 1.9, z), .08)
end)
