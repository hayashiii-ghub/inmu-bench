-- 通しの MV の時間割。t（MV の頭からの秒）の、人・物・光・カメラを決める。場所の中の長さは m、向きは度
local INMU, SONG, BPS, AWAY = workspace.INMU, { 57.17, 116.72, 190.70 }, 133 / 60, CF(0, -3150, 0)
local who, crowd, props, CAST = {}, {}, {}, INMU.MvCast
for _, f in CAST:GetChildren() do
	if f:FindFirstChild("2") then   -- 大勢の人。みな同じ形なので、骨の計算は1つの姿勢につき1回で済ませる
		local one = f["1"] local c = one:GetAttribute("Center") * S local e = { list = {}, at = c - REST.P * S, rigid = one:GetAttribute("Rigid"), c = CF(c), inv = {}, used = 0, last = 0 }
		for i = 1, #f:GetChildren() do local p, b = f[tostring(i)], {} for _, q in p:GetChildren() do if q:IsA("Bone") then b[table.find(BONE, q.Name)] = q end end e.list[i] = { p, b } end
		for _, q in one:GetChildren() do if q:IsA("Bone") then e.inv[table.find(BONE, q.Name)] = (CF(c):Inverse() * CF(REST[q.Name] * S)):Inverse() end end
		crowd[f.Name] = e
	else who[f.Name] = gather({ ["1"] = f }, 1)[1] end
