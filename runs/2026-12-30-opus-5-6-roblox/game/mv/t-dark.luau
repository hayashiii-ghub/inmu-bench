-- ───── 地下室・長い廊下・ひつぎの中・暗いホール・路地: 174.46〜217.58、237.75〜 秒 ─────
MOOD.cellar, MOOD.tunnel, MOOD.dark = indoors(.10, rgb(92, 88, 84), rgb(255, 248, 240), .16, -.04), indoors(.15, rgb(62, 68, 64), rgb(236, 246, 238), .18, -.10), indoors(.10, rgb(54, 54, 60), rgb(250, 248, 240), .20, .04)
MOOD.dark.BloomEffect = { Intensity = .6, Size = 30, Threshold = 1.2 }
MOOD.lane = { Lighting = { ClockTime = 14.8, GeographicLatitude = 46, Brightness = 2.3, ExposureCompensation = .30, Ambient = rgb(108, 112, 116), OutdoorAmbient = rgb(140, 146, 152), ColorShift_Top = rgb(255, 250, 240), EnvironmentDiffuseScale = .1, EnvironmentSpecularScale = .3 },
	Atmosphere = { Density = .16, Offset = .1, Color = rgb(210, 216, 220), Decay = rgb(190, 196, 202), Glare = 0, Haze = 1 }, ColorCorrectionEffect = { Contrast = .12, Saturation = -.12, Brightness = 0, TintColor = rgb(250, 254, 252) }, BloomEffect = { Intensity = .2, Size = 24, Threshold = 1.8 } }
local LOW = between("idle", "low", .3)
--- 横木をかつぐ人。up・back（m）だけ、横木を首から離す
local function bearer(cf, s, mouth, up, back) local B = rig2(s) act("yoke", cf, B, mouth) local C = table.clone(B) C[2] = CF(V(0, up or 0, -(back or 0)) * S) * B[2] act("bar", cf, C) return B end

-- 地下室。うしろの2人が、横木を首にのせる
local BEAR = keys { { 174.4, a = LOW, c = { 0, 3, 0 }, h = { 0, -4, 0 } }, { 175.6, c = { 3, 3, 0 } }, { 177.0, c = { -3, 4, 0 }, h = { 3, -3, 0 } }, { 177.7, c = { 0, 5, 0 }, h = { 0, -2, 0 } }, { 178.15, p = { 0, .88, 0 }, r = { 0, 8, 0 }, c = { 0, 16, 3 }, h = { -4, 6, 4 } }, { 179.0, p = { 0, .87, 0 }, c = { 0, 18, -3 }, h = { 5, 2, -4 } }, { 179.8, c = { 0, 17, 3 }, h = { -3, 8, 3 } }, { 180.4 } }
local LOAD = rail { { 174.4, .46, .62 }, { 175.4, .40, .50 }, { 176.6, .30, .24 }, { 177.6, .06, .02 }, { 177.95, 0, 0 }, { 180.4, 0, 0 } }
cut(174.46, "cellar", function(t, s)
	local l = LOAD(t) local n = sin(t * 9) * .008 * smooth((t - 178) / .3) local free = smooth((t - 177.95) / .55)
	local b = bearer(CF(V(0, n, 0) * S), BEAR(t), (function() if t < 177.6 then return rap(t) end return "grit" end)(), l[1], l[2])
	for g, q in { [-1] = { "helpR", .02 }, [1] = { "helpL", 0 } } do local cf = stop(g * (.62 + .10 * free), -.62 - l[2] * .55 - .12 * free, -g * 6) local bar = b[2] * (V(0, .09, -.17) * S) / S local y, z = bar.Y + l[1], bar.Z - l[2] local s1 = stand { a = "up", h = { 0, -6 + 14 * free, 0 }, c = { 0, -3, 0 } } local side = 1 - free
		for i, v in ARM.idle do s1.aL[i], s1.aR[i] = lerp(s1.aL[i], v, free), lerp(s1.aR[i], v, free) end s1.wL, s1.wR = near(cf, V(g * .64 + .17, y + .02, z - .03), side), near(cf, V(g * .64 - .17, y + .02, z - .03), side) act(q[1], cf, s1) end
	local k = smooth(s / 2.4) local d = .06 * smooth((t - 177.6) / .5) view({ .02, 1.50, 1.98 - .52 * k, 0, 1.50 - d, 0, 36 }, 1.7, .12)
end)

