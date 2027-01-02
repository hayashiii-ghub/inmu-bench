-- MV に出る人たち。頭・髪・手・服は、屋上の5人と食堂の9人から写して色を変える。大勢の人は、骨つきの1枚の形で作る
local crew, folk = workspace.INMU.Crew, workspace.INMU.Folk
here, home = CFrame.identity, folder("MvCast")
local HAND = { Palm = true, Near = true, Tip = true, Thumb = true }
local function model(name) local f = Instance.new("Model") f.Name, f.Parent = name, home return f end
local function copy(p, f, color, props) local q = p:Clone() if color then q.Color = hex(color) end for k, v in props or {} do q[k] = v end q.Parent = f return q end
--- 食堂の i 人目の、骨 bone につく k 個目の部品
local function bit(i, bone, k) local n = 0 for _, p in folk[tostring(i)]:GetChildren() do if p.Name == "Bit" and p:GetAttribute("Bone") == bone then n += 1 if n == (k or 1) then return p end end end error(`部品が無い {i} {bone} {k}`) end
--- 骨につける部品。at は、立ち姿での位置（m）か CFrame
local function pin(f, bone, p, at)
	local cf = typeof(at) == "Vector3" and CF(at) or at
	p.Name = "Bit" p:SetAttribute("Bone", bone) p:SetAttribute("Offset", CF((cf.Position - REST[bone]) * S) * cf.Rotation) p.CanCollide, p.CanQuery, p.CanTouch, p.Parent = false, false, false, f
	return p
end
local function tab(f, bone, size, at, color, mat, extra) return pin(f, bone, box(size, CF(), mat or M.SmoothPlastic, hex(color), extra), at) end
local function peg(f, bone, a, b, r, color, mat, extra) local d = b - a return pin(f, bone, rod(V(), V(d.Magnitude, 0, 0), r, mat or M.SmoothPlastic, hex(color), extra), CFrame.lookAt((a + b) / 2, b, math.abs(d.Unit.Y) > .99 and Vector3.zAxis or Vector3.yAxis) * A(0, PI / 2, 0)) end
local function bead(f, bone, at, r, color, mat, extra) return pin(f, bone, ball(V(), r, mat or M.SmoothPlastic, color, extra), at) end
local HX = REST.H   -- 頭の中心

local function head(f, o)
	local skin = o.skin or "d2a084"
	for _, p in crew["3"]:GetChildren() do if HAND[p.Name:match("^(%a+)[LR]$")] or p.Name == "Head" then copy(p, f, skin) end end
	if o.hair ~= 0 then local h = copy(crew[tostring(o.hair or 3)].Hair, f, o.hairColor or "17161a") if o.puff then h.Size *= o.puff end end
	for _, n in { "Face", "Laugh" } do copy(folk[tostring(o.face or 5)][n], f) end
	return skin
end
--- シャツかTシャツと、ズボンの人
local function body(name, o)
	local f = model(name) local skin = head(f, o)
	copy(bit(6, "C", 1), f, skin)
	copy(bit(6, "C", 2), f, o.top, { TextureContent = Content.none, Material = o.cloth or M.SmoothPlastic })
	for _, s in { "L", "R" } do
		copy(bit(6, "S" .. s), f, o.arm or o.top, { Material = o.cloth or M.SmoothPlastic })
		local fore = copy(bit(6, "E" .. s), f, o.short and skin or o.arm or o.top, { Material = not o.short and o.cloth or M.SmoothPlastic }) if o.short then fore.Size *= V(.74, 1, .74) end
		copy(bit(6, "J" .. s), f, o.pants) local calf = copy(bit(6, "K" .. s), f, o.shorts and skin or o.pants) if o.shorts then calf.Size *= V(.74, 1, .74) end
		copy(crew["3"]["Shoe" .. s], f, o.shoe or "1a1a1c")
	end
	copy(bit(6, "P", 5), f, o.pants)
	return f
end
local function tie(f, color, stripe)
	tab(f, "C", V(.038, .030, .016), V(0, 1.452, .118), color) tab(f, "C", V(.046, .30, .012), CF(0, 1.29, .1385) * A(-.03, 0, 0), color)
	for k = 0, stripe and 5 or -1 do tab(f, "C", V(.052, .010, .013), CF(0, 1.17 + k * .05, .139) * A(-.03, 0, .7), stripe) end
	for _, g in { 1, -1 } do tab(f, "C", V(.052, .040, .012), CF(g * .032, 1.468, .108) * A(-.5, 0, g * .55), "f4f5f8") end
	tab(f, "P", V(.385, .036, .272), V(0, 1.0, 0), "141416") tab(f, "P", V(.05, .034, .01), V(0, 1.0, .140), "c8c9cc", M.Metal)
end
--- 長い衣の人。胴と肩掛けは食堂の i 人目のまま、足もとまでの衣をつける
local function robe(name, i, skirt, extra)
	local f = model(name)
	for _, p in folk[tostring(i)]:GetChildren() do if p.Name ~= "Hit" and p.Name ~= "Bread" and not (p:GetAttribute("Bone") or ""):match("^[PJKA]") and not (i == 5 and p.Name == "Bit" and p:GetAttribute("Bone") == "H") then copy(p, f) end end   -- 5人目の帽子は、食堂だけ
	copy(bit(7, "P", 1), f, skirt) copy(bit(7, "P", 2), f, extra or "3c2a20")
	for _, s in { "L", "R" } do for k = 1, 4 do copy(bit(7, "A" .. s, k), f) end end
	return f