end
for _, n in SPOTS do local f = INMU:FindFirstChild(called(n)) if f then for _, m in f:GetDescendants() do if m:GetAttribute("Prop") then
	local l = { stay = m:GetAttribute("Prop") == "stay" } for _, p in m:GetDescendants() do if p:IsA("BasePart") then l[#l + 1] = { p, p:GetAttribute("Home") } end end props[n .. "." .. m.Name] = l
end end end end

-- ───── 1コマを組む道具 ─────
local parts, places, root, spotName, eye, fov, seen, was, used, wasUsed, lens = {}, {}, CF(), "", CF(), 40, {}, {}, {}, {}, nil
local flash, mist, soak = 0, 0, 0   -- 白く光る強さ／画面全体の暗さ（1で真っ黒）／王の顔のぬれ具合
local function put1(me, cf) for _, l in { me.hard, me.soft } do for _, q in l do parts[#parts + 1], places[#places + 1] = q[1], cf end end end
local function stop(x, z, yaw, y) return CF(V(x, y or 0, z) * S) * A(0, (yaw or 0) * D, 0) end
local HERO = { c3 = true, king = true, yoke = true }   -- 青いスーツの人と、王と、横木を背負う人は、MV では同じ人（主役）
local star, trace   -- センターを自分の人形にさせる関数（ゲームだけ。骨の手を書きかえる）／動きを調べるときの記録
local clear   -- 歩くときだけ使う関数。人の立つ所を受け取って、立つ所と、すけさせる濃さを返す。solo は、1人の人
local marks, whose = {}, nil   -- 歩くときに出ている人 { 人, 立つ所, 骨, いる場所 }。パイが当たったかを調べる／いま組んでいる場所
--- 近い2つの場面に同じ人が出るときの、もう1人。歩くときだけ使う
local function twin(name)
	local n = name .. "+" if not who[n] then local f = CAST[name]:Clone() f.Name, f.Parent = n, CAST who[n] = gather({ ["1"] = f }, 1)[1] end
	return seen[n] and twin(n) or n
end
--- 人を、want の濃さまで少しずつすけさせる（0 で元どおり）。MV では、すぐに元どおりにする
local function fade(me, want)
	local was = me.thin or 0 if was == want then return end me.thin = clear and was + clamp(want - was, -.08, .08) or want
	if not me.all then me.all = { me[1] } for _, l in { me.hard or {}, me.soft or {} } do for _, q in l do me.all[#me.all + 1] = q[1] for _, d in q[1]:GetChildren() do if d:IsA("Decal") then me.all[#me.all + 1] = d end end end end end
	for _, p in me.all do p.LocalTransparencyModifier = me.thin end
end
--- 人を置く。s は形（stand の表）か、できた骨の並び。grab は、自分の人形が演じるときの、手の合わせ方
local function act(name, cf, s, mouth, grab)
	if clear and seen[name] then name = twin(name) end
	local me, B = who[name], s.f and rig2(s) or s if star and HERO[name] and star(root * cf, B, nil, grab, mouth, name) ~= false then return end fade(me, clear and select(2, clear(root * cf, true)) or 0)
	if trace then trace[name] = { root * cf, B } end seen[name] = true fit(me, B, root * cf, parts, places) if clear then marks[#marks + 1] = { me, root * cf, B, whose, name } end
	express(me, mouth)
end
local cache = setmetatable({}, { __mode = "k" })
local CUB = {} for j, y in { [1] = .18, [2] = .25, [3] = .40, [8] = .18, [14] = .18 } do CUB[j] = CF(0, y * S, j == 3 and -.045 * S or 0) end   -- くまには骨が無いので、パイの当たりを調べる所を決めておく
local function mob(name, cf, B)
	local e = crowd[name] local q = e.list[e.used + 1] if not q then return end e.used += 1 cf = root * cf local thin = 0 if clear then cf, thin = clear(cf) end fade(q, thin)
	local K = e.rigid and CUB or B if clear and name ~= "jeans" then marks[#marks + 1] = { q, cf, K, whose } end if q.cream then parts[#parts + 1], places[#places + 1] = q.cream[1], cf * K[3] * q.cream[3] end
	if e.rigid then parts[#parts + 1], places[#places + 1] = q[1], cf * e.c return end
	parts[#parts + 1], places[#places + 1] = q[1], cf * CF(B[1].Position + e.at)
	local k = cache[B] if not k then k = {} cache[B] = k end
	local T = k[name] if not T then T = {} local inv = CF(B[1].Position + e.at):Inverse() for b, m in e.inv do T[b] = m * inv * B[b] end k[name] = T end
	for b, o in q[2] do o.Transform = T[b] end
end
local function prop(name, cf) name = spotName .. "." .. name used[name] = true for _, q in ipairs(props[name]) do parts[#parts + 1], places[#places + 1] = q[1], cf and root * cf * q[2] or root * q[2] end end
--- 手に持つ物。side の手のひらに、物の縦（+y）を親指の側へ向けて置く。B は rig2 の骨。B.big は、自分の人形の手が役の手より大きいぶん（studs）
local function hold(name, cf, B, side, out, fwd, tilt) prop(name, cf * B[side == "L" and 6 or 12] * CF(V((side == "L" and -1 or 1) * (out or .045), -(fwd or .10), 0) * S) * CF(0, 0, B.big or 0) * A(PI / 2, 0, 0) * (tilt or CF())) end
--- 手の行き先。場所の中の点 v（m）を、cf に立つ人から見た形にする
local function near(cf, v, k) local p = cf:PointToObjectSpace(v * S) / S return { p.X, p.Y, p.Z, k or 1 } end
--- 小道具の部品を、1つずつ f(番号) の CFrame に置く。f が nil を返した物は、しまう
local function each(name, f) name = spotName .. "." .. name used[name] = true for i, q in ipairs(props[name]) do local cf = f(i, q[1]) parts[#parts + 1], places[#places + 1] = q[1], cf and root * cf or AWAY end end
--- 1本の円柱を、a から b まで（場所の中の m）に伸ばして置く
local function span(name, a, b)
	name = spotName .. "." .. name used[name] = true local p, d = props[name][1][1], (b - a) * S p.Size = V(math.max(.05, d.Magnitude), p.Size.Y, p.Size.Z)
	parts[#parts + 1], places[#places + 1] = p, root * CFrame.lookAt((a + b) / 2 * S, b * S, math.abs(d.Unit.Y) > .99 and Vector3.xAxis or Vector3.yAxis) * A(0, PI / 2, 0)
end
--- 拍に合わせて、体をゆらす
local function groove(s, t, k) local b = t * BPS s.p[2] -= .04 * k * (.5 + .5 * cos(b * 2 * PI)) s.p[1] += .03 * k * sin(b * PI) s.c[3] += 5 * k * sin(b * PI) s.r[3] -= 3 * k * sin(b * PI) return s end
--- カメラ。v = { 目の x, y, z, 見る先の x, y, z, 縦の画角 }。near は、ピントの合う深さ（m）。blur は、うしろのぼけの強さ。still なら、主役が自分の人形でも、頭の高さに合わせて動かさない（主役が横切る所と、足もとの大写し）
local function view(v, near, blur, still) local a, b = V(v[1], v[2], v[3]) * S, V(v[4], v[5], v[6]) * S eye, fov = root * CFrame.lookAt(a, b), v[7] lens = { near and near * S or (b - a).Magnitude, blur or 0, still = still } end
--- 口。8分音符ごとに、開き方を変える
local function lip(t, on) if on == false then return "shut" end local k = floor(t * BPS * 2) local r = noise(k * .61 + .3, k * .17, 4) + .16 * sin(t * BPS * 4 * PI) return r > .08 and "wide" or r > -.22 and "half" or "shut" end
local function pulse(t) local b = t * BPS % 1 return math.exp(-b * 4) end   -- 拍の頭で1、すぐ下がる
local function shake(t, k) return noise(t * 1.3, 1) * k, noise(t * 1.7, 9) * k end

-- 大勢の人の、くり返す動き。u は回り数
local CHEER = loop(20, function(u) local w = sin(u * 2 * PI) return stand { p = { 0, .93 - .035 * math.abs(w), 0 }, c = { 0, -4, 4 * w }, h = { 0, -6, 0 }, aL = { .06 + .10 * w, .44, .06, 1, 0, .3, .1 * w, 1, 0, -.9, 0, .4, .2, .2, .15 }, aR = { .06 - .10 * w, .44, .06, 1, 0, .3, -.1 * w, 1, 0, -.9, 0, .4, .2, .2, .15 } } end)
local CLAP = loop(12, function(u) local k = .5 + .5 * cos(u * 2 * PI) local a = {} for i = 1, 15 do a[i] = lerp(ARM.clapA[i], ARM.clapB[i], k) end a[1] -= .02 * (1 - k) return stand { a = a, p = { 0, .93 - .008 * k, 0 }, c = { 0, 4, 0 }, h = { 0, -3, 0 } } end)
local PUMP = loop(20, function(u) local w = .5 + .5 * cos(u * 2 * PI) return stand { p = { 0, .90 + .03 * w, 0 }, c = { 8, 0, 0 }, aR = { .10 - .04 * w, .24 + .26 * w, .16, 1, -.3 * (1 - w), .1, 0, 1, 0, -1, 0, .1, 1, .2, 0 }, aL = ARM.idle } end)
local SQUAT = loop(20, function(u) local w, side = .5 + .5 * cos(u * 4 * PI), sin(u * 2 * PI) return stand { a = "head", p = { .05 * side, .80 - .08 * w, 0 }, c = { 0, 6, 4 * side }, r = { 0, 4, -2 * side }, L = { .24, 0, 0 }, R = { -.24, 0, 0 }, Lt = { 38, 0 }, Rt = { 38, 0 }, k = { 34, 34 } } end)
local IDLE = loop(16, function(u) local w = sin(u * 2 * PI) return stand { p = { .008 * w, .932, 0 }, c = { 3 * w, 3, 0 }, h = { 5 * w, 0, 0 } } end)
local DASH = loop(16, function(u) local s = walk(stand { p = { 0, .90, 0 }, r = { 0, 12, 0 }, aL = { .06, -.22, .10, .4, -.2, -.9, 0, -.3, .95, .1, .7, .4, .8, .4, 0 }, aR = { .06, -.22, .10, .4, -.2, -.9, 0, -.3, .95, .1, .7, .4, .8, .4, 0 } }, u, .62) return s end)
--- 両手で持つ物。左右の手首のまん中に、水平に置く
local function carry(name, cf, B, up, fwd) prop(name, CF(cf * ((B[6].Position + B[12].Position) / 2) + V(0, (up or 0) * S + (B.big or 0), 0)) * cf.Rotation * CF(0, 0, (fwd or 0) * S)) end
--- 立つ所の違う2つの形を、同じ座標にそろえて混ぜる
local function blend(a, X, b, Y, k) local P, Q = table.clone(X), table.clone(Y) for i = 1, 15 do P[i], Q[i] = a * X[i], b * Y[i] end return mix(P, Q, k) end
--- ひざ立ち
local KNEEL = stand { p = { 0, .50, 0 }, L = { .11, 0, -.40 }, R = { -.11, 0, -.40 }, Lt = { 6, -165 }, Rt = { 6, -165 }, k = { 6, 6 } }
--- 衣の人の、歌う口
local function rap(t) local m = lip(t) return m == "wide" and "open" or m == "half" and "talk" or nil end
--- 王。冠は別の部品なので、骨をそろえて置く。lift（m）だけ頭から離せる
local function king(cf, s, mouth, lift)
	local B = s.f and rig2(s) or s act("king", cf, B, mouth, { [6] = { s.wL and s.wL[4] or 0, s.wL and s.wL[5] or -1 }, [12] = { s.wR and s.wR[4] or 0, s.wR and s.wR[5] or -1 } }) if lift ~= false then local C = table.clone(B) C[3] = B[3] * CF(V(0, lift or 0, 0) * S) act("crown", cf, C) end
	if soak ~= who.king.wet then who.king.wet = soak for _, q in who.king.hard do if q[1].Name == "Head" then who.king.skin = who.king.skin or q[1].Color q[1].Color = who.king.skin:Lerp(rgb(226, 132, 28), soak) end end end
	return B
end
--- 王の頭のまわりの所（場所の中の m）。v は、役の頭のまん中から見た位置
local function crest(cf, B, v) return (cf * B[3] * (v * (who.crown.size or 1) * S)) / S end
--- 決まった並びの人をまとめて出す。列は { 種類, x, z, 向き, 動き, 速さ(回/拍), ずれ }
local function gang(list, t) for i, q in list do mob(q[1], stop(q[2], q[3], q[4], q[8]), q[5](t * BPS * q[6] + (q[7] or i * .37))) end end

--- サビの踊り。作ってある踊りの i 人目（3がセンター）を、name に cf の所で踊らせる。3回のサビは同じ振り付け
local STAGE = { { -1.90, -2.34, 14 }, { -.87, -1.42, 8 }, { 0, 0, 0 }, { .82, -1.38, -7 }, { 1.88, -2.30, -14 } }
local function beatOf(t) local from = SONG[1] for _, s in SONG do if t >= s - 1 then from = s end end return math.max(0, (t - from) * BPS) end
-- 元の30秒は、カットのたびに立ち位置が少し飛ぶ。通しではカットの場所が違うので、飛ぶ分を前後10コマに分けてすべらせる
local SLIDE = {} for i = 1, 5 do SLIDE[i] = {} for _, c in meta.cuts do local d = (bones(reader("free", c), i)[1].Position - bones(reader("free", c - 1), i)[1].Position) / S SLIDE[i][#SLIDE[i] + 1] = { c - .5, d.X, d.Z } end end
local function slide(f, i) local x, z = 0, 0 for _, q in SLIDE[i] do local u = f - q[1] local m = math.abs(u) local k = m < .5 and u or m < 10.5 and math.sign(u) * .5 * smooth((10.5 - m) / 10) or 0 x -= q[2] * k z -= q[3] * k end return CF(V(x, 0, z) * S) end
--- 踊りの i 人目の、立つ所と骨。pinned は、踊りながら動く位置も止める
local function step(t, i, cf, pinned) local f = frame(beatOf(t)) local q, B = STAGE[i], bones(reader("free", f), i) if pinned then return cf * stop(B[1].X / S, B[1].Z / S, q[3]):Inverse(), B end return cf * stop(q[1], q[2], q[3]):Inverse() * slide(f, i), B end
local function chorus(name, t, i, cf, mouth, pinned) local at, B = step(t, i, cf, pinned) act(name, at, B, mouth) end

-- 布（ジーンズ）を振る人
local KINDS = { "mobA", "mobD", "mobC", "mobE", "mobF", "mobB", "mobD", "mobA", "mobE" }
local WAVE = loop(20, function(u) local a = u * 2 * PI return stand { p = { .03 * sin(a), .925, 0 }, c = { 0, -5, 4 * sin(a) }, h = { 0, -7, 0 }, aR = { .08 + .10 * sin(a), .46, .10 + .06 * cos(a), 1, 0, .3, 0, 1, 0, -.9, 0, .4, 1, .2, 0 }, aL = ARM.idle } end)
local BOW = loop(20, function(u) local k = u / .95 return stand { r = { 0, 34 * k, 0 }, c = { 0, 3 + 46 * k, 0 }, h = { 0, 14 * k, 0 }, p = { 0, .93 - .03 * k, -.14 * k }, aL = { .06, -.44 - .04 * k, .06, .3, 0, -.8, 0, -1, .1, 0, .1, 1, .4, .1, 0 }, aR = { .06, -.44 - .04 * k, .06, .3, 0, -.8, 0, -1, .1, 0, .1, 1, .4, .1, 0 } } end)
--- 布を回しながら振る人。布は右手から外へのびる
local function cloth(cf, at, turn, droop) mob("jeans", cf * CF(at * S) * A(0, turn, 0) * A(-(droop or 1.3), 0, 0)) end
local function waver(q, t, bow) local cf, u = stop(q[2], q[3], q[4], q[8]), t * BPS * q[5] + q[6]
	local B = bow and bow > .02 and BOW(bow * .95) or WAVE(u) mob(q[1], cf, B) if q[7] then cloth(cf, B[12].Position / S + V(0, bow and -.04 or .07, .02), u * 2 * PI + q[6] * 5, bow and bow > .5 and .1 or 1.25 + .15 * sin(u * 9)) end end
--- 布だけ。手前を横切る物。list は { x, y, z, 速さ, ずれ }
local function flying(list, t) for _, q in list do local u = t * BPS * .5 * (q[4] or 1) + (q[5] or 0) cloth(stop(q[1] + .22 * sin(u * 2 * PI), q[3] + .12 * cos(u * 2 * PI), 0), V(0, q[2] + .05 * sin(u * 7), 0), u * 2 * PI, 1.35) end end

local STILL = { Density = 0, Offset = 0, Color = rgb(120, 116, 110), Decay = rgb(100, 96, 90), Glare = 0, Haze = 0 }
--- 日の入らない部屋の光
local function indoors(exposure, ambient, tint, contrast, sat) return { Lighting = { ClockTime = 0, GeographicLatitude = 40, Brightness = 0, ExposureCompensation = exposure, Ambient = ambient, OutdoorAmbient = ambient, ColorShift_Top = rgb(255, 246, 232), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .3 }, Atmosphere = STILL, ColorCorrectionEffect = { Contrast = contrast, Saturation = sat, Brightness = 0, TintColor = tint }, BloomEffect = { Intensity = .4, Size = 26, Threshold = 1.4 } } end

local CUTS = {}
local function cut(from, place, f, light) CUTS[#CUTS + 1] = { from, place, f, light } end   -- light は、場所と違う光を使うときの MOOD の名前
