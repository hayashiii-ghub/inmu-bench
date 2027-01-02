-- 食堂の9人: 食卓の5人（左から順）、料理人、給仕3人。頭・髪・手は屋上の5人から写し、服は骨ごとの曲がらない部品で作る
local crew, FELT = workspace.INMU.Crew, M.Plaster   -- ざらっとした、つやのない布に見える
home = folder("Folk")
local WHITE = Color3.new(1, 1, 1)
local function hex(s) return Color3.fromHex(s) end
--- 筒。tube より縦を細かく割り、しわを彫れるようにする
local function loft(T, cx, n, seg, k, warp)
	return new():grid(seg, (#T - 1) * k, function(u, v)
		local y, hw, hd, cz = row(T, v * (#T - 1)) local a = u * 2 * PI
		local w = warp and hw > .03 and warp(a, y) or 0
		return V(cx + bend(sin(a), n) * (hw + w), y, (cz or 0) + bend(cos(a), n) * (hd + w))
	end, nil, true)
end
local function add(f, bone, p, name)
	p.Name = name or "Bit" p:SetAttribute("Bone", bone) p:SetAttribute("Offset", CF((p:GetAttribute("Center") - REST[bone]) * S)) p.Parent = f
	return p
end
--- 布の絵。paint(点) が、その場所の色を返す
local function dye(p, at, tint, w, h)
	p.TextureContent = fixed(picture(w or 256, h or 256, function(i, j) local c = tint(at((i + .5) / (w or 256), (j + .5) / (h or 256))) return c.R * 255, c.G * 255, c.B * 255 end)) p.Color = WHITE
	return p
end

-- ───── 服の形 ─────
local folds = function(k, d) return function(a, y) return d * sin(a * k + noise(a, y * 3, 1) * 2) end end
local TORSO = { { 1.494, .055, .052 }, { 1.488, .100, .076 }, { 1.472, .160, .098 }, { 1.448, .200, .114 }, { 1.40, .214, .126 }, { 1.30, .215, .138 }, { 1.20, .209, .142 }, { 1.10, .205, .143 }, { 1.03, .206, .143 }, { .990, .196, .134 }, { .985, 0, 0 } }
local function torsoAt(u, v) local y, hw, hd = row(TORSO, v * (#TORSO - 1)) local a = u * 2 * PI return V(bend(sin(a), 3.4) * hw, y, bend(cos(a), 3.4) * hd) end
local torso = loft(TORSO, 0, 3.4, 72, 2, function(a, y) return y < 1.42 and .0035 * sin(a * 9 + noise(a, y * 4, 3) * 3) or 0 end)
local hips = loft({ { 1.06, 0, 0 }, { 1.058, .19, .125 }, { 1.0, .204, .143 }, { .92, .215, .150 }, { .86, .216, .152 }, { .80, .205, .145 }, { .79, 0, 0 } }, 0, 3.4, 48, 1)
local LIMB = {}
for s, g in { L = 1, R = -1 } do
	LIMB["Up" .. s] = { "S" .. s, loft({ { 1.485, 0, 0 }, { 1.483, .032, .036 }, { 1.472, .056, .062 }, { 1.448, .074, .079 }, { 1.40, .082, .085 }, { 1.26, .080, .083 }, { 1.15, .078, .081 }, { 1.105, .070, .074 }, { 1.088, .040, .044 }, { 1.087, 0, 0 } }, .245 * g, 2.8, 32, 2, folds(5, .003)) }
	LIMB["Fore" .. s] = { "E" .. s, loft({ { 1.205, 0, 0 }, { 1.203, .040, .044 }, { 1.185, .068, .072 }, { 1.141, .078, .081 }, { 1.05, .076, .080 }, { .95, .079, .085 }, { .902, .081, .088 }, { .898, .074, .081 }, { .93, .045, .050 } }, .245 * g, 2.8, 32, 2, folds(5, .003)) }
	LIMB["Lap" .. s] = { "J" .. s, loft({ { .985, 0, 0 }, { .982, .06, .07 }, { .945, .100, .118 }, { .80, .114, .128 }, { .65, .114, .128 }, { .53, .112, .124 }, { .465, .104, .114 }, { .435, .06, .07 }, { .434, 0, 0 } }, .095 * g, 2.8, 32, 2, folds(6, .003)) }
	LIMB["Hem" .. s] = { "K" .. s, loft({ { .592, 0, 0 }, { .590, .06, .07 }, { .555, .100, .112 }, { .48, .108, .120 }, { .35, .110, .126 }, { .215, .118, .138 }, { .210, .110, .130 }, { .26, .05, .06 } }, .095 * g, 2.8, 32, 2, folds(8, .004)) }
	LIMB["Shin" .. s] = { "K" .. s, loft({ { .34, .044, .050 }, { .20, .038, .043 }, { .07, .034, .040 }, { .05, .034, .040 } }, .095 * g, 2.2, 20, 1) }
	LIMB["Leg" .. s] = { "J" .. s, loft({ { .99, 0, 0 }, { .985, .07, .08 }, { .90, .088, .104 }, { .68, .084, .094 }, { .52, .079, .085 }, { .45, .07, .076 }, { .44, 0, 0 } }, .095 * g, 3.4, 28, 1) }
	LIMB["Calf" .. s] = { "K" .. s, loft({ { .585, 0, 0 }, { .58, .06, .066 }, { .52, .079, .085 }, { .30, .080, .086 }, { .08, .086, .092 }, { .075, 0, 0 } }, .095 * g, 3.4, 28, 1) }
end
local CREW = { Palm = true, Near = true, Tip = true, Thumb = true }
local function person(i, who)
	local f = Instance.new("Model") f.Name = tostring(i) f.Parent = home
	local src, skin = crew[tostring(who.hair)], hex(who.skin)
	for _, p in src:GetChildren() do
		local n = p.Name:match("^(%a+)[LR]$")
		if CREW[n] or p.Name == "Head" or p.Name == "Hair" then local q = p:Clone() if p.Name ~= "Hair" then q.Color = skin elseif who.hairColor then q.Color = hex(who.hairColor) end q.Parent = f end
	end
	add(f, "C", loft({ { 1.56, .052, .052 }, { 1.45, .058, .058 } }, 0, 2, 24, 1):done(M.SmoothPlastic, skin))
	add(f, "C", dye(torso:done(i == 6 and M.SmoothPlastic or FELT, WHITE), torsoAt, who.top))
	for _, s in { "L", "R" } do
		for _, n in { "Up", "Fore" } do local q = LIMB[n .. s] add(f, q[1], q[2]:done(i == 6 and M.SmoothPlastic or FELT, hex(who.sleeve))) end
	end
	return f, skin
end
local function seated(f, robe, hem, skin)
	add(f, "P", hips:done(FELT, hex(robe)))
	for s in { L = 1, R = -1 } do
		for _, n in { "Lap", "Hem", "Shin" } do local q = LIMB[n .. s] add(f, q[1], q[2]:done(n == "Shin" and M.SmoothPlastic or FELT, n == "Shin" and skin or hex(n == "Hem" and hem or robe))) end
		local foot = crew["1"]["Shoe" .. s]:Clone() foot.Color, foot.Reflectance, foot.Name, foot.Parent = skin, 0, "Bit", f
	end
end
--- 飾り。形は、その骨から見た位置で作る
local function extra(f, bone, m, color, mat, props) local p = m:done(mat or M.SmoothPlastic, color, props) p.Name = "Bit" p:SetAttribute("Bone", bone) p:SetAttribute("Offset", CF(p:GetAttribute("Center") * S)) p.Parent = f return p end
local function ring(y, hw, hd, r, n) local pts = {} for k = 0, 48 do local a = k / 48 * 2 * PI pts[#pts + 1] = V(bend(sin(a), n or 2.6) * hw, y, bend(cos(a), n or 2.6) * hd) end return new():cord(pts, r) end
local function sandals(f, color, dark)
	for _, s in { "L", "R" } do
		extra(f, "A" .. s, loft({ { -.066, .052, .154, .060 }, { -.096, .055, .160, .060 }, { -.098, 0, 0, .060 } }, 0, 2.8, 32, 1), hex(dark or color))
		for _, z in { .02, .10 } do extra(f, "A" .. s, loft({ { z == .02 and .012 or -.014, .049, .016, z }, { -.070, .054, .018, z } }, 0, 4, 24, 1), hex(color)) end
	end
end

-- ───── 模様 ─────
local function shade(c, k) return Color3.new(clamp(c.R * k, 0, 1), clamp(c.G * k, 0, 1), clamp(c.B * k, 0, 1)) end
local function weave(p) return 1 + .05 * noise(p.X * 40, p.Y * 40, p.Z * 40) + .06 * noise(p.X * 7, p.Y * 7, p.Z * 7 + 3) end
local function plain(c) c = hex(c) return function(p) return shade(c, weave(p)) end end
local TOP = {
	plain("4a3c55"),
	function(p) local d = (p.Y - 1.25) + 1.0 * p.X local on = p.Z > -.02 and math.abs(d) < .085 return shade(on and hex("c47a34") or hex("a03c2c"), weave(p) * ((on and math.abs(d) > .076) and .7 or 1)) end,
	function(p) if p.X > .035 then return shade(hex("2f6f9e"), weave(p) * (.90 + .16 * sin(p.X * 150))) end return shade(hex("8a3a46"), weave(p) * (p.X > .028 and .6 or 1)) end,
	function(p) if p.X > .075 then return shade(hex("8e322e"), weave(p) * (.90 + .16 * sin(p.X * 170))) end return shade(hex("57483e"), weave(p) * ((p.X > .068 or math.abs(p.X) < .004 and p.Y > 1.36 and p.Z > 0) and .55 or 1)) end,
	function(p)
		if p.Z > 0 and math.abs(p.X) < .088 then return shade(hex("dc8a50"), weave(p) * (.93 + .10 * sin(p.X * 130)) * (math.abs(p.X) > .080 and .6 or 1)) end
		local leaf = p.Z > 0 and p.Y > 1.22 and noise(p.X * 34, p.Y * 34, 7) + .5 * noise(p.X * 70, p.Y * 70, 2) > .22
		return leaf and hex("d2aa50") or shade(hex("2c6a72"), weave(p))
	end,
	function(p)   -- 料理人の上着。合わせの線と、2列のボタン
		local k = weave(p) ^ .4 local c = hex("f4f7fa") if p.Z < 0 then return shade(c, k) end
		if math.abs(p.X - .066 - (p.Y - 1.2) * .06) < .0022 then return shade(c, .72) end
		for _, x in { -.052, .044 } do for y = 1.12, 1.41, .075 do local d = math.sqrt((p.X - x) ^ 2 + (p.Y - y) ^ 2) if d < .0105 then return shade(hex("c9ced4"), d > .008 and .7 or 1.05 - (p.Y - y < 0 and .12 or 0)) elseif (p.X - x - .003) ^ 2 + (p.Y - y + .004) ^ 2 < .00013 then return shade(c, .86) end end end
		return shade(c, k)
	end,
}
for k = 7, 9 do TOP[k] = plain(({ "e0d2b2", "dccaa8", "e0d2b2" })[k - 6]) end

-- ───── 顔 ─────
local CALM = {
	FACE[1], FACE[2], eyes { inn = -.002, out = .002, brow = .0060, { "line", -.018, -.061, .018, -.061, r = .0028, c = LIP } }, FACE[4], FACE[5],
	eyes { inn = -.010, out = .004, brow = .0062, hair = { 44, 32, 28 }, { "line", -.024, -.060, .022, -.054, r = .0030, arc = .004, c = LIP } },
	eyes { hair = { 90, 72, 60 }, { "line", -.014, -.060, .014, -.060, r = .0026, c = LIP } },
}
local function laughing(brow)
	local l = {}
	for _, g in { 1, -1 } do
		l[#l + 1] = { "line", g * .028, -.004, g * .066, -.004, r = .0042, arc = -.013, taper = .3, c = INK }
		l[#l + 1] = { "line", g * .026, .042, g * .072, .044, r = .0050, taper = .35, arc = -.008, c = brow or INK }
	end
	for _, q in { { "oval", 0, -.066, .036, .032, c = { 92, 22, 28 }, top = -.046 }, { "oval", 0, -.088, .022, .012, c = { 222, 104, 106 } }, { "line", -.026, -.050, .026, -.050, r = .0046, taper = .1, c = { 252, 250, 246 } } } do l[#l + 1] = q end
	return l
end
local function faces(f, i)
	mask(f, "Face", .105, -.120, ARC, .0012, 256, 208, CALM[math.min(i, 7)]):SetAttribute("Face", "calm")
	local p = mask(f, "Laugh", .105, -.120, ARC, .0014, 256, 208, laughing(i == 2 and { 60, 38, 32 } or i == 4 and { 92, 74, 64 })) p:SetAttribute("Face", "laugh") p.Decal.Transparency = .99   -- 完全に透明な絵は、プレイに持ち越されない
end

-- ───── 9人 ─────
local WHO = {
	{ hair = 1, skin = "c39480", sleeve = "8093a4" },
	{ hair = 2, skin = "cd9684", sleeve = "ded2ba" },
	{ hair = 3, skin = "d29c86", sleeve = "ece0cc" },
	{ hair = 4, skin = "cc9880", sleeve = "d8ae7e" },
	{ hair = 5, skin = "c89c88", sleeve = "dcdeb8" },
	{ hair = 4, hairColor = "1e1a1a", skin = "c09480", sleeve = "f2f5f8" },
	{ hair = 4, hairColor = "d8cbb0", skin = "b8927c", sleeve = "e0d2b2" },
	{ hair = 4, hairColor = "dccfb4", skin = "ba947e", sleeve = "dccaa8" },
	{ hair = 4, hairColor = "d8cbb0", skin = "b8927c", sleeve = "e0d2b2" },
}
for i, w in WHO do w.top = TOP[i] end
local ROBE = { { "4c3a5e", "6a809a" }, { "52201e", "6b5a48" }, { "5a2224", "4a3a34" }, { "57483e", "57483e" }, { "b06c48", "2c6a72" } }
for i, w in WHO do
	local f, skin = person(i, w)
	faces(f, i)
	if i <= 5 then seated(f, ROBE[i][1], ROBE[i][2], skin) sandals(f, "3a2a22", i == 4 and "46504a" or "2e2420") end
	if i == 1 then   -- 緑の肩掛け
		add(f, "C", loft({ { 1.520, .070, .066 }, { 1.522, .086, .080 }, { 1.500, .120, .100 }, { 1.478, .205, .138 }, { 1.43, .285, .165 }, { 1.36, .318, .180 }, { 1.27, .322, .186 }, { 1.19, .312, .184 }, { 1.186, .295, .170 }, { 1.27, .29, .16 } }, 0, 2.6, 64, 3, function(a, y) return y < 1.47 and .008 * sin(a * 11 + noise(a * 2, y * 5, 2) * 3) * smooth((1.47 - y) / .1) or 0 end):done(FELT, hex("7d8b72")))
		add(f, "C", ring(1.512, .088, .084, .022):done(FELT, hex("74826a")))
	elseif i == 2 or i == 3 then add(f, "C", ring(1.488, .080, .070, .011):done(M.SmoothPlastic, hex("ece2ce")))
	elseif i == 5 then   -- 木の椀の帽子
		extra(f, "H", loft({ { .232, 0, 0 }, { .230, .050, .050 }, { .218, .098, .098 }, { .190, .140, .140 }, { .150, .164, .164 }, { .112, .174, .174 }, { .092, .177, .177 }, { .086, .172, .172 }, { .10, .15, .15 } }, 0, 2.25, 48, 2), hex("a86c36"), M.Wood)
	end
	if i == 2 then local p = extra(f, "WL", loft({ { .050, 0, 0 }, { .049, .044, .010 }, { 0, .052, .011 }, { -.049, .044, .010 }, { -.050, 0, 0 } }, 0, 3, 28, 1), hex("ecd29c")) p.Name = "Bread" p:SetAttribute("Offset", CF(V(-.02, -.15, .05) * S) * A(0, .5, 0)) end
	if i == 6 then
		for _, g in { 1, -1 } do local ear = loft({ { .036, 0, 0 }, { .028, .010, .016 }, { .006, .013, .023 }, { -.018, .010, .016 }, { -.030, 0, 0 } }, .146 * g, 2, 14, 2) extra(f, "H", ear, skin) end
		local coat, cloth = hex("f2f5f8"), hex("e6e9ed")
		add(f, "C", loft({ { 1.545, .072, .070 }, { 1.547, .078, .076 }, { 1.500, .086, .082 }, { 1.480, .092, .084 } }, 0, 2.4, 40, 1):done(M.SmoothPlastic, coat, { DoubleSided = true }))
		-- 前掛け。うしろの片側が開いていて、黒いズボンが見える
		local T = { { 1.05, .206, .146 }, { .98, .218, .158 }, { .85, .236, .178 }, { .60, .262, .220 }, { .35, .284, .248 }, { .17, .298, .264 } }   -- すそは、前に出した足のすねが入る広さ
		add(f, "P", new():grid(64, 20, function(u, v) local y, hw, hd = row(T, v * (#T - 1)) local a = -2.5 + u * 5.2 local w = .006 * sin(a * 7 + noise(a, y * 2, 4) * 2) * v return V(bend(sin(a), 2.8) * (hw + w), y, bend(cos(a), 2.8) * (hd + w)) end):done(M.SmoothPlastic, cloth, { DoubleSided = true }))
		for _, y in { 1.035, 1.012, .990 } do add(f, "P", ring(y, .212, .153, .013, 2.8):done(M.SmoothPlastic, cloth)) end
		local under = hips:done(M.SmoothPlastic, hex("1c1c20")) under.Size *= V(.9, 1, .88) add(f, "P", under)   -- 前掛けの腰から、はみ出さないように
		for _, s in { "L", "R" } do
			for _, n in { "Leg", "Calf" } do local q = LIMB[n .. s] add(f, q[1], q[2]:done(M.SmoothPlastic, hex("1c1c20"))) end
			crew["1"]["Shoe" .. s]:Clone().Parent = f
			add(f, "E" .. s, loft({ { .992, .084, .090 }, { .990, .092, .098 }, { .900, .094, .102 }, { .893, .088, .096 }, { .93, .06, .066 } }, s == "L" and .245 or -.245, 2.8, 32, 1):done(M.SmoothPlastic, coat))
		end
		-- 高い帽子。上へ広がる布に、たてのひだ
		local HAT = { { .452, 0, 0, -.012 }, { .450, .060, .060, -.012 }, { .438, .130, .130, -.012 }, { .410, .176, .176, -.010 }, { .370, .186, .186, -.008 }, { .300, .178, .178, -.005 }, { .215, .164, .164, 0 }, { .205, .158, .158, 0 }, { .200, .161, .161, 0 }, { .090, .158, .158, 0 }, { .084, .152, .152, 0 }, { .10, .14, .14, 0 } }
		extra(f, "H", loft(HAT, 0, 2.2, 132, 3, function(a, y) return y > .21 and .0055 * (math.abs(sin(a * 11)) ^ .5 * 2 - 1.2) * smooth((y - .21) / .06) * (1 - smooth((y - .40) / .045)) or 0 end), hex("f6f8fb"))
	elseif i >= 7 then
		add(f, "P", loft({ { 1.06, 0, 0 }, { 1.058, .196, .134 }, { .98, .212, .152 }, { .80, .228, .176 }, { .50, .242, .196 }, { .20, .258, .214 }, { .11, .264, .220 }, { .105, .25, .205 }, { .16, .20, .16 } }, 0, 2.6, 64, 4, function(a, y) return .007 * sin(a * 8 + noise(a, y * 2, i) * 2) * smooth((1.0 - y) / .3) end):done(FELT, hex(w.sleeve)))
		add(f, "P", ring(1.03, .214, .150, .014, 2.8):done(M.SmoothPlastic, hex("6e5038")))
		for _, s in { "L", "R" } do local foot = crew["1"]["Shoe" .. s]:Clone() foot.Color, foot.Reflectance, foot.Name, foot.Parent = skin, 0, "Bit", f end sandals(f, "3a2a22")
		-- 頭巾: 髪の形をひとまわり大きくした布と、うしろへ垂れる端
		for _, p in f:GetChildren() do if p.Name == "Hair" then p.Size *= 1.05 end end
		extra(f, "H", loft({ { .075, .02, .012, -.158 }, { .05, .034, .018, -.168 }, { -.08, .046, .016, -.190 }, { -.20, .058, .012, -.196 }, { -.205, 0, 0, -.196 } }, 0, 2.6, 20, 2), hex(w.hairColor))
		extra(f, "H", ring(.062, .156, .156, .012, 2.25), hex(w.hairColor))
	end
	task.wait()
end
for _, p in home:GetDescendants() do if p:IsA("BasePart") then p.CanCollide, p.CanQuery, p.CanTouch = false, false, false end end
assert(#home:GetChildren() == 9, "9人のほかに部品が残っている")
local parts, places, at = {}, {}, reader("hall", 27)
for i, me in gather(home, 9) do fit(me, bones(at, i), HALL, parts, places) end
move(parts, places)
-- パイの当たりを見る、見えない箱
for i = 1, 9 do
	local B, f = bones(at, i), home[tostring(i)] local hip, head = (HALL * B[1]).Position, (HALL * B[3]).Position
	for _, q in { { head, V(1.15, 1.2, 1.15) }, { (hip + head) / 2 - V(0, .4, 0), V(1.6, (head - hip).Magnitude, 1.3) } } do local p = Instance.new("Part") p.Name, p.Anchored, p.Transparency, p.Size, p.Position, p.CastShadow = "Hit", true, 1, q[2], q[1], false p.Parent = f end
end
home:SetAttribute("Count", #home:GetDescendants())
return #home:GetDescendants() .. " 個"