end
--- 屋上の5人のスーツを写す。c は色
local function suit(name, i, c)
	local f = model(name)
	for _, p in crew[tostring(i)]:GetChildren() do
		if c and (p.Name == "Hair" or p.Name == "Face" or p.Name == "Mouth" or p.Name == "Head" or p.Name == "Neck" or HAND[p.Name:match("^(%a+)[LR]$")]) then if p.Name == "Neck" then copy(p, f, c.skin or "d2a084") end continue end
		local q = copy(p, f, c and c[p.Name]) if p.Name == "pipe" and c and not c.pipe then q.Transparency = 1 end
		if p.Name == "Face" then q:SetAttribute("Face", "calm") end
	end
	if c then head(f, c) else copy(folk[tostring(i)].Laugh, f) end
	return f
end

-- 表情を3つ足す
local function brows(inn, out, r, c) local l = {} for _, g in { 1, -1 } do l[#l + 1] = { "line", g * .024, .036 + inn, g * .074, .040 + out, r = r, taper = .35, arc = -.004, c = c or INK } end return l end
local function squeezed(l) for _, g in { 1, -1 } do l[#l + 1] = { "line", g * .026, -.010, g * .068, .004, r = .0040, arc = .004, taper = .3, c = INK } l[#l + 1] = { "line", g * .060, .016, g * .074, .022, r = .0018, c = { 120, 78, 62 } } end return l end
local STERN = eyes { lid = .008, inn = -.012, out = .004, brow = .0066, { "line", -.024, -.066, .024, -.066, r = .0032, arc = .004, taper = .2, c = LIP } }
local SHOUT = squeezed(brows(-.010, .006, .0064)) for _, q in { { "oval", 0, -.066, .040, .040, c = { 74, 18, 24 } }, { "oval", 0, -.092, .026, .014, c = { 214, 96, 98 } }, { "oval", 0, -.036, .030, .008, c = { 252, 250, 246 } } } do SHOUT[#SHOUT + 1] = q end
local GRIT = squeezed(brows(-.014, .006, .0070)) for _, q in { { "oval", 0, -.064, .040, .019, c = { 60, 24, 24 } }, { "oval", 0, -.064, .036, .0145, c = { 246, 243, 236 } }, { "line", -.036, -.064, .036, -.064, r = .0010, c = { 120, 80, 76 } }, { "line", -.018, -.076, -.018, -.052, r = .0009, c = { 150, 110, 104 } }, { "line", 0, -.077, 0, -.051, r = .0009, c = { 150, 110, 104 } }, { "line", .018, -.076, .018, -.052, r = .0009, c = { 150, 110, 104 } } } do GRIT[#GRIT + 1] = q end
local GLUM = eyes { lid = .010, inn = .010, out = -.006, brow = .0062, { "line", -.022, -.066, .022, -.066, r = .0032, arc = -.007, taper = .3, c = LIP } }
local SLEEP = brows(.004, -.002, .0056) for _, g in { 1, -1 } do SLEEP[#SLEEP + 1] = { "line", g * .028, -.004, g * .066, -.004, r = .0036, arc = -.010, taper = .3, c = INK } end SLEEP[#SLEEP + 1] = { "oval", 0, -.066, .012, .010, c = { 110, 44, 46 } }
local MASKS = {} for n, l in { stern = STERN, shout = SHOUT, grit = GRIT, glum = GLUM, sleep = SLEEP, puff = eyes { lid = .004, inn = -.004, out = .004, brow = .0062, { "oval", 0, -.064, .012, .012, c = { 74, 20, 24 } }, { "line", -.030, -.050, -.036, -.078, r = .0016, c = { 170, 110, 90 } }, { "line", .030, -.050, .036, -.078, r = .0016, c = { 170, 110, 90 } } } } do local f = Instance.new("Model") MASKS[n] = mask(f, "Face", .105, -.120, ARC, .0013, 320, 256, l) end
--- 顔を足す。key は表情の名前（calm なら、ふだんの顔を入れかえる）
local function face(f, key, name) if key == "calm" then for _, p in f:GetChildren() do if p.Name == "Face" then p:Destroy() end end end local q = MASKS[name]:Clone() q:SetAttribute("Face", key) q:FindFirstChildOfClass("Decal").Transparency = key == "calm" and 0 or .99 q.Parent = f end

-- ───── 名前のある人 ─────
for i = 1, 5 do local f = suit("c" .. i, i) if i == 3 then face(f, "shout", "shout") face(f, "glum", "glum") end if i == 1 then face(f, "sleep", "sleep") end end
do   -- カレーのはねた5人目
	local f = suit("curry", 5) for _, p in f:GetChildren() do if p.Name == "suit" then p.Color = hex("ece0c4") elseif p.Name == "hair" then p.Color = hex("8a5a1e") end end local r = Random.new(5)
	for k = 0, 13 do local g = k % 2 * 2 - 1 local h = r:NextNumber(.10, .26) local p = tab(f, "C", V(r:NextNumber(.030, .062), h, .024), CF(V(g * (.095 + .016 * (k // 2 % 5)), 1.43 - h * .5 - .035 * (k // 2 % 3), .126)) * A(0, g * .16, g * r:NextNumber(-.10, .10)), k % 3 == 0 and "b8641a" or "d07c22") Instance.new("SpecialMesh", p).MeshType = Enum.MeshType.Sphere end
end
do local f = suit("purple", 3, { suit = "8d777d", pants = "857076", shirt = "141316", hair = 5, puff = V(1.03, 1.1, 1.05), hairColor = "111114", face = 6 })
	face(f, "calm", "stern") tab(f, "C", V(.042, .034, .016), V(0, 1.415, .118), "5b2b22") tab(f, "C", V(.052, .30, .012), CF(0, 1.27, .1255), "6b3428")
	for k = 0, 9 do bead(f, "C", V((k % 2 - .5) * .024, 1.14 + k * .028, .1315), .007, k % 3 == 0 and "c79a6a" or "3a1714") end
	peg(f, "H", HX + V(-.105, .128, .118), HX + V(.105, .128, .118), .046, "111114") bead(f, "H", HX + V(-.105, .128, .118), .046, "111114") bead(f, "H", HX + V(.105, .128, .118), .046, "111114")   -- 前髪を丸めた髪
end
local f = suit("helpR", 3, { suit = "17171b", pants = "141418", shirt = "e9e9ee", hair = 2, hairColor = "141316", face = 1 })
f = suit("shades", 3, { suit = "121215", pants = "101013", shirt = "0c0c0e", hair = 1, hairColor = "121113", face = 1, skin = "d9ab90" })
for _, g in { 1, -1 } do tab(f, "H", V(.066, .036, .006), HX + V(g * .047, -.002, .152), "a8702c", M.Glass, { Transparency = .25 }) tab(f, "H", V(.072, .005, .008), HX + V(g * .047, .017, .152), "c9a24a", M.Metal) tab(f, "H", V(.004, .006, .14), HX + V(g * .143, .010, .085), "c9a24a", M.Metal) end
tab(f, "WR", V(.006, .006, .11), CF(REST.WR + V(.03, -.12, .09)), "f2f2ee") bead(f, "WR", REST.WR + V(.03, -.12, .155), .019, "d8344a")   -- 棒つきのあめ

local SHIRT = { top = "f3f4f8", pants = "17171b" }
local function shirt(name, o) for k, v in SHIRT do o[k] = o[k] or v end return body(name, o) end
f = shirt("manA", { hair = 2, hairColor = "2a1d1b", face = 2, skin = "deb39a" }) tie(f, "1d2536") face(f, "sleep", "sleep")
f = shirt("manB", { hair = 5, puff = V(1.04, 1.16, 1.04), hairColor = "121216", face = 5 }) tie(f, "7d8798") face(f, "calm", "stern") face(f, "puff", "puff")
f = shirt("manC", { hair = 3, hairColor = "121216", face = 6 }) tie(f, "17181d", "b9bcc6") face(f, "sleep", "sleep") for _, g in { 1, -1 } do tab(f, "H", V(.012, .09, .035), HX + V(g * .143, -.03, .03), "121216") end

-- 胴とそでの横じま。高さの並びは folk.luau の TORSO と LIMB.Up と同じ
local YS = { C = { 1.494, 1.488, 1.472, 1.448, 1.40, 1.30, 1.20, 1.10, 1.03, .990, .985 }, S = { 1.485, 1.483, 1.472, 1.448, 1.40, 1.26, 1.15, 1.105, 1.088, 1.087 } }
local function stripes(f, a, b, wide)
	a, b = hex(a), hex(b)
	for k, ys in YS do
		local img = fixed(picture(8, 512, function(_, j) local v = (j + .5) / 512 * (#ys - 1) local i = floor(v) local y = ys[i + 1] + (ys[i + 2] - ys[i + 1]) * (v - i) local c = floor(y / wide) % 2 == 0 and a or b return c.R * 255, c.G * 255, c.B * 255 end))
		for _, p in f:GetChildren() do if p.Name == "Bit" and p:GetAttribute("Bone"):sub(1, 1) == k and p.Size.Y > .35 * S and p:IsA("MeshPart") then p.TextureContent, p.Color = img, WHITE end end
	end
end
f = body("polo", { hair = 3, face = 6, top = "f0f0ee", arm = "2c3246", short = true, pants = "131316" }) stripes(f, "2c3246", "e9eaec", .024)
for _, g in { 1, -1 } do tab(f, "C", V(.075, .05, .014), CF(g * .045, 1.470, .105) * A(-.6, 0, g * .5), "eceae2") end tab(f, "P", V(.385, .036, .272), V(0, 1.0, 0), "141416")
f = body("stripe", { hair = 5, face = 2, top = "f0f0ee", arm = "4a4258", short = true, pants = "2a2a30" }) stripes(f, "4a4258", "8f8aa0", .03)

f = body("angel", { hair = 1, puff = V(1.05, 1.0, 1.06), hairColor = "121114", face = 1, skin = "d9ae94", top = "f4f5f8", short = true, pants = "8ea6bd", shoe = "eceef0" })
tab(f, "H", V(.27, .30, .05), CF(HX + V(0, -.11, -.135)) * A(.06, 0, 0), "121114") for _, g in { 1, -1 } do tab(f, "H", V(.034, .24, .10), CF(HX + V(g * .142, -.10, -.04)) * A(0, 0, g * .05), "121114") end
do   -- 羽。外へ長い羽を3段に重ねる。右の羽は、左の羽を裏返して使う
	local m = new() local COUNT = { { 13, .92, 0 }, { 11, .60, .012 }, { 9, .36, .022 } }
	for r, q in COUNT do for k = 0, q[1] - 1 do
		local t = k / (q[1] - 1) local root, a = V(.05 + .42 * t ^ .8, .30 + .34 * sin(t * 2.0), 0), -1.50 + 1.42 * t ^ 1.4   -- つけ根と、羽の向き
		local dir, long = V(cos(a), sin(a), 0), q[2] * (.72 + .5 * sin(t * PI * .85)) local side = V(-dir.Y, dir.X, 0)
		for _, face in { 1, -1 } do m:grid(4, 7, function(u, v) local w = .052 * sin(math.min(1, v * 1.25 + .16) * PI * .62) ^ .7 * (1 - smooth((v - .86) / .14) * .9) local x = (u - .5) * 2 * face return root + dir * (long * v) + side * (x * w) + V(0, 0, face * (q[3] + .010 * (1 - x * x)) + .004 * (k % 2)) end) end
	end end
	local w = m:done(M.SmoothPlastic, WHITE, { DoubleSided = true }) local c = w:GetAttribute("Center")
	pin(f, "C", w, CF(V(.06, 1.36, -.17)) * A(0, .35, 0) * CF(c)) pin(f, "C", w:Clone(), CF(V(-.06, 1.36, -.17)) * A(0, PI - .35, 0) * CF(c))
end

-- 衣の人たちと、冠の王。口をあけた顔を2つずつ足す
local EYES = {
	function() return eyes { lid = .003, inn = .002, out = -.004 } end, function() return eyes { lid = .006, inn = .006, out = -.003, hair = { 60, 38, 32 } } end, function() return eyes { inn = -.002, out = .002, brow = .0060 } end,
	function() return eyes { lid = .001, inn = -.007, out = .002, brow = .0036, hair = { 92, 74, 64 }, { "line", -.026, -.036, .026, -.036, r = .0044, taper = .3, arc = -.006, a = .85, c = { 82, 62, 54 } }, { "oval", 0, -.098, .012, .008, a = .8, c = { 82, 62, 54 } } } end,
	function() return eyes { lid = .009, inn = .004, out = .004, brow = .0058 } end,
}
local function talk(f, i) for key, m in { open = "wide", talk = "half" } do local l = EYES[i]() for _, q in MOUTH[m] do l[#l + 1] = q end local p = mask(f, "Face", .105, -.120, ARC, .0013, 320, 256, l) p:SetAttribute("Face", key) p:FindFirstChildOfClass("Decal").Transparency = .99 end end
talk(robe("r1", 1, "4c3a5e"), 1) talk(robe("r2", 2, "a8432c", "c47a34"), 2) f = robe("r4", 4, "57483e") talk(f, 4) face(f, "grit", "grit") talk(robe("r5", 5, "c07a50", "2c6a72"), 5)
f = robe("king", 3, "7c2430", "2f6f9e") talk(f, 3) face(f, "sleep", "sleep")
for k = 0, 5 do local a = .15 + k * .22 tab(f, "P", V(.075, .86, .02), CF(V(sin(a) * .262, .56, cos(a) * .218)) * A(-.055, a, 0), k % 2 == 0 and "2f6f9e" or "2a6590") end   -- 腰から下がる青い布
f = model("crown")   -- 冠は、頭からはずせるように分ける
do
	local gold, cf = { Reflectance = .25 }, "d2a23c"
	for k = 0, 15 do local a = k / 16 * 2 * PI local at = CF(HX + V(0, .115, 0)) * A(0, a, 0)
		tab(f, "H", V(.062, .062, .012), at * CF(0, 0, .160), cf, M.Metal, gold)
		if k % 2 == 0 then tab(f, "H", V(.030, .085, .010), at * CF(0, .060, .162), cf, M.Metal, gold) tab(f, "H", V(.034, .034, .010), at * CF(0, .108, .164) * A(0, 0, PI / 4), cf, M.Metal, gold) bead(f, "H", (at * CF(0, .0, .168)).Position, .013, k % 4 == 0 and "b01830" or "2a55b4") else tab(f, "H", V(.026, .05, .010), at * CF(0, .042, .160), cf, M.Metal, gold) end
	end
end

-- 渋谷
local AFRO = new():grid(40, 22, function(u, v) local a, b = u * 2 * PI, v * 2.35 local d = V(sin(b) * sin(a), cos(b), sin(b) * cos(a)) local r = .218 + .024 * noise(d.X * 9, d.Y * 9, d.Z * 9) + .012 * noise(d.X * 21, d.Y * 21, d.Z * 21) if d.Z > .3 and d.Y < .28 then r = math.min(r, .10 + .0 * d.Z) end return d * r + V(0, .035, -.02) end, nil, true):done(M.Fabric, hex("8a4a22"))
local function afro(f, k, color) local q = AFRO:Clone() q.Size *= k q.Color = hex(color) pin(f, "H", q, HX + AFRO:GetAttribute("Center") * k) end
f = body("fleece", { hair = 5, hairColor = "8a4a22", face = 2, top = "c8161c", pants = "9db0c0", shoe = "d8d8d8", cloth = M.Fabric }) afro(f, 1, "8f4e25") tab(f, "C", V(.012, .40, .01), V(0, 1.24, .142), "8d0d12")
f = body("khaki", { hair = 2, hairColor = "7a5a34", face = 7, top = "6e6b58", short = true, pants = "4a4c3e" }) tab(f, "C", V(.022, .40, .008), V(0, 1.24, .141), "5e5b4a") for k = 0, 4 do bead(f, "C", V(0, 1.08 + k * .08, .146), .007, "ddd8c4") end
peg(f, "H", HX + V(-.015, -.062, .15), HX + V(.15, -.045, .175), .005, "2f6b2c") bead(f, "H", HX + V(.165, -.04, .175), .032, "c01226") bead(f, "H", HX + V(.150, -.028, .19), .022, "d81a30")
f = body("elder", { hair = 5, hairColor = "8b8b8e", face = 7, skin = "c8967a", top = "8a1f30", short = true, pants = "3a3c44" }) for _, g in { 1, -1 } do tab(f, "C", V(.075, .05, .014), CF(g * .045, 1.470, .105) * A(-.6, 0, g * .5), "7a1828") end
-- 近くに写る若者
for k, q in { { 3, "f1f2f5", "343a4c", 7, "141316" }, { 5, "1b1c20", "8a7a5e", 5, "1a1618" }, { 2, "7f8c9e", "2b2d36", 7, "1d1718", true }, { 3, "a88338", "3a3d46", 7, "17151a", true }, { 5, "eef0f3", "23252d", 5, "121114", true } } do
	f = body("stu" .. k, { hair = q[1], hairColor = q[5], face = q[4], top = q[2], short = true, pants = q[3], shoe = "dcdcdc" })
end
-- 銀行の前
f = body("glass", { hair = 4, hairColor = "2a2624", face = 5, top = "18181b", short = true, pants = "3a3d46" })
for _, q in { { .0, 1.30, .17, .20, "c06a2a" }, { -.03, 1.33, .09, .08, "e0b040" }, { .045, 1.27, .07, .09, "3f6a4a" }, { 0, 1.18, .15, .03, "d8d2c0" } } do tab(f, "C", V(q[3], q[4], .004), V(q[1], q[2], .1385 + .001 * q[3]), q[5]) end
local function glasses(f, color, lens) for _, g in { 1, -1 } do if lens then tab(f, "H", V(.064, .044, .005), HX + V(g * .047, -.003, .150), lens, M.SmoothPlastic, { Reflectance = .1 }) end for _, q in { { 0, .024, .076, .008 }, { 0, -.030, .076, .008 }, { .036, -.003, .008, .056 }, { -.036, -.003, .008, .056 } } do tab(f, "H", V(q[3], q[4], .009), HX + V(g * .047 + q[1], q[2], .151), color) end tab(f, "H", V(.004, .009, .15), HX + V(g * .145, .010, .08), color) end tab(f, "H", V(.022, .008, .008), HX + V(0, .004, .153), color) end
glasses(f, "141416") for k = 3, 5 do glasses(home["stu" .. k], "17171a") end
f = body("redT", { hair = 3, hairColor = "141316", face = 7, top = "c81e22", short = true, pants = "b8ab90", shorts = true, shoe = "e6e6e6" }) for k = 0, 2 do tab(f, "C", V(.20 - k * .03, .026, .004), V(0, 1.36 - k * .045, .1395), "f0d24a") end
-- トカゲと、まわりの3人
f = body("lizard", { hair = 2, hairColor = "5a3c22", face = 3, skin = "7da13c", top = "5f8a30", pants = "5f8a30", shoe = "557e2c" })
do
	local belly = pin(f, "C", ball(V(), .2, M.Slate, "d8cf9e"), V(0, 1.19, .04)) Instance.new("SpecialMesh", belly).MeshType = Enum.MeshType.Sphere belly.Shape = Enum.PartType.Block belly.Size = V(.36, .56, .30) * S
	local low = pin(f, "P", ball(V(), .2, M.Slate, "cfc692"), V(0, .90, .045)) Instance.new("SpecialMesh", low).MeshType = Enum.MeshType.Sphere low.Shape = Enum.PartType.Block low.Size = V(.40, .42, .32) * S
	for k = 0, 7 do local r = .13 * (1 - k / 8.6) bead(f, "P", V(0, .86 - k * .085 + k * k * .0045, -.13 - k * .10), r, k % 2 == 0 and "5f8a30" or "527b28") end   -- しっぽ
	for _, s in { "L", "R" } do local g = s == "L" and 1 or -1 for k = -1, 1 do tab(f, "A" .. s, V(.05, .05, .16), CF(REST["A" .. s] + V(k * .052, -.05, .17)) * A(0, k * .3, 0), "7da13c") tab(f, "A" .. s, V(.018, .02, .06), CF(REST["A" .. s] + V(k * .075, -.055, .27)) * A(0, k * .3, 0), "e8e2c8") end end
	for _, y in { 1.40, 1.30, 1.20, 1.10 } do tab(f, "C", V(.03, .08, .08), CF(0, y, -.15) * A(.6, 0, 0), "3f6420") end
end
f = body("aloha", { hair = 1, hairColor = "15141a", face = 7, top = "2f9aa8", short = true, pants = "2f9aa8", shorts = true, shoe = "8a5a3a" }) glasses(f, "101014", "101014") bead(f, "H", HX + V(.13, .10, .06), .035, "d8242c") bead(f, "H", HX + V(.13, .10, .092), .012, "f0d040")
for k = 0, 21 do local a, y = k * 2.4, 1.02 + (k * .37 % 1) * .42 tab(f, "C", V(.055, .055, .004), CF(V(bend(sin(a), 3.4) * .213, y, bend(cos(a), 3.4) * .143)) * A(0, a, 0) * A(0, 0, k), ({ "e8743a", "f2d9a0", "d8423a", "f0b040" })[k % 4 + 1]) end
do   -- ウクレレ
	local function at(x, y, z) return CF(-.02, 1.16, .24) * A(0, 0, .25) * CF(x, y, z) end
	for _, q in { { -.10, .095 }, { .02, .075 } } do local p = rod(V(-.03, 0, 0), V(.03, 0, 0), q[2], M.Wood, hex("a8622c")) pin(f, "C", p, at(q[1], 0, 0) * A(0, PI / 2, 0)) end
	tab(f, "C", V(.32, .035, .03), at(.22, 0, .008), "5a3218", M.Wood) tab(f, "C", V(.07, .05, .03), at(.41, 0, .008), "3a2010", M.Wood) pin(f, "C", rod(V(-.032, 0, 0), V(.032, 0, 0), .024, M.SmoothPlastic, hex("20120a")), at(-.02, 0, .003) * A(0, PI / 2, 0))
end
f = body("cap", { hair = 1, hairColor = "141316", face = 7, top = "1a1a1e", short = true, pants = "7a6242" }) peg(f, "H", HX + V(0, .06, 0), HX + V(0, .19, 0), .165, "141416") peg(f, "H", HX + V(0, .055, 0), HX + V(0, .075, 0), .235, "141416")
-- 石の壁の前
f = body("knit", { hair = 3, hairColor = "15141a", face = 5, top = "1a1a1e", pants = "24242a", cloth = M.Fabric })
local function plate(f, color) for _, p in f:GetChildren() do if p.Name == "Face" then p:FindFirstChildOfClass("Decal"):Destroy() p.Transparency, p.Color, p.Reflectance = 0, hex(color), .02 p.Size += V(.004, .02, .010) * S p:SetAttribute("Face", nil) elseif p.Name == "Laugh" then p:Destroy() end end end
local function holes(f, color, r) for _, g in { 1, -1 } do tab(f, "H", V(r or .040, .020, .006), CF(HX + V(g * .047, .002, .156)) * A(0, 0, g * .12), color) end end
f = body("mask1", { hair = 3, hairColor = "141316", top = "8b8d92", short = true, pants = "3a3d46" }) plate(f, "f1f2f3") holes(f, "151518") tab(f, "H", V(.026, .055, .024), HX + V(0, -.022, .158), "f1f2f3") tab(f, "H", V(.050, .010, .008), HX + V(0, -.070, .154), "b9a0a0")
f = body("mask2", { hair = 0, top = "ece2c8", pants = "4a4438" }) plate(f, "1b1b20") holes(f, "e8e8ec")
do local h = copy(crew["4"].Hair, f, "17171b") h.Size *= 1.05 for _, g in { 1, -1 } do pin(f, "H", wedge(V(.05, .06, .05), CF(), M.SmoothPlastic, "17171b"), CF(HX + V(g * .10, .165, .01)) * A(0, 0, -g * .2)) end tab(f, "H", V(.13, .055, .02), HX + V(0, -.085, .147), "d2a084") end
f = body("mask3", { hair = 0, face = 4, top = "17171a", pants = "26262c" }) plate(f, "131316") holes(f, "d8d8dc") do local h = copy(crew["4"].Hair, f, "131316") h.Size *= 1.05 end tab(f, "H", V(.10, .03, .02), HX + V(0, -.050, .150), "2a1a14")
f = body("mask4", { hair = 0, top = "17171a", short = true, pants = "26262c" }) plate(f, "4a2468") holes(f, "f2f2f2") do local h = copy(crew["4"].Hair, f, "4a2468") h.Size *= 1.05 end for _, a in { .75, -.75 } do tab(f, "H", V(.035, .23, .008), CF(HX + V(0, .0, .153)) * A(0, 0, a), "d83a3a") end tab(f, "H", V(.05, .03, .01), HX + V(0, -.068, .156), "f0c040")
-- 地下。横木は背中（C）につける
f = model("yoke")
for _, p in folk["7"]:GetChildren() do   -- 帯とサンダルは写さない。足の形だけ残して、はだしにする
	local b, y = p:GetAttribute("Bone"), p:IsA("BasePart") and p.Size.Y / S
	if p.Name == "Bit" and b ~= "H" and not (b:match("^A") and y < .09) and not (b == "P" and y < .05) then copy(p, f, not b:match("^A") and not (b == "C" and p.Size.X < .3 * S) and "c2b79c" or nil) end
end
head(f, { hair = 3, hairColor = "15141a", face = 6, skin = "c99478" }) face(f, "calm", "stern") face(f, "grit", "grit") face(f, "shout", "shout") talk(f, 3)
f = model("bar")   -- 横木と大きい輪。持ち上げて下ろすので、人から分けておく
do
	local steel, z = "19191c", -.17
	tab(f, "C", V(1.9, .10, .10), V(0, 1.50, z), steel, M.Metal) tab(f, "C", V(.13, 1.5, .09), V(0, 1.95, z - .02), steel, M.Metal)
	for k = 0, 31 do local a = k / 32 * 2 * PI tab(f, "C", V(.032, .165, .032), CF(V(sin(a) * .80, 1.50 + cos(a) * .80, z - .06)) * A(0, 0, PI / 2 - a), steel, M.Metal) end
end
f = body("helpL", { hair = 3, hairColor = "141316", face = 6, top = "18181c", pants = "141417" })
for i = 1, 2 do   -- 警官
	f = body("cop" .. i, { hair = 3, hairColor = "17161a", puff = V(1, .78, 1), face = 7, top = "1c2440", pants = "181e34" })
	tab(f, "C", V(.40, .34, .008), V(0, 1.24, .139), "161c33") tie(f, "10131f") for _, g in { 1, -1 } do tab(f, "C", V(.075, .03, .10), V(g * .19, 1.475, 0), "c8a044") end
	tab(f, "C", V(.05, .04, .006), V(.09, 1.36, .146), "d8b048", M.Metal) tab(f, "C", V(.016, .30, .008), CF(-.13, 1.30, .144) * A(0, 0, .5), "f2f2f2")
	peg(f, "H", HX + V(0, .075, 0), HX + V(0, .125, 0), .158, "141a30") peg(f, "H", HX + V(0, .125, 0), HX + V(0, .172, .012), .188, "1c2440") tab(f, "H", V(.22, .014, .10), CF(HX + V(0, .068, .165)) * A(.35, 0, 0), "0e0e12", M.SmoothPlastic, { Reflectance = .1 }) tab(f, "H", V(.036, .042, .012), HX + V(0, .120, .176), "d8b048", M.Metal)
end

-- ───── 大勢の人。1人を1枚の形にして、点ごとに色を塗る ─────
local function on(b) return function() return b end end
local function mid(a, b, lo, hi) return function(p) return a, b, smooth((lo - p.Y) / (lo - hi)) end end
local function headZ(x, y) local _, r = rowY(HEAD, y) return r * math.max(0, 1 - math.min(1, math.abs(x) / r) ^ 2.25) ^ (1 / 2.25) end
local function shell(o)
	local m, ink = new(), {}
	local function dab(color, f) local from, c = #m.v, hex(color) f() for i = from + 1, #m.v do ink[i] = c end end
	local function dot(x, y, rx, ry, color, push) dab(color, function() m:grid(12, 2, function(u, v) local a, r = -u * 2 * PI, v return V(x + sin(a) * r * rx, HX.Y + y + cos(a) * r * ry, headZ(x + sin(a) * r * rx, y + cos(a) * r * ry) + HX.Z + push) end, on "H") end) end
	local skin, sh = o.skin or "cf9c80", o.shoe or "1c1c1f"
	dab(skin, function() local T = {} for i, q in HEAD do T[i] = { q[1] + HX.Y, q[2], q[2], HX.Z } end m:tube(T, 0, 2.25, on "H", 20) m:tube({ { 1.56, .052, .052 }, { 1.45, .058, .058 } }, 0, 2, on "C", 10) end)
	if o.hair then dab(o.hair, function() m:grid(54, 9, function(u, v)
		local a = u * 2 * PI local d = math.abs((math.deg(a) + 180) % 360 - 180) local tri = math.abs((u * 9) % 1 * 2 - 1)
		local low = .066 - .016 * tri - (.150 + (o.long or 0)) * smooth((d - 44) / 40) local y, r
		if v < .45 then local k = v / .45 y, r = .1425 + .024 - .020 * k ^ 3, .136 * k else local k = (v - .45) / .55 y = .1465 + (low - .1465) * k local _, r0 = rowY(HEAD, clamp(y, -.10, .125)) r = r0 + .017 * (1 - k ^ 6) + .002 end
		r *= 1 - .055 * math.abs((u * 18 + .25) % 1 * 2 - 1) * smooth(v * 3) return V(bend(sin(a), 2.25) * r, HX.Y + y, HX.Z + bend(cos(a), 2.25) * r)   -- 毛のすじ
	end, on "H", true) end) end
	for _, g in { 1, -1 } do
		if o.shade then dot(g * .046, -.002, .037, .024, "0c0c0f", .007) else dot(g * .047, -.004, .0125, .022, "161214", .002) dot(g * .050, .004, .004, .006, "ffffff", .003) end
		dot(g * .048, .040, .025, .0055, o.hair or "2a2624", .003)
	end
	if o.shade then dot(0, .002, .02, .006, "0c0c0f", .008) end
	if o.mouth ~= false then dot(0, -.062, .026, .018, "6a1c22", .002) dot(0, -.052, .019, .005, "f6f3ee", .003) else dot(0, -.062, .022, .004, "7a4238", .002) end
	local sleeve = o.sleeve or skin
	for s, g in { L = 1, R = -1 } do
		dab(o.top, function() m:tube({ { 1.484, 0, 0 }, { 1.480, .034, .038 }, { 1.466, .060, .066 }, { 1.44, .077, .081 }, { 1.36, .080, .083 }, { 1.24, .078, .081 }, { 1.215, .070, .074 } }, .245 * g, 2.8, mid("S" .. s, "E" .. s, 1.20, 1.08), 12) end)
		dab(sleeve, function() local k = o.sleeve and 1 or .76 m:tube({ { 1.225, .074 * k, .078 * k }, { 1.17, .074 * k, .077 * k }, { 1.141, .073 * k, .076 * k }, { 1.10, .072 * k, .075 * k }, { 1.0, .068 * k, .073 * k }, { .90, .064 * k, .070 * k }, { .885, .05 * k, .055 * k } }, .245 * g, 2.8, mid("S" .. s, "E" .. s, 1.20, 1.08), 12) end)
		dab(skin, function() m:tube({ { .895, .022, .040 }, { .86, .027, .050 }, { .78, .027, .052 }, { .73, .022, .046 }, { .715, 0, 0 } }, .245 * g, 3, on("W" .. s), 10) m:cord({ V(.245 * g, .855, .045), V(.245 * g, .82, .075), V(.245 * g, .78, .085) }, .017, on("W" .. s)) end)
		local low = o.shorts and skin or o.pants
		dab(o.pants, function() m:tube({ { 1.02, 0, 0 }, { 1.0, .075, .088 }, { .93, .088, .104 }, { .72, .085, .095 }, { .56, .080, .086 }, { .52, .079, .085 } }, .095 * g, 3.4, mid("J" .. s, "K" .. s, .58, .44), 12) end)
		dab(low, function() local k = o.shorts and .72 or 1 m:tube({ { .545, .078 * k, .084 * k }, { .50, .079 * k, .085 * k }, { .44, .079 * k, .085 * k }, { .30, .080 * k, .086 * k }, { .07, .084 * k, .090 * k } }, .095 * g, 3.4, mid("J" .. s, "K" .. s, .58, .44), 12) end)
		dab(sh, function() m:grid(12, 6, function(u, v) local z, hw, up, dn = row({ { -.079, 0, -.045, -.05 }, { -.070, .040, -.004, -.077 }, { .02, .050, .010, -.077 }, { .10, .053, -.030, -.077 }, { .185, .044, -.047, -.077 }, { .212, 0, -.066, -.070 } }, v * 5) local a = u * 2 * PI return V(.095 * g + bend(sin(a), 3) * hw, .077 + (up + dn) / 2 + bend(cos(a), 3) * (up - dn) / 2, z) end, on("A" .. s), true) end)
	end
	dab(o.top, function() m:tube({ { 1.494, .055, .052 }, { 1.488, .100, .076 }, { 1.472, .160, .098 }, { 1.448, .200, .114 }, { 1.40, .214, .126 }, { 1.30, .215, .135 }, { 1.20, .209, .138 }, { 1.10, .205, .139 }, { 1.03, .206, .139 }, { .975, .200, .136 }, { .965, 0, 0 } }, 0, 3.4, mid("C", "P", 1.25, 1.03), 24) end)
	dab(o.pants, function() m:tube({ { 1.02, 0, 0 }, { 1.01, .185, .122 }, { .93, .190, .122 }, { .86, .185, .116 }, { .85, 0, 0 } }, 0, 3.6, on "P", 20) end)
	if o.skirt then dab(o.skirt, function() local e = o.hem or .40 m:tube({ { 1.05, .20, .132 }, { .95, .212, .15 }, { .70, .225, .18 }, { e + .02, .240, .205 }, { e, .22, .19 } }, 0, 2.8, function() return "P" end, 24) end) end
	local k = 0 m.paint = function() k += 1 return ink[k] end
	return m:done(M.SmoothPlastic, WHITE)
end
local function pool(name, count, p) local f = model(name) p.Name = "1" p.Parent = f for i = 2, count do local q = p:Clone() q.Name = tostring(i) q.Parent = f end return f end
pool("mobA", 20, shell { hair = "151418", top = "f1f2f5", pants = "343a4c" })
pool("mobB", 20, shell { hair = "1a1719", top = "1b1c20", pants = "8a7a5e", shorts = true, shoe = "d8d8d8" })
pool("mobC", 20, shell { hair = "2a1f1c", top = "76869c", pants = "23252d", shoe = "e2e2e2" })
pool("mobD", 20, shell { hair = "141316", top = "f3f4f8", sleeve = "f3f4f8", pants = "18181c" })
pool("mobE", 16, shell { hair = "1c1618", long = .13, top = "8d8f94", pants = "bfae8c", shoe = "3a3028", skin = "deb096" })
pool("mobF", 16, shell { hair = "4a3024", long = .11, top = "f0ece4", sleeve = "f0ece4", pants = "c9b793", skirt = "c9b793", shoe = "5a4030", skin = "e2b69c" })
pool("robeA", 14, shell { hair = "1a1517", top = "5b4433", sleeve = "7d8796", pants = "4a382a", skirt = "5b4433", hem = .12, shoe = "3a2a22", skin = "c8937a" })
pool("robeB", 14, shell { hair = "15131a", long = .08, top = "5a5f74", sleeve = "8a8474", pants = "4a4e60", skirt = "5a5f74", hem = .12, shoe = "3a2a22", skin = "cc987e" })
pool("guard", 88, shell { hair = "1d1b1d", top = "1f1f24", pants = "17171b", shade = true, mouth = false, skin = "c08c6e" })
pool("samue", 18, shell { hair = "17151a", top = "17181d", sleeve = "17181d", pants = "131419", shade = true, mouth = false, skin = "c8957a" })

-- 白い毛の生き物。両手を上げて立つ
do
	local m, ink = new(), {}
	local function dab(color, f) local from, c = #m.v, hex(color) f() for i = from + 1, #m.v do ink[i] = c end end
	local function fur(cx, cy, cz, rx, ry, rz, n) m:grid(n, n // 2 + 2, function(u, v) local a, b = u * 2 * PI, v * PI local d = V(sin(b) * sin(a), cos(b), sin(b) * cos(a)) local k = 1 + .10 * noise(d.X * 7 + cx * 9, d.Y * 7 + cy * 9, d.Z * 7) + .07 * noise(d.X * 17, d.Y * 17 + cy * 5, d.Z * 17) return V(cx + d.X * rx * k, cy + d.Y * ry * k, cz + d.Z * rz * k) end, nil, true) end
	dab("e4dac4", function() fur(0, .175, 0, .098, .160, .088, 26) fur(0, .285, .006, .070, .085, .066, 18) end) dab("efe7d5", function() fur(0, .415, .010, .086, .074, .076, 26) end)
	dab("dccfb4", function() for _, g in { 1, -1 } do fur(g * .100, .320, .016, .046, .034, .034, 12) fur(g * .142, .365, .026, .032, .052, .032, 12) fur(g * .154, .445, .034, .028, .054, .028, 12) fur(g * .060, .040, .030, .042, .044, .062, 12) fur(g * .076, .468, -.008, .018, .020, .012, 10) end end)
	dab("f4eee0", function() for _, g in { 1, -1 } do fur(g * .154, .502, .038, .030, .032, .026, 12) end fur(0, .392, .076, .030, .024, .026, 12) end)
	dab("8a6a50", function() for _, g in { 1, -1 } do fur(g * .034, .424, .066, .019, .024, .013, 12) end end)
	dab("120f0d", function() for _, g in { 1, -1 } do fur(g * .034, .428, .078, .0130, .0145, .008, 10) end fur(0, .401, .101, .010, .008, .007, 8) fur(0, .376, .094, .014, .009, .008, 8) end)
	local k = 0 m.paint = function() k += 1 return ink[k] end
	local p = m:done(M.Sand, WHITE) p:SetAttribute("Rigid", true) pool("beast", 44, p)
end
-- 振りまわす布。ジーンズの形に切ってある
do
	local m = new()
	for _, g in { 1, -1 } do m:grid(10, 16, function(u, v) local a = u * 2 * PI local k = (1 + .30 * noise(sin(a) * 2 + g * 3, v * 9, cos(a) * 2)) * (v > .97 and .55 or 1) return V(g * (.082 + .075 * math.max(0, v - .25)) + sin(a) * (v < .25 and .098 or .084) * k, -v * .84, cos(a) * .046 * k + .06 * sin(v * 7 + g) * v) end, nil, true) end
	local p = m:done(M.Fabric, hex("7f9dbd"), { DoubleSided = true }) p:SetAttribute("Rigid", true) pool("jeans", 90, p)
end
AFRO:Destroy() for _, p in MASKS do p:Destroy() end
local parts, places = {}, {} for _, p in home:GetDescendants() do if p:IsA("BasePart") then parts[#parts + 1], places[#places + 1] = p, CF(0, -3150, 0) p.CanCollide, p.CanQuery, p.CanTouch = false, false, false end end workspace:BulkMoveTo(parts, places, Enum.BulkMoveMode.FireCFrameChanged)
return finish()