-- 長い廊下。黒い服の列のあいだを歩く
local LINEUP = {} do local r = Random.new(5) for k = 0, 31 do local g = k % 2 * 2 - 1 LINEUP[k + 1] = { "guard", g * (1.42 + r:NextNumber(-.05, .05)), .9 - (k // 2) * .66 + r:NextNumber(-.05, .05), -g * 78 + r:NextNumber(-6, 6), IDLE, .25, r:NextNumber() } end end
local function trudge(t, deep) local s = walk(stand { a = LOW, p = { 0, .88, 0 }, r = { 0, 8, 0 }, c = { 0, deep or 16, 0 }, h = { 3 * sin(t * 3), 0, 3 * sin(t * 4) } }, t * .85, .26) s.p[2] -= .04 return s end
cut(180.25, "tunnel", function(t, s)
	gang(LINEUP, t) local z = -1.5 + .62 * s bearer(stop(0, z, 0), trudge(t), lip(t) == "wide" and "open" or "grit")
	view({ .02 + .02 * sin(t * 5), 1.40, z + 1.52, 0, 1.42, z, 36 }, 1.5, .2)
end)
cut(182.29, "tunnel", function(t, s)
	local row = {} for i, q in LINEUP do row[i] = table.clone(q) if q[2] > 0 then row[i][2], row[i][3] = 1.24, q[3] - .95 end end gang(row, t)
	bearer(stop(-.25, -4.3 + .62 * s, 6), trudge(t, 20), "grit")
	local cf, out = stop(1.66, .92, -46), smooth((s - .62) / .3) local s1 = stand { aL = "idle", aR = { lerp(-.13, -.02, out), lerp(.10, .02, out), .30, .8, -.7, .1, -.75, .45, .45, .1, .6, -.8, .70, .5, 0 }, r = { 0, -5, 0 }, c = { 0, 4, -3 }, h = { 6 + 4 * out, -2, 0 }, p = { -.03, .92, 0 } }
	act("shades", cf, s1)
	view({ 1.30, 1.50, 2.35, 1.02 - .03 * s, 1.45, 0, 34 }, 1.5, .3)
end)
-- ひつぎの中で叫ぶ
local HOWL = stand { p = { 0, .24, -.12 }, r = { 0, -86, 0 }, c = { 4, 4, 0 }, h = { 16, -8, 6 }, L = { .10, .12, .72 }, R = { -.10, .14, .70 }, a = { .02, -.40, .16, .6, 0, -.6, 0, -1, .1, 0, .2, .9, .3, .2, 0 } }
local function scream(t, s) prop "hole" prop "shaft" prop "beamlight" local h = stand({ h = { 16 + 5 * sin(t * 13), -10 + 3 * sin(t * 9), 6 } }, HOWL) act("c3", stop(0, .08, 0), h, "shout") view({ .50 - .02 * s, 1.12, -.12, -.02, .27, -.74, 34 }, .9, .1) end
cut(183.71, "cave", scream) cut(190.5, "cave", scream)
-- 足もと。踏むと、床にひびが入る
local STOMP = keys { { 185.0, L = { .15, .02, .02 }, R = { -.17, 0, .05 }, a = LOW, c = { 0, 14, 0 } }, { 185.3, L = { .20, .13, .06 } }, { 185.62, L = { .17, 0, .06 }, p = { .02, .90, 0 } }, { 185.95, R = { -.21, .12, .07 } }, { 186.2, R = { -.17, 0, .06 }, p = { -.01, .88, 0 } }, { 186.6 } }
cut(185.08, "tunnel", function(t, s)
	gang(LINEUP, t) if t > 185.58 then prop "crackA" end if t > 186.16 then prop "crackB" end local j = .012 * (math.exp(-math.abs(t - 185.6) * 12) + math.exp(-math.abs(t - 186.18) * 12)) * sin(t * 90)
	bearer(CF(), STOMP(t)) view({ .02, .17 + j, 1.22, .0, .150 + j, 0, 30 }, 1.2, .4, true)
end)
-- 煙
local function smoke(t, s, x0, x1, z) if s > 0 then each("smoke", function(i) local g, h = i % 2 * 2 - 1, i * .618 % 1 local u = clamp(s * .9 - h * .35, 0, 1) return u > 0 and CF(V(g * lerp(x0, x1, u) + .15 * sin(t + i), .95 + h * .9 + .15 * u, z - .5 * h) * S) * A(i, t * .3 + i, 0) end) end end
cut(186.54, "tunnel", function(t, s)
	gang(LINEUP, t) bearer(stop(0, 0, 0), trudge(t, 12), lip(t) == "wide" and "open" or lip(t) == "half" and "talk" or "grit") smoke(t, s - 1.0, 1.5, .85, .25)
	view({ .02, 1.40, 1.55 - .06 * s, 0, 1.44, 0, 36 }, 1.5, .2)
end)
cut(188.71, "tunnel", function(t, s)
	gang(LINEUP, t) smoke(t, 1.5, 1.6, 1.1, -.5) local k = smooth(s / .35) bearer(CF(), stand { a = LOW, p = { 0, .90, 0 }, c = { 0, 6 - 12 * k, 1.5 * sin(t * 11) }, h = { 0, -8 - 34 * k, 2 * sin(t * 13) } }, "shout")
	view({ 1.02 - .04 * s, 1.60, .52, .0, 1.665, .05, 36 }, 1.1, .35)
end)
-- ひつぎから起き上がる。木片が飛ぶ
local RISE = keys { { 190.75, p = { 0, .27, -.30 }, r = { 0, -40, 0 }, c = { 0, 4, 0 }, h = { 0, 6, 0 }, L = { .12, .12, .60 }, R = { -.12, .12, .60 }, a = { .16, -.16, .20, 1, -.4, -.4, .5, -.7, .3, .1, .4, .8, .2, .2, .1 } }, { 191.0, r = { 0, 0, 0 }, c = { 0, 2, 0 }, h = { 0, -4, 0 } }, { 191.5, r = { 0, 5, 0 }, a = { .10, -.32, .20, 1, -.3, -.6, .2, -.9, .3, .1, .3, .9, .3, .2, .1 } }, { 192.0, c = { 5, 4, 0 }, h = { -3, 0, 0 } }, { 192.6, c = { -4, 4, 0 } } }
cut(190.8, "cave", function(t, s)
	prop "hole" prop "shaft" prop "beamlight" prop "warmlight" prop("lid", CF(V(-.40, .485, 0) * S) * A(0, 0, 122 * D)) act("c3", stop(0, .08, 0), RISE(t), lip(t))
	each("chips", function(i) local a, h, u = i * 2.39996, i * .618 % 1, s + .06 local d = V(sin(a) * (.5 + h), 1.6 + 1.6 * (i * .37 % 1), cos(a) * .8 + .1) local p = V(sin(a) * .2, .6, -.4) + d * 1.7 * u - V(0, 3.6 * u * u, 0) return p.Y > .02 and CF(p * S) * A(i + u * 9, i * 2 + u * 7, u * 5) or nil end)
	local k = smooth(s / .8) view({ .0, 1.00 + .04 * k, 1.42 - .66 * k, 0, .98 + .08 * k, -.30, 38 }, 1.3, .1)
end)

-- ───── 暗いホール（3回目のサビ） ─────
local BOX = loop(16, function(u) local w = sin(u * 2 * PI) local a, b = table.clone(ARM.guard), table.clone(ARM.guard) a[2] += .05 * w a[3] += .09 * w b[2] -= .05 * w b[3] -= .09 * w return stand { aL = a, aR = b, c = { 9 * w, 7, 3 * w }, p = { .03 * w, .905 - .02 * math.abs(w), 0 }, L = { .16, 0, .06 }, R = { -.16, 0, -.06 }, k = { 14, 14 } } end)
local REACH = loop(16, function(u) local w = sin(u * 2 * PI) return stand { aL = { .06 + .06 * w, .30 + .08 * w, .34, 1, -.2, .2, .1, .7, .7, -.6, .4, .6, .05, .1, .3 }, aR = { .06 - .06 * w, .30 - .08 * w, .34, 1, -.2, .2, .1, .7, .7, -.6, .4, .6, .05, .1, .3 }, c = { 5 * w, 10, 3 * w }, p = { .02 * w, .90, 0 } } end)
local WALL = {} do local r = Random.new(21) local function add(x, z, yaw) WALL[#WALL + 1] = { x + r:NextNumber(-.08, .08), z + r:NextNumber(-.08, .08), yaw + r:NextNumber(-12, 12), r:NextNumber(-.12, .12) } end
	for k = 0, 7 do for row = 0, 2 do for g = -1, 1, 2 do add(g * (2.62 + row * .55 - .035 * k), 1.75 - k * .60 - row % 2 * .3, -g * (84 - k * 7)) end end end
	for row = 0, 1 do for k = 0, 7 do add((k - 3.5) * .70 + row % 2 * .34, -3.85 - row * .55, 0) end end end
local function hall(t, move) prop "haze" for i, q in WALL do mob("guard", stop(q[1], q[2], q[3]), (move or BOX)(t * BPS * .5 + q[4])) end end
local HERD = {} do local r = Random.new(3) for row = 0, 5 do for k = 0, 7 do local x = (k - 3.5) * .62 + (row % 2) * .3 + r:NextNumber(-.14, .14) if math.abs(x) > (row > 1 and .42 or .25) then HERD[#HERD + 1] = { x * (1 - row * .04), 1.25 + row * .62 + r:NextNumber(-.12, .12), r:NextNumber(-25, 25), r:NextNumber(), r:NextNumber(.92, 1.1) } end end end end
--- 生き物。奥から to（m）までにいるものだけ出す
local function herd(t, to, from) for _, q in HERD do if q[2] < to and q[2] > (from or 0) then local u = t * BPS * .5 + q[4] mob("beast", stop(q[1] + .03 * sin(u * 2 * PI), q[2], q[3] + 8 * sin(u * 2 * PI), .035 * math.abs(sin(u * 2 * PI))) * A(0, 0, .10 * sin(u * 2 * PI + 1))) end end end
local function five(t, from, to) for i = from or 1, to or 5 do local q = STAGE[i] local b = beatOf(t) local t1 = t if i == 4 and b > 33.3 and b < 36.2 then t1 = t - 2 / BPS * math.ceil((b - 33.3) / 2) end chorus("c" .. i, t1, i, stop(q[1], q[2], q[3]), i == 3 and lip(t) or nil) end end
local function money(t, k, y0) each("bills", function(i) local h, g, e = i * .618 % 1, i * .414 % 1, i * .259 % 1 if e > (k or 1) then return end local top = y0 or 4.4 local u = (t * (.16 + .08 * h) + g) % 1 return CF(V((h - .5) * 7 + .25 * sin(t * 2 + i), top * (1 - u), -3.2 + e * 7.0 + .2 * cos(t * 1.7 + i)) * S) * A(t * (2 + 2 * h) + i, i * 2 + t, t * 1.5 * g + i) end) end
--- 光の筋。list は { 元 x,y,z, 先 x,y,z }
local function rays(list) each("rays", function(i) local q = list[i] return q and CFrame.lookAt(V(q[1], q[2], q[3]) * S, V(q[4], q[5], q[6]) * S) end) end
local BACKLIGHT = { { -2.7, 1.9, -6.4, -5.4, 6.6, -5.6 }, { 2.7, 1.9, -6.4, 5.4, 6.6, -5.6 }, { -1.3, 1.9, -6.8, -1.9, 6.8, -6.2 }, { 1.3, 1.9, -6.8, 1.9, 6.8, -6.2 }, { -4.6, 2.0, -5.6, -7.8, 5.8, -5 }, { 4.6, 2.0, -5.6, 7.8, 5.8, -5 } }
local FANLIGHT = {} for k = 0, 7 do local x = (k - 3.5) / 3.5 FANLIGHT[k + 1] = { x * 1.1, 1.5, -6.0, x * 5.6, 7.0, -5.6 + .4 * math.abs(x) } end
local PAN = rail { { 0, .62, 5.7, -.50, 40 }, { .46, .90, 5.4, -.62, 40 }, { 1.46, 1.05, 5.5, .0, 40 }, { 2.46, 1.15, 4.15, .66, 40 }, { 3.42, 1.15, 3.55, .93, 40 } }
cut(192.54, "dark", function(t, s) hall(t) herd(t, PAN(s)[2] - .75) five(t) money(t, .35) rays(BACKLIGHT) local v = PAN(s) view({ 0, v[1], v[2], 0, v[3], .2, v[4] }, 5, .04) end)
cut(195.96, "dark", function(t, s)
	hall(t) prop "fog" money(t, .2) each("flares", function(i) local q = ({ { -2.35, 2.95 }, { 2.25, 2.85 }, { .1, 3.35 } })[(i + 1) // 2] return CF(V(q[1], q[2], -2.6 - i * .01) * S) end) for _, i in { 2, 3, 4 } do chorus("c" .. i, t, i, i == 3 and stop(0, 0, 0) or stop(i == 2 and -.82 or .86, -.72, i == 2 and 10 or -10), i == 3 and lip(t) or nil, i ~= 3) end
	view({ .02, 1.14, 1.62 - .05 * s, 0, 1.43, 0, 40 }, 1.6, .2)
end)
cut(197.42, "dark", function(t, s) hall(t) herd(t, 2.4 - .35 * s) five(t) money(t, .8) rays(BACKLIGHT) view({ 0, 1.25, 4.0 - .48 * s, 0, .84 - .05 * s, 0, 40 }, 4, .04) end)
cut(199.46, "dark", function(t, s) hall(t) herd(t, 1.95) five(t) money(t, .6) rays(BACKLIGHT) view({ .06 + .10 * s, .84, 3.35, .04 + .05 * s, .86, 0, 40 }, 3.4, .05) end)
-- 男たちの列のあいだを抜けて、奥の5人へ
local GATE = {} for k = 0, 9 do local g = k % 2 * 2 - 1 GATE[k + 1] = { g * (.72 + .12 * (k // 2 % 2)), 8.6 - (k // 2) * .82, -g * 78, k * .13 } end
cut(201.33, "dark", function(t, s)
	for i, q in WALL do if i > 10 then mob("guard", stop(q[1], q[2], q[3]), BOX(t * BPS * .5 + q[4])) end end for _, q in GATE do mob("guard", stop(q[1] * (1 + .35 * smooth(s)), q[2], q[3]), BOX(t * BPS * .5 + q[4])) end herd(t, 5) five(t) money(t, .5) rays(BACKLIGHT)
	view({ .05 - .05 * s, 1.18, 9.7 - 1.35 * s, 0, .98, 0, 40 }, 8.5, .06)
end)
cut(202.63, "dark", function(t, s) hall(t) prop "fog" five(t, 2, 4) money(t, .2) rays(BACKLIGHT) view({ .02, 1.44, 1.72, 0, 1.40, 0, 40 }, 1.7, .25) end)
local ROUND = rail { { 0, -.12, 2.75, 0, 1.10 }, { 1.3, 0, 2.75, 0, 1.18 }, { 2.3, .48, 2.35, .04, 1.14 }, { 3.5, .80, 2.25, .32, 1.12 } }
cut(203.08, "dark", function(t, s) hall(t) five(t) money(t, 1) rays(BACKLIGHT) local v = ROUND(s) view({ v[1], 1.14, v[2], v[3], v[4], 0, 40 }, 2.2, .12) end)
cut(206.54, "dark", function(t, s) hall(t) money(t, 1, 5.6) rays(BACKLIGHT) each("flares", function(i) return i <= 2 and CF(V(0, 6.1, -2.1 - i * .01) * S) or nil end) each("burst", function(i) return i > 4 and CF(V((i - 6.5) * 2.6, 4.0 - .5 * (i % 2), -4.6) * S) or nil end) view({ 0, 1.3, 1.6, .05, 5.5 - .5 * s, -2.7, 42 }, 4, .05) end)
-- 肩を組む。両側から、しぶきが飛ぶ
local BOTTLES = { { -2.30, .9, 78 }, { 2.30, 1.0, -78 }, { -2.42, -.4, 70 }, { 2.42, -.3, -70 } }
local HOIST = stand { aR = { .02, .36, .30, 1, -.2, .2, -.1, .6, .75, -.3, .8, -.5, .9, .3, 0 }, aL = "guard", c = { -8, 4, 0 }, h = { 0, -6, 0 } }
local function spraying(t, k)
	for i, q in BOTTLES do local cf, B = stop(q[1], q[2], q[3]), rig2(HOIST) mob("guard", cf, B) end
	each("bottles", function(i) local q = BOTTLES[(i - 1) // 2 + 1] local B = rig2(HOIST) local at = stop(q[1], q[2], q[3]) * B[12] * CF(0, -.10 * S, .02 * S) return at * CF(V(0, (i - 1) % 2 == 0 and .01 or .15, 0) * S) * A(0, 0, PI / 2) end)
	each("spray", function(i) local q = BOTTLES[(i - 1) % 4 + 1] local g = q[1] > 0 and 1 or -1 local h, e = i * .618 % 1, i * .414 % 1 if e > k then return end local u = (t * (1.1 + .5 * h) + e * 3) % 1 return CF(V(q[1] - g * (.35 + (2.4 + .8 * h) * u), 1.95 + (1.9 + .7 * e) * u - 2.9 * u * u, q[2] + (h - .5) * 1.1 * u + .15) * S) end)
	each("burst", function(i) local g = i % 2 * 2 - 1 return CF(V(g * (i <= 4 and .9 + (i + 1) // 2 * .7 or 1.4) + .15 * sin(t * 3 + i), 2.75 + .25 * sin(i * 3 + t * 2), -5.0 - i * .03) * S) end)
	each("mistjet", function(i) local q, u = BOTTLES[(i - 1) % 4 + 1], (((i - 1) // 4 + t * 3.2) % 7) / 7 local g = q[1] > 0 and 1 or -1 return CF(V(q[1] - g * (.35 + 2.3 * u), 1.98 + 1.9 * u - 1.1 * u * u, q[2] + .15 + .2 * sin(i * 2)) * S) end)
end
local BACKOFF = rail { { 0, 1.16, 2.55, 1.10 }, { .55, 1.12, 2.65, 1.10 }, { 1.3, 1.02, 3.75, 1.12 }, { 2.55, .96, 4.6, 1.06 } }
cut(207.4, "dark", function(t, s) hall(t) if s > .7 then herd(t, BACKOFF(s)[2] - 1.45) spraying(t, .9) end five(t) money(t, .7) rays(BACKLIGHT) local v = BACKOFF(s) view({ 0, v[1], v[2], 0, v[3], 0, 40 }, 4, .05) end)
cut(209.96, "dark", function(t, s)
	hall(t, REACH) herd(t, 1.7) spraying(t, 1) five(t) money(t, .6) rays(BACKLIGHT)
	for _, q in { { 0, .75, 2.2, 1.75, 4.55 }, { .85, -.35, 2.0, -1.35, 4.65 } } do local u = (s - q[1]) / .95 if u > 0 and u < 1.05 then local hop = math.abs(sin(u * 3 * PI)) mob("beast", stop(lerp(q[2], q[4], u), lerp(q[3], q[5], u), q[4] > 0 and 24 or -22, .10 * hop) * A((.35 + .4 * hop), 0, 0)) end end
	view({ 0, .46, 5.4 - .18 * s, 0, .74, 0, 40 }, 5.4, .03)
end)
-- お札が目の前を横切り、3人の胸から上、それから引いて光としぶき
local PULL = rail { { 0, 1.42, 1.72, 1.42 }, { 1.45, 1.44, 1.66, 1.42 }, { 1.95, 1.36, 3.6, 1.95 }, { 2.4, 1.30, 4.6, 2.35 }, { 3.2, 1.22, 4.5, 2.10 } }
local NEAR = { { -3.5, -2.2, 10 }, { -.80, -.55, 8 }, { 0, 0, 0 }, { .82, -.55, -8 }, { 3.5, -2.2, -10 } }
cut(211.96, "dark", function(t, s)
	hall(t, t > 213.46 and REACH or nil) local v, t1 = PULL(s), math.max(t, 213.92)
	-- 3人の大写しから、5人の並びへ下がる。右手は先に持ち上げておき、最後に踊りの形へ混ぜる
	if s < 1.85 then for i, q in NEAR do
		local a, k, w = STAGE[i], smooth((s - 1.35) / .4), sin((t * .3 + q[1]) * 2 * PI) local at, B = step(t1, i, stop(a[1], a[2], a[3])) local hip = (at * B[1]).Position / S
		local root, p = stop(lerp(q[1], hip.X, k), lerp(q[2], hip.Z, k), lerp(q[3], a[3], k)), stand { p = { .008 * w, .932, 0 }, c = { 3 * w, 3, 0 }, h = { 5 * w, 0, 0 } }
		p.wR = near(root, (at * B[12]).Position / S, smooth((s - 1.5) / .22)) act("c" .. i, CF(), blend(root, rig2(p), at, B, smooth((s - 1.7) / .15)))
	end else five(t1) end
	if s < 1.0 then local u = s / .95 prop("note", CF(V(lerp(-.58, .95, u), 1.72 - .62 * u + .04 * sin(u * 7), .98) * S) * A(0, (-24 + 50 * u) * D, (8 - 16 * u) * D) * A(.12 * sin(u * 9), 0, 0)) end
	money(t, s > 1.5 and 1 or .2) rays(BACKLIGHT) if s <= 1.5 then prop "fog" else each("burst", function(i) return i <= 6 and CF(V((i - 3.5) * .45, 1.9 + (i % 3) * .8, -4.8 - i * .03) * S) or nil end) each("flares", function(i) return i <= 2 and CF(V(0, 6.1, -2.1 - i * .01) * S) or nil end) each("spray", function(i) local h, e = i * .618 % 1, i * .414 % 1 local u = (t * (.5 + .3 * h) + e) % 1 return CF(V((h - .5) * 6.5, 5.2 - 3.6 * u, -2 + e * 4) * S) end) end
	view({ 0, v[1], v[2], 0, v[3], 0, 38 }, s < 1 and lerp(.8, 1.7, smooth((s - .75) / .2)) or v[2], .2)
end)
-- 片手の逆立ち
cut(215.08, "dark", function(t, s) hall(t, REACH) herd(t, 1.95) five(t) money(t, .9) rays(FANLIGHT) view({ .02, .72, 3.35 - .10 * s, 0, .86, 0, 40 }, 3.4, .04) end)

-- 最後の路地
local GONE = rail { { 237.7, .67, .1 }, { 237.85, .65, -.12 }, { 238.3, .56, -.95 }, { 239.0, .49, -2.7 }, { 239.6, .42, -4.6 }, { 240.2, .40, -7.3 }, { 240.8, .42, -11.3 }, { 241.4, .62, -15.6 }, { 242.7, 1.6, -24 } }
cut(237.75, "lane", function(t, s)
	local v, n = GONE(t), GONE(t + .05) prop("patrol2", CFrame.lookAt(V(v[1], 0, v[2]) * S, V(n[1], 0, n[2]) * S) * A(0, PI / 2, 0)) mist = smooth((t - 240.85) / 1.25)
	view({ 1.96, 1.30, 5.6, -2.09, -.16, -3.54, 40 }, 9, 0)
end)
