-- ───── 家の前: 0〜27.67 秒と、217.58〜237.75 秒 ─────
MOOD.street = { Lighting = { ClockTime = 13, GeographicLatitude = 40, Brightness = 2.1, ExposureCompensation = .34, Ambient = rgb(134, 131, 128), OutdoorAmbient = rgb(176, 172, 168), ColorShift_Top = rgb(255, 246, 232), EnvironmentDiffuseScale = .12, EnvironmentSpecularScale = .3 },
	Atmosphere = { Density = .28, Offset = .1, Color = rgb(206, 209, 216), Decay = rgb(180, 186, 196), Glare = 0, Haze = 1.6 }, ColorCorrectionEffect = { Contrast = .10, Saturation = .02, Brightness = 0, TintColor = rgb(255, 254, 250) }, BloomEffect = { Intensity = .25, Size = 24, Threshold = 1.7 } }
local BYSTAND = {}
do local r, kinds = Random.new(11), { "mobA", "mobB", "mobC" } for k = 0, 15 do BYSTAND[k + 1] = { kinds[k % 3 + 1], 4.9 - k * .58 + r:NextNumber(-.08, .08), 6.75 + (k % 2) * .55, 180 + r:NextNumber(-14, 14), k % 4 == 0 and CHEER or CLAP, k % 4 == 0 and .5 or 1.4 } end end
local PURPLE = keys { { 3.0, p = { 0, .92, 0 }, aL = "hip", aR = { .12, -.12, .44, .5, -.8, -.4, .1, -.2, 1, 0, .8, .3, .5, .3, 0 }, r = { 0, 10, 0 } }, { 4.3, aR = { .30, -.20, .34, .4, -.7, -.6, .5, -.2, .8, 0, .8, .3, .5, .3, 0 } }, { 5.6, aR = ARM.idle, aL = ARM.idle, r = { 0, 2, 0 } }, { 6.2 } }
local PEEK = loop(16, function(u) return stand { r = { 0, 9, 0 }, c = { 0, 12, 2 * sin(u * 2 * PI) }, h = { 5 * sin(u * 2 * PI), -4, 0 } } end)   -- 首を出してのぞく
local carIn = rail { { 0, -3.6 }, { .1, -3.3 }, { 1.0, -1.1 }, { 1.8, -.05 }, { 2.6, .38 }, { 3.1, .45 } }
cut(0, "street", function(t)
	view({ -.25 + .02 * t, 1.5, 9.05, .35, 2.0, 0, 46 }, 8, .05) prop("sedan", stop(carIn(t)[1], 4.7, 0))
	gang({ { "mobA", -1.78, 6.95, 70, PEEK, .4 }, { "mobA", -1.92, 6.35, 70, PEEK, .3 }, { "mobB", 2.12, 5.75, -80, PEEK, .3 }, { "mobB", 2.36, 5.45, -80, PEEK, .35 }, { "mobC", 2.52, 5.15, -80, PEEK, .3 }, { "mobB", 2.74, 4.95, -80, PEEK, .3 } }, t)
end)
-- 1カットの長回し
local walkIn = rail { { 4.6, 1.45, 3.75, -95 }, { 5.1, 1.2, 3.25, -100 }, { 5.8, 1.0, 3.05, -160 }, { 6.4, .98, 3.02, -180 }, { 12.35, 1.0, 2.98, -180 }, { 12.9, 2.05, 2.62, -180 }, { 13.45, 3.25, 1.85, -180 }, { 14.0, 3.64, 1.0, -180 }, { 15.0, 3.66, -.25, -180 }, { 23.4, 3.66, -4.75, -180 }, { 24.5, 3.66, -6.0, -120 }, { 25.1, 3.62, -6.35, -92 }, { 27.7, 3.52, -6.38, -90 } }
local function stairs(z) return clamp((-z - .30) / .36 * .19 + .1, 0, 2.28) end
local eyeIn = rail { { 3.21, 1.20, 1.50, 1.0, .62, 1.28, 4, 42 }, { 5.2, 1.22, 1.50, .95, .66, 1.28, 4, 42 }, { 6.6, 1.12, 1.52, 1.45, .80, 1.32, 4, 42 }, { 8.0, 1.06, 1.56, 1.80, .84, 1.44, 4, 40 }, { 9.4, 1.01, 1.63, 2.38, .98, 1.60, 4, 36 }, { 12.3, 1.0, 1.64, 2.41, .98, 1.61, 4, 36 } }
local BLUE1 = keys { { 4.6, p = { 0, .74, -.05 }, r = { 0, 24, 0 }, L = { .1, 0, .12 }, R = { -.1, 0, -.1 }, aR = "low" }, { 5.1, p = { 0, .90, 0 }, r = { 0, 6, 0 }, L = { .09, 0, .06 }, R = { -.09, 0, -.06 }, aR = "idle" }, { 5.8, p = { 0, .935, 0 }, r = { 0, 0, 0 }, a = { -.13, -.33, .17, .5, -.3, -.8, -.6, .1, .8, 0, .9, -.2, .6, .4, 0 }, L = { .1, 0, .01 }, R = { -.1, 0, -.01 } }, { 6.7, a = { -.15, -.30, .175, .5, -.3, -.8, -.7, .1, .7, 0, .9, -.2, .7, .5, 0 }, h = { 0, -2, 0 } }, { 7.4, a = "idle", h = { 6, 0, 0 } }, { 9.0, h = { 0, 0, 0 } }, { 12.3 } }
local BLUE2 = keys { { 12.3, a = "idle" }, { 15.8, aR = "idle" }, { 16.3, aR = "fist" }, { 16.9, aR = { .10, .02, .24, .7, -.9, -.1, -.05, 1, .1, -.4, 0, -.9, 1, .2, 0 } }, { 17.5, aR = "idle" }, { 19.5, aR = "idle" }, { 19.9, aR = "fist" }, { 20.5, aR = { .12, .04, .24, .7, -.9, -.1, -.05, 1, .1, -.4, 0, -.9, 1, .2, 0 } }, { 21.3, aR = "idle" }, { 24.9, aR = "idle", h = { 0, 0, 0 } }, { 25.5, aR = { .02, -.22, .44, .4, -.8, -.4, -.1, .1, 1, .3, .9, 0, .6, .4, 0 } }, { 26.3, aR = { .02, -.20, .46, .4, -.8, -.4, -.1, .1, 1, .3, .9, 0, .95, .6, 0 } }, { 27.1, h = { 0, 0, 0 } }, { 27.7, h = { 32, 0, 0 }, aR = { .10, -.22, .36, .4, -.8, -.4, -.1, .1, 1, .3, .9, 0, .95, .6, 0 } } }
-- 歌い出しの、舌をふるわせる声と「ぱ」3つの口。曲のコードの SCAT と同じ秒に開け閉めする
local SCAT = { { 12.43, "half" }, { 12.92, "wide" }, { 13.03, "shut" }, { 13.08, "wide" }, { 13.165, "shut" }, { 13.225, "wide" }, { 13.33, "shut" }, { 13.375, "wide" }, { 13.65, "half" } }
local function first(t) local m = "shut" for _, q in SCAT do if t >= q[1] then m = q[2] end end return m end
cut(3.21, "street", function(t)
	local x, z, yaw = table.unpack(walkIn(t)) local climb = smooth((t - 12.5) / 1.6) local y = stairs(z)
	local s = t < 12.3 and BLUE1(t) or BLUE2(t) local moving = smooth((t - 12.4) / .4) * (1 - smooth((t - 24.3) / .6))
	if moving > 0 then s = walk(s, (t - 12.4) * .92, .30 * moving + .02) end
	if t > 4.65 then act("c3", stop(x, z, yaw, y), s, t > 27.2 and "half" or t < 13.85 and first(t) or lip(t, t < 23.6)) end
	act("purple", stop(-.12 + .42 * smooth((t - 5.9) / .9) - .3 * smooth((t - 12.3) / 1), 3.15 + .12 * smooth((t - 5.9) / .9), 180 + 12 * smooth((t - 3.2) / 1.5) - 8, 0), PURPLE(t))
	prop("sedan", stop(1.5, 4.7, 0)) gang(BYSTAND, t)
	if t < 12.3 then view(eyeIn(t), 3.02 - eyeIn(t)[3], .25)
	else
		local a, from, sx, sy = eyeIn(12.3), walkIn(12.3), shake(t, .02) local top, go = smooth((t - 23.5) / 1.2), smooth((t - 12.3) / 1.0)
		for i, d in { x - from[1], y, z - from[2] } do a[i] += d a[i + 3] += d end   -- 寄りの位置も、横へ歩く人形と一緒に動かす。置いていくと、歌い出しで顔が画面から出る
		local walkEye = { x + sx, y + 1.66 + sy, z - lerp(1.02, 1.18, smooth((t - 15) / 4)), x - .02, y + 1.50, z, 42 }
		local side = { 3.52, 2.28 + 1.60, -8.15, 3.20, 2.28 + 1.50, -5.6, 44 }
		local v = {} for i = 1, 7 do v[i] = lerp(lerp(a[i], walkEye[i], go), side[i], top) end view(v, lerp(.61, 1.1, go), lerp(.25, .12, go))
	end
	if t > 27 then local k = smooth((t - 27) / .7) prop("frontdoor", CF(V(2.72, 0, -7.25) * S) * A(0, 22 * k * D, 0) * CF(-V(2.72, 0, -7.25) * S)) end
end)

