-- 5人。体は Roblox らしい箱型、服は INMU BENCH の5人の色。形は1組だけ作り、人数ぶん写して色を変える
home = folder("Crew")
local WHO = {
	{ suit = rgb(13, 58, 43), velvet = true, pants = rgb(12, 24, 21), shirt = rgb(17, 17, 20), pipe = rgb(160, 176, 150), skin = rgb(204, 148, 122) },
	{ suit = rgb(74, 14, 27), velvet = true, pants = rgb(36, 12, 18), shirt = rgb(214, 142, 153), pipe = rgb(205, 176, 146), skin = rgb(210, 154, 128) },
	{ suit = rgb(18, 62, 134), pants = rgb(16, 55, 122), shirt = rgb(240, 240, 246), pipe = rgb(240, 244, 255), skin = rgb(218, 162, 134) },
	{ suit = rgb(17, 18, 23), pants = rgb(14, 14, 18), shirt = rgb(136, 20, 46), pipe = rgb(164, 158, 150), skin = rgb(198, 142, 112) },
	{ suit = rgb(232, 226, 210), pants = rgb(230, 224, 208), shirt = rgb(18, 68, 86), pipe = rgb(44, 54, 62), skin = rgb(208, 150, 124) },
}
-- ───── 曲がらない部品（骨1つについて動く） ─────
local function lump(size, r)   -- 角を丸めた箱。中心が原点
	local m, H = new(), size / 2
	local T = {}
	for i = 0, 4 do local a = i / 4 * PI / 2 T[#T + 1] = { H.Y - r + r * cos(a), H.X - r + r * sin(a), H.Z - r + r * sin(a) } end
	for i = 0, 4 do local a = i / 4 * PI / 2 T[#T + 1] = { -H.Y + r - r * sin(a), H.X - r + r * cos(a), H.Z - r + r * cos(a) } end
	table.insert(T, 1, { H.Y, 0, 0 }) T[#T + 1] = { -H.Y, 0, 0 }
	return m:tube(T, 0, 5, nil, 32)
end
local headForm = {} for i, q in HEAD do headForm[i] = { q[1], q[2], q[2] } end
local SHOE = { { -.079, 0, -.045, -.05 }, { -.078, .024, -.022, -.084 }, { -.070, .040, -.004, -.090 }, { -.03, .049, .012, -.090 }, { .02, .050, .010, -.090 }, { .06, .050, -.012, -.090 }, { .10, .053, -.030, -.090 }, { .15, .053, -.040, -.090 }, { .185, .044, -.047, -.090 }, { .207, .026, -.056, -.088 }, { .212, 0, -.072, -.074 } }
local shoe = new():grid(32, #SHOE - 1, function(u, v) local z, hw, up, dn = row(SHOE, v * (#SHOE - 1)) local a = u * 2 * PI return V(bend(sin(a), 3) * hw, (up + dn) / 2 + bend(cos(a), 3) * (up - dn) / 2, z) end, nil, true)
local vneck = new() vneck:grid(8, 8, function(u, v) local y = 1.478 - .108 * v local x = (u - .5) * 2 * (.052 * (1 - v) + .001) return V(x, y, chest(x, math.min(y, 1.46)) + (y > 1.46 and -.4 * (y - 1.46) or 0) + .003) end)
vneck:tube({ { 1.56, .052, .052 }, { 1.44, .060, .060 } }, 0, 2, nil, 24)

local kit = {}   -- 骨, 骨から見た位置, 部品
local function rigid(name, bone, cf, part, key) kit[#kit + 1] = { name = name, bone = bone, cf = cf, part = part, key = key } end
local function own(m, bone, mat, color, extra) local p = m:done(mat, color, extra) return p, CF(p:GetAttribute("Center") - (REST[bone] or Vector3.zero)) end
local belt, bc = own(new():tube({ { 1.012, .178, .100 }, { 1.010, .188, .110 }, { .978, .190, .112 }, { .975, .180, .102 } }, 0, 4, nil, 48), "P", M.SmoothPlastic, rgb(16, 16, 18))
rigid("Belt", "P", bc, belt)
local steel = { Reflectance = .25, CanCollide = false, CanQuery = false, CanTouch = false }   -- サーバーでは踊る前の所に立ったままなので、当たる部品があると、見えない所でパイが止まる
for i, q in { { V(.058, .006, .006), V(0, .019, .115) }, { V(.058, .006, .006), V(0, -.019, .115) }, { V(.006, .044, .006), V(.026, 0, .115) }, { V(.006, .044, .006), V(-.026, 0, .115) }, { V(.026, .004, .005), V(-.012, 0, .116) } } do
	rigid("Buckle" .. i, "P", CF(q[2] + V(0, .994, 0) - REST.P), box(q[1], CF(0, 0, 0), M.Metal, rgb(205, 206, 210), steel))
end
local vp, vc = own(vneck, "C", M.SmoothPlastic, Color3.new(1, 1, 1)) rigid("Neck", "C", vc, vp, "skin")
local headP = new():tube(headForm, 0, 2.25, nil, 48):done(M.SmoothPlastic, Color3.new(1, 1, 1)) rigid("Head", "H", CF(), headP, "skin")
for s, g in { L = 1, R = -1 } do
	local sp = shoe:done(M.SmoothPlastic, rgb(13, 13, 15), { Reflectance = .06 }) rigid("Shoe" .. s, "A" .. s, CF(sp:GetAttribute("Center")), sp)
	rigid("Palm" .. s, "W" .. s, CF(0, -.036, 0), lump(V(.054, .150, .104), .020):done(M.SmoothPlastic, Color3.new(1, 1, 1)), "skin")
	rigid("Near" .. s, "W" .. s, CF(), lump(V(.048, .066, .101), .019):done(M.SmoothPlastic, Color3.new(1, 1, 1)), "skin")
	rigid("Tip" .. s, "W" .. s, CF(), lump(V(.044, .060, .096), .018):done(M.SmoothPlastic, Color3.new(1, 1, 1)), "skin")
	rigid("Thumb" .. s, "W" .. s, CF(), lump(V(.042, .098, .040), .017):done(M.SmoothPlastic, Color3.new(1, 1, 1)), "skin")
end

-- ───── 髪。頭の形に沿わせ、房ごとに厚みを変える ─────
local HAIR = {
	{ c = rgb(24, 25, 28), k = 26, up = .026, jag = .016, line = function(d) return d < 62 and .095 - .20 * smooth((d - 6) / 50) or -.105 - .030 * smooth((d - 90) / 60) end },
	{ c = rgb(66, 42, 35), k = 22, up = .024, jag = .018, twist = .5, line = function(d, a) return (d < 58 and .072 - .022 * sin(a * 1.4) or .05) - .10 * smooth((d - 48) / 30) - .055 * smooth((d - 100) / 50) end },
	{ c = rgb(27, 25, 28), k = 30, up = .023, top = .014, jag = .015, twist = .15, line = function(d) return .080 - .078 * smooth((d - 46) / 26) - .06 * smooth((d - 100) / 50) end },
	{ c = rgb(112, 95, 84), k = 0, up = .0035, jag = 0, line = function(d) return .078 - .075 * smooth((d - 46) / 20) - .05 * smooth((d - 100) / 50) end },
	{ c = rgb(26, 26, 31), k = 36, up = .018, top = .020, jag = .010, twist = -.2, line = function(d) return .078 - .062 * smooth((d - 48) / 16) - .055 * smooth((d - 100) / 50) end },
}
local ARCLEN, total = { 0 }, 0
for i = 2, #HEAD do total += math.sqrt((HEAD[i][1] - HEAD[i - 1][1]) ^ 2 + (HEAD[i][2] - HEAD[i - 1][2]) ^ 2) ARCLEN[i] = total end
local function profile(s)   -- てっぺんから s だけ下った所の {高さ, 半径} と、外向き
	local i = 1 while i < #HEAD - 1 and ARCLEN[i + 1] < s do i += 1 end
	local a, b = HEAD[i], HEAD[i + 1] local t = clamp((s - ARCLEN[i]) / math.max(1e-9, ARCLEN[i + 1] - ARCLEN[i]), 0, 1)
	local y, r = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
	local m = smooth((s - .06) / .13) return y, r, cos(m * PI / 2), sin(m * PI / 2)
end
local function hair(h, seed)
	local function lock(a, v) if h.k == 0 then return 0 end local x = (a / (2 * PI) * h.k + (h.twist or 0) * v * 3 + noise(cos(a) * 1.7 + seed, sin(a) * 1.7, v * 1.2) * 1.3) % 1 return math.abs(x * 2 - 1) end
	return new():grid(h.k == 0 and 160 or 192, 30, function(u, v)
		local a = u * 2 * PI local d = math.abs((math.deg(a) + 180) % 360 - 180)
		local tip = lock(a, 1) local yb = h.line(d, (a + PI) % (2 * PI) - PI) - h.jag * (1 - tip)
		local send = ARCLEN[7] + (.094 - yb) if yb > .094 then send = ARCLEN[6] end
		local w = math.min(1, v / .96) local y, r, uy, ur = profile(w * send)
		local ridge = lock(a, w) local th = h.up * (1 - .30 * w * w) * (.72 + .42 * (1 - ridge * ridge) * smooth(w * 3)) + (h.top or 0) * (1 - smooth((w - .25) / .4)) * (.8 + .4 * noise(cos(a) * 3, sin(a) * 3, seed))
		if v > .97 then th = -.002 end
		r += ur * th
		return V(bend(sin(a), 2.25) * r, y + uy * th, bend(cos(a), 2.25) * r)
	end, nil, true)
end

-- ───── 組み合わせて5人にする ─────
for i, w in WHO do
	local f = Instance.new("Model") f.Name = tostring(i) f.Parent = home
	for key, p in soft do local q = p:Clone() q.Name = key q.Color = w[key] q.Parent = f end
	for _, r in kit do
		local q = r.part:Clone() q.Name = r.name if r.key then q.Color = w[r.key] end
		q:SetAttribute("Bone", r.bone) q:SetAttribute("Offset", CF(r.cf.Position * S) * r.cf.Rotation) q.Parent = f
	end
	onHead(f, "Hair", hair(HAIR[i], i * 7.3):done(M.SmoothPlastic, HAIR[i].c))
	makeFace(f, i)
end
for _, p in soft do p:Destroy() end for _, r in kit do r.part:Destroy() end
assert(#home:GetChildren() == 5, "5人のほかに部品が残っている")
local parts, places = {}, {}
for i, me in gather(home, 5) do fit(me, roofBones(0, i), CFrame.identity, parts, places) end
move(parts, places)
return #home:GetDescendants() .. " 個"