-- 終わり: 戸口 → 石段 → 若者たち → 踊り → パトカー
cut(217.58, "street", function(t, s)
	prop "amber" act("c3", stop(3.67, -8.5, 0, 2.28), stand { h = { 0, 2 - 3 * smooth(s / 2), 0 } }, s > .9 and "half" or "shut")
	view({ 3.70, 2.28 + 1.60, -7.72, 3.67, 2.28 + 1.60, -8.5, 38 }, .7, .1)
end)
local outWalk = rail { { 219.83, -8.0 }, { 220.8, -7.4 }, { 222.0, -5.6 }, { 223.4, -3.0 }, { 224.6, -.9 }, { 225.6, .55 }, { 226.9, 1.35 } }
local OUT = keys { { 219.8, a = "idle" }, { 222.2, aR = "idle" }, { 222.7, aR = { .12, -.02, .34, .6, -.8, -.3, -.1, .8, .5, -.2, .1, -.9, .9, .3, 0 } }, { 223.4, aR = "open" }, { 224.2, aR = "idle" }, { 227 } }
local GATE = { { "stu3", 2.92, 1.05, 60, "clapA" }, { "stu1", 2.62, .55, 50, "clapA" }, { "stu5", 4.48, 1.05, -60, "sky" }, { "stu4", 4.80, .55, -50, "clapA" } }
local function students(list, t) for i, q in list do local arm = ARM[q[5]] if q[5] == "clapA" then arm = {} local k = .5 + .5 * cos(t * BPS * 1.4 * 2 * PI + i) for n = 1, 15 do arm[n] = lerp(ARM.clapA[n], ARM.clapB[n], k) end end act(q[1], stop(q[2], q[3], q[4]), stand { p = { 0, .93 - (q[6] or 0), 0 }, aR = arm, aL = q[5] == "clapA" and arm or "idle", c = { 0, 3, 2 * sin(t * 5 + i) }, h = { 0, -4 - 3 * math.abs(sin(t * 6 + i * 2)), 0 } }, "laugh") end end
cut(219.83, "street", function(t)
	local z = outWalk(t)[1] local y = stairs(z) prop "amber"
	act("c3", stop(3.67, z, 0, y), walk(OUT(t), (t - 219.8) * .95, .32), lip(t, t > 221.5 and t < 225.2))
	local far, up = lerp(2.35, 2.2, smooth((t - 222) / 3)), smooth((t - 224) / 1) view({ 3.72, y + lerp(1.02, 1.42, up), z + far, 3.68, y + lerp(1.26, 1.36, up), z, 44 }, far, .1)
	if t > 223.2 then students(GATE, t) end
end)
cut(226.83, "street", function(t, s)
	act("c3", stop(3.35 - .25 * s, 1.55 + .3 * s, 12), walk(stand { h = { 16, 0, 0 } }, t * .95, .28), "half")
	students({ { "stu1", 3.22, 4.05, 176, "clapA" }, { "stu5", 4.55, 3.15, -62, "clapA" }, { "stu3", 2.45, 1.75, 40, "clapA" }, { "stu2", 5.3, 1.9, -40, "clapA" } }, t)
	view({ 4.35 + .1 * s, 1.56, 5.05, 3.55, 1.42, 1.5, 42 }, 3.4, .1)
end)
cut(228.17, "street", function(t, s)
	students({ { "stu3", -.62, 5.95, 14, "clapA" }, { "stu2", -.52, 4.95, 16, "clapA" }, { "stu5", .92, 5.55, -16, "clapA" }, { "stu4", -1.25, 5.35, 14, "clapA" }, { "stu1", .95, 4.45, -14, "clapA" } }, t)
	gang({ { "mobA", -.55, 3.9, 12, CLAP, 1.4 }, { "mobC", -.45, 3.2, 10, CLAP, 1.4 }, { "mobB", .85, 3.5, -12, CLAP, 1.4 }, { "mobA", .70, 2.7, -10, CLAP, 1.4 }, { "mobC", -.2, 2.2, 0, CLAP, 1.4 }, { "mobB", .35, 2.0, 0, CLAP, 1.4 } }, t)
	view({ .12 + .1 * s, 1.55, 7.35 - .25 * s, .1, 1.50, 3.5, 40 }, 2.0, .1)
end)
local LINE = {} do local r = Random.new(21) for k = 0, 31 do LINE[k + 1] = { ({ "mobA", "mobB", "mobC", "mobA" })[k % 4 + 1], -5.1 + (k % 16) * .72 + (k // 16) * .36 + r:NextNumber(-.06, .06), 1.75 - (k // 16) * .75, r:NextNumber(-6, 6), r:NextNumber(3.6, 5.4) } end end
local FLING = keys { { 229.1, a = "low", p = { 0, .90, 0 }, r = { 0, 14, 0 } }, { 229.38, a = { .46, .30, .04, .3, -.2, -1, .9, .45, .1, 0, -.3, 1, .15, .2, .2 }, p = { 0, .935, 0 }, r = { 0, -4, 0 }, h = { 0, 6, 0 } }, { 229.72 }, { 230.02, a = "head", c = { 0, -2, 0 } }, { 230.5, L = { .20, 0, 0 }, R = { -.20, 0, 0 }, p = { 0, .90, 0 } }, { 236 } }
local crane = rail { { 229.13, 1.10, 1.52, 4.70, 1.12, 1.46, 3.0, 40 }, { 230.2, 1.10, 1.48, 5.05, 1.12, 1.36, 3.0, 40 }, { 231.1, 1.02, 1.32, 6.95, 1.04, 1.42, 2.8, 40 }, { 232.4, 1.0, 1.30, 7.95, 1.02, 1.52, 2.6, 41 }, { 235.2, 1.0, 1.30, 8.10, 1.02, 1.52, 2.6, 41 } }
local patrol = rail { { 232.5, 7.6 }, { 233.0, 4.1 }, { 233.45, 2.95 }, { 234.0, 2.65 }, { 235.3, 2.6 } }
cut(229.13, "street", function(t)
	local flee = math.max(0, t - 233.3)
	act("c3", stop(1.12, lerp(3.0, 2.6, smooth((t - 232) / 1)), 0), groove(FLING(t), t, t > 230.2 and .8 or .3), lip(t))
	for i, q in LINE do
		local x = q[2] if math.abs(x - 1.12) < .30 and q[3] > 1 then x += .45 end
		if flee > .1 * (i % 4) then local d, v = x > 1.1 and 1 or -1, flee - .1 * (i % 4) mob(q[1], stop(x + d * q[5] * v, q[3], 90 * d), DASH(t * 2.3 + i * .3))
		elseif t < 230.05 + i % 4 * .06 then mob(q[1], stop(x, q[3], q[4]), CLAP(t * BPS * 1.4 + i * .3)) else mob(q[1], stop(x, q[3], q[4]), SQUAT(t * BPS / 2 + (i % 5) * .02)) end
	end
	if t > 230.2 and not clear then prop("fence", stop(-3.7, 5.9, 0)) end   -- 歩くときは、道をふさぐので出さない
	if t > 232.4 then prop("patrol", stop(patrol(t)[1], 4.25, 180)) end
	view(crane(t), t < 230.2 and 1.8 or 6, .1)
end)
cut(235.17, "street", function(t, s)
	local push = smooth((t - 236.9) / .6) local back = { -.13, -.37, -.17, 1, .1, -.5, -.7, -.7, 0, 0, -.3, -.9, .4, .3, 0 }
	local held = smooth((s - .28) / .4) for k, v in ARM.up do back[k] = lerp(v, back[k], held) end
	act("c3", stop(.95, 2.7 + .1 * s, 0), stand { a = back, c = { 0, 4 + 14 * push, 0 }, h = { -10 * smooth((s - .3) / .6) + 22 * smooth((s - 1.1) / .5), 2 + 16 * push, 0 }, p = { .01 * sin(t * 3), .93 - .03 * push, 0 } }, "glum")
	act("cop1", stop(.38, 2.42 + .1 * s, 62), stand { aL = { -.05, -.18, .34, .6, -.7, -.4, -.4, -.2, .9, 0, .9, .3, .7, .5, 0 }, aR = { .02, -.24, .30, .5, -.7, -.5, -.3, -.3, .9, 0, .9, .3, .7, .5, 0 } })
	act("cop2", stop(1.55, 2.38 + .1 * s, -52), stand { aR = { -.02, lerp(-.18, .20, push), .36, .6, -.7, -.4, -.4, -.2, .9, 0, .9, .3, .5, .5, 0 }, aL = { .02, -.24, .30, .5, -.7, -.5, -.3, -.3, .9, 0, .9, .3, .7, .5, 0 } })
	prop("patrol", stop(3.95, 4.15, 166)) view({ .95 + .12 * s, 1.50, 5.05, 1.02, 1.28, 2.7, 40 }, 2.3, .1)
end)
