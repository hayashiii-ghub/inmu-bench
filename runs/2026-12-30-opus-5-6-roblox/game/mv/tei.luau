-- 歩ける家。MV のセットを1軒につなぐ: 前の道 → 石段 → 2階の扉 → 玄関・居間 → 階段で3階の食堂と屋上、下は車庫・地下室・長い廊下
-- 座標は lot（家の前の道の原点からの m）。歩くときだけの部品は Wk…、MV のときだけの部品は Fm… のフォルダに分ける（出し入れは end.luau の show）
local INMU = workspace.INMU
for _, f in INMU:GetChildren() do local n = f.Name:match("^Fm(%u.*)$") if n then local base = INMU:FindFirstChild("Mv" .. n) or INMU[n] for _, p in f:GetChildren() do p.Parent = base end f:Destroy() end end
for _, f in INMU:GetChildren() do if f.Name:match("^Wk%u") then f:Destroy() end end
local LOTCF = lot(0, 0, 0)

-- ───── 道具 ─────
--- 部品を囲む箱の2つの角。o から見た m
local function corners(p, o)
	local cf, h = o:Inverse() * p.CFrame, p.Size / 2 local r, u, l = cf.RightVector, cf.UpVector, cf.LookVector
	local e = V(math.abs(r.X) * h.X + math.abs(u.X) * h.Y + math.abs(l.X) * h.Z, math.abs(r.Y) * h.X + math.abs(u.Y) * h.Y + math.abs(l.Y) * h.Z, math.abs(r.Z) * h.X + math.abs(u.Z) * h.Y + math.abs(l.Z) * h.Z)
	return (cf.Position - e) / S, (cf.Position + e) / S
end
local function touch(a, b, q) local e = .004 return a.X < q[4] - e and b.X > q[1] + e and a.Y < q[5] - e and b.Y > q[2] + e and a.Z < q[6] - e and b.Z > q[3] + e end
local function within(a, b, q) return a.X >= q[1] and a.Y >= q[2] and a.Z >= q[3] and b.X <= q[4] and b.Y <= q[5] and b.Z <= q[6] end
local function kept(name) return INMU:FindFirstChild(name) or folder(name) end
--- 軸にそろった部品 p から、箱 q を抜いた残りを to へ置く
local function split(p, o, q, to)
	local cf = o:Inverse() * p.CFrame local r, u = cf.RightVector, cf.UpVector
	local function axis(v) return math.max(math.abs(v.X), math.abs(v.Y), math.abs(v.Z)) > .9999 end
	if p.ClassName ~= "Part" or not axis(r) or not axis(u) or p.Shape ~= Enum.PartType.Block and p.Shape ~= Enum.PartType.Cylinder then return end
	local a, b = corners(p, o) local A0, B0, Q0, Q1 = { a.X, a.Y, a.Z }, { b.X, b.Y, b.Z }, { q[1], q[2], q[3] }, { q[4], q[5], q[6] }
	local function piece(lo, hi)
		for k = 1, 3 do if hi[k] - lo[k] < .004 then return end end
		local c, z, s = V(lo[1] + hi[1], lo[2] + hi[2], lo[3] + hi[3]) / 2, V(hi[1] - lo[1], hi[2] - lo[2], hi[3] - lo[3]), p:Clone()
		local function along(v) return math.abs(v.X) * z.X + math.abs(v.Y) * z.Y + math.abs(v.Z) * z.Z end
		s.Size, s.CFrame = V(along(r), along(u), along(cf.LookVector)) * S, o * CF(c * S) * cf.Rotation s.Parent = to
	end
	local only = p.Shape == Enum.PartType.Cylinder and (math.abs(r.X) > .9 and 1 or math.abs(r.Y) > .9 and 2 or 3)   -- 丸い棒は、長さの向きにだけ切る
	for k = 1, 3 do if not only or only == k then
		local lo, hi = table.clone(A0), table.clone(B0) hi[k] = math.min(B0[k], Q0[k]) piece(lo, hi)
		lo, hi = table.clone(A0), table.clone(B0) lo[k] = math.max(A0[k], Q1[k]) piece(lo, hi)
		A0[k], B0[k] = math.max(A0[k], Q0[k]), math.min(B0[k], Q1[k])
	end end
end
--- 場所 n の壁に穴 q をあける。かかる部品は Fm… へ移し、残りを切り分けて Wk… へ置く。Wk… の中の物に使うと、その場で切る
local function carve(n, o, ...)
	local own = n:match("^Wk") local base = INMU:FindFirstChild(own and n or "Mv" .. n) or INMU[n] local film, walk = not own and kept("Fm" .. n), own and base or kept("Wk" .. n)
	for _, q in { ... } do
		local hit = {} for _, f in own and { base } or { base, walk } do for _, p in f:GetChildren() do if p:IsA("BasePart") and p.Name ~= "Splat" then local a, b = corners(p, o) if touch(a, b, q) then hit[#hit + 1] = { p, f } end end end end   -- Splat は、食堂の床下にしまってあるカスタードの形
		for _, h in hit do split(h[1], o, q, walk) if h[2] == walk then h[1]:Destroy() else h[1].Parent = film end end
	end
end
--- 場所 n の部品のうち、test に合う物を、歩くときは消す
local function gone(n, o, test) local base, film = INMU:FindFirstChild("Mv" .. n) or INMU[n], kept("Fm" .. n) for _, p in base:GetChildren() do if p:IsA("BasePart") then local a, b = corners(p, o) if test(p, a, b) then p.Parent = film end end end end
--- 見えない壁と床
local function wall(x0, y0, z0, x1, y1, z1) return slab(x0, y0, z0, x1, y1, z1, M.SmoothPlastic, "ffffff", { Transparency = 1, CanQuery = false, CanTouch = false, CastShadow = false, Name = "Fence" }) end
--- 近づくと開く扉。at は、ちょうつがい（床の高さ）。板は at の +x へ w のび、turn 度だけ回って開く。make(w, h) が板を組む
local function door(at, w, h, turn, make)
	local m = Instance.new("Model") m.Name, m.Parent = "Door", home m:SetAttribute("Hinge", here * CF(at.Position * S) * at.Rotation) m:SetAttribute("Turn", turn) m:SetAttribute("Wide", w * S)
	local was, back = here, home here, home = m:GetAttribute("Hinge"), m make(w, h)
	for _, p in m:GetDescendants() do if p:IsA("BasePart") then p:SetAttribute("Home", here:Inverse() * p.CFrame) p.CanCollide, p.CanQuery, p.CanTouch = false, false, false end end here, home = was, back
end
local function plain(color, knob, mat) return function(w, h) slab(0, .01, -.025, w, h, .025, mat or M.Wood, color) for _, g in { 1, -1 } do for _, y in { .18, h * .52 } do slab(.12, y, g * .025 - .006, w - .12, y + h * .40, g * .025 + .006, mat or M.Wood, hex(color):Lerp(Color3.new(), .22)) end ball(V(w - .09, h * .46, g * .06), .032, M.Metal, knob or "a88a4a") end end end
local function iron(w, h) slab(0, .01, -.03, w, h, .03, M.Metal, "3c3a38") for _, g in { 1, -1 } do for k = 0, 3 do slab(.03, .28 + k * .6, g * .03 - .012, w - .03, .34 + k * .6, g * .03 + .012, M.Metal, "2a2928") end slab(w - .14, h * .42, g * .05 - .015, w - .08, h * .56, g * .05 + .015, M.Metal, "7a7670") end end
--- 天井の蛍光灯。向きは x か z
local function tube(x, y, z, long, along, range, bright, color)
	local a, b = along == "x" and long / 2 or .05, along == "x" and .05 or long / 2
	slab(x - a, y - .05, z - b, x + a, y, z + b, M.Neon, "eef6f2", FLAT) slab(x - a - .05, y, z - b - .05, x + a + .05, y + .05, z + b + .05, M.Metal, "a2a69e", FLAT) return glow(V(x, y - .22, z), range, bright, color or "eaf4ee")
end
--- 窓。面は +z を向く。枠・ガラス・カーテン
local function window(x0, y0, x1, y1, z, panes)
	slab(x0 - .07, y0 - .07, z, x1 + .07, y1 + .07, z + .05, M.Metal, "3e4146") slab(x0, y0, z + .03, x1, y1, z + .06, M.Glass, "3a4652", { Reflectance = .22, CanQuery = false })
	for k = 1, (panes or 2) - 1 do local x = x0 + (x1 - x0) * k / (panes or 2) slab(x - .025, y0, z + .05, x + .025, y1, z + .08, M.Metal, "4a4d52") end slab(x0 - .1, y0 - .12, z, x1 + .1, y0 - .06, z + .12, M.Concrete, "a39b8e")
end
local ROCK = { "4a382a", "54402f", "43332a" }
local function rock(k) return vary(ROCK[rng:NextInteger(1, 3)], k or .02) end

-- ───── 前の道と、家の中を写す ─────
do
	local EXACT = { { -60, -.4, -40, 60, -.02, 40 }, { -6.6, 0, -5, 1.55, 3.05, 0 }, { -6.8, 3.05, -5.2, 1.75, 3.17, .35 }, { -6.8, 3.16, -4.6, 1.6, 3.7, -1.2 }, { 1.6, 2.7, -4.3, 2.40, 5.0, -.9 }, { 2.0, 2.28, -9.6, 2.62, 5.6, -4.45 }, { 2.56, 2.28, -7.35, 2.70, 4.73, -5.55 }, { -4.6, 0, -14, 3.2, 6.4, -8.4 }, { -30, 0, -.3, -7.2, 1.3, 0 }, { 2.0, 0, -9.6, 5.4, 2.28, -4.51 } }
	local AREA = { { -4.7, 6.0, -14.1, 3.7, 9.4, -7.4 }, { -3.3, 3.8, -8.5, 2.3, 8.0, -8.3 }, { -22.6, -.1, -10.6, -12, 6, -2.5 } }
	local seen = 0
	local function copy(n, from, to, skip) home = folder("Wk" .. n) for _, p in INMU["Mv" .. n]:GetChildren() do if p:IsA("BasePart") then local a, b = corners(p, from) if not skip(p, a, b) then local q = p:Clone() q.CFrame = to * (from:Inverse() * p.CFrame) q.Parent = home end end end end
	copy("Street", PLACE.street, WALK.street, function(p, a, b)
		for _, e in EXACT do if (a - V(e[1], e[2], e[3])).Magnitude < .02 and (b - V(e[4], e[5], e[6])).Magnitude < .02 then seen += 1 return true end end
		for _, q in AREA do if within(a, b, q) then return true end end
		local c = (a + b) / 2
		if c.X < -7.2 and c.X > -13.4 and c.Z < 1.3 and c.Z > -9 and (p:IsA("MeshPart") or p.Material == M.Wood or p.Material == M.Grass) then return true end   -- 車庫の前の木
		if p.Material == M.Slate and math.abs(c.X - 1.95) < .1 and c.Z < -3.6 then return true end
		return a.Z < -1 and b.Z < .8 and p.Material == M.SmoothPlastic and b.Y > 6.6 and p.Size.Y < .2 and c.X > -8 and c.X < 8 and a.Z > -8.7 and p.Shape == Enum.PartType.Cylinder   -- 電柱から、なくした家へのびる線
	end)
	assert(seen == #EXACT, "通りの、消す部品が見つからない " .. seen)
	copy("House", PLACE.house, WALK.house, function(p, a, b) return p.Material == M.Glass and p.Transparency > .3 and (b - a).Magnitude < 1 or within(a, b, { -3.45, -.01, 5.6, -1.32, 2.1, 8.75 }) or within(a, b, { -1.45, -.01, 8.65, -1.28, 2.85, 8.9 }) end)
end
here = WALK.house home = INMU.WkHouse
carve("WkHouse", WALK.house, { -1.06, -.001, 11.80, -.82, 2.12, 13.40 }, { -3.4, 2.7, 4.55, -1.32, 2.9, 7.45 }, { -2.6, 2.5, -.3, 2.8, 2.8, -.15 })
do local before = home here = WALK.house   -- 居間から見える、台所の横の出っぱりのない所の幅木
	slab(-.96, 2.06, 11.76, -.84, 2.14, 13.44, M.Wood, "3a2016") slab(-.96, 0, 11.74, -.84, 2.14, 11.80, M.Wood, "3a2016") slab(-.96, 0, 13.40, -.84, 2.14, 13.46, M.Wood, "3a2016") home = before
end
-- MV の廊下は、歩くには細い。明るい廊下は階段の側の壁を1.8m奥へ、暗い廊下は右の壁を1m外へ、歩くときだけずらす
for _, p in INMU.WkHouse:GetChildren() do if p:IsA("BasePart") then
	local a, b = corners(p, WALK.house) local x0, x1 = a.X, b.X local function far(x) return x > -1.3 and x or x * 1.268 - .888 end
	if a.Z > 4.55 and b.Z < 9.75 then x0 = far(x0) if b.Z > 4.75 then x1 = far(x1) end   -- 玄関との仕切りは、玄関の側の端を動かさない
	elseif a.Z > 9.55 and b.Z < 14.15 and x1 > .7 then if x0 > .7 then x0 += 1 end if x1 < 1.2 then x1 += 1 end end
	if x0 ~= a.X or x1 ~= b.X then local cf = WALK.house:Inverse() * p.CFrame if p.Shape == Enum.PartType.Block then p.Size = V((x1 - x0) * S, p.Size.Y, p.Size.Z) end p.CFrame = WALK.house * CF((x0 + x1) / 2 * S, cf.Y, cf.Z) * cf.Rotation end
end end
here = LOTCF home = folder "WkTei"

-- ───── 地面。階段が通る所は、街の地面にも穴をあける ─────
do
	local x0, x1, z0, z1 = -14.0, -5.15, -13.95, -7.25
	for _, q in { { -60, -40, x0, 40 }, { x1, -40, 60, 40 }, { x0, -40, x1, z0 }, { x0, z1, x1, 40 } } do slab(q[1], -.4, q[2], q[3], -.02, q[4], M.Concrete, "8f8d88") end
	carve("Town", LOTCF, { x0, -1.5, z0, x1, .2, z1 })
	-- 道・敷地・向かいの並びにかかる街の家は、歩くときは消す（家の屋根は、壁といっしょに消す）
	local KEEPOUT, felled = { { -62, -.8, 62, 10.2 }, { -23, -16.8, 20, 1.2 }, { -31, 9, 31, 22.6 } }, {}
	local function over(a, b) for _, q in KEEPOUT do if a.X < q[3] and b.X > q[1] and a.Z < q[4] and b.Z > q[2] then return true end end end
	gone("Town", LOTCF, function(p, a, b) if p.Name == "Veil" or b.X - a.X > 200 or p:IsA("MeshPart") or p.Material == M.Asphalt then return false end if over(a, b) then felled[#felled + 1] = (a + b) / 2 return true end end)
	gone("Town", LOTCF, function(p, a, b) if p:IsA("MeshPart") then local c = (a + b) / 2 for _, f in felled do if math.abs(f.X - c.X) < .6 and math.abs(f.Z - c.Z) < .6 then return true end end end end)
	gone("Trees", LOTCF, function(p, a, b) local c = (a + b) / 2 return over(c, c) end)
end
-- トタンの家は、玄関にかからない奥行きに
slab(-6.6, 0, -3.6, 1.55, 3.05, 0, M.Metal, "7288a0") slab(-6.8, 3.05, -3.68, 1.75, 3.17, .35, M.CorrodedMetal, "5b6068") slab(-6.8, 3.16, -3.6, 1.6, 3.7, -1.2, M.Concrete, "77736b") slab(1.6, 2.7, -3.66, 2.40, 5.0, -.9, M.Concrete, "eceae4")
slab(-30, 0, -.3, -20, 1.3, 0, M.Concrete, "9d9c96") slab(2.45, 0, -9.6, 5.4, 2.28, -4.51, M.Concrete, "a59a86")
slab(2.60, 2.28, -9.6, 2.62, 5.6, -4.45, M.SmoothPlastic, "c9a283") carve("WkTei", LOTCF, { 2.55, 2.28, -7.35, 2.66, 4.70, -5.55 }) carve("WkStreet", LOTCF, { 2.55, 2.28, -7.35, 2.66, 4.70, -5.55 }, { 1.5, .02, -15.1, 2.68, 11.5, -9.9 })
slab(2.58, 4.66, -7.42, 2.68, 4.76, -5.48, M.Metal, "0d0d10") for _, z in { -7.42, -5.55 } do slab(2.58, 2.28, z, 2.68, 4.70, z + .07, M.Metal, "0d0d10") end
door(CF(2.70, 2.28, -7.25) * A(0, -PI / 2, 0), 1.6, 2.35, 100, function()   -- 金の格子の黒い扉。板は +z へのびて、外へ開く
	slab(0, .02, -.05, 1.6, 2.35, 0, M.SmoothPlastic, "101013") for _, x in { .25, .63, 1.11, 1.39 } do slab(x - .015, .30, -.065, x + .015, 2.1, -.045, M.Metal, "c79a3c", { Reflectance = .2 }) end
	for _, q in { { .25, .63 }, { 1.11, 1.39 } } do slab(q[1], .32, -.052, q[2], 2.08, -.047, M.Glass, "3d5470", GLASS) for k = 0, 4 do slab(q[1], .30 + k * .445, -.065, q[2], .325 + k * .445, -.045, M.Metal, "c79a3c", { Reflectance = .2 }) end end
	slab(.83, .90, -.14, .89, 1.36, -.10, M.Metal, "d0a448", { Reflectance = .3 }) for _, y in { .95, 1.30 } do slab(.845, y, -.11, .875, y + .03, -.04, M.Metal, "d0a448", { Reflectance = .3 }) end slab(.83, .95, .02, .87, 1.35, .06, M.Metal, "b8bcc2", { Reflectance = .2 })
end)

-- ───── 母屋の外側。1階は車庫、2階は居間、3階は食堂、いちばん上が屋上 ─────
local WALL, BASE, BAND, TILE = "b5ab9d", "8b857b", "9a9184", "c2997b"
slab(-19.9, 0, -.90, -13.4, 2.18, -.75, M.Concrete, BASE) slab(-8.3, 0, -.90, -5.0, 2.18, -.75, M.Concrete, BASE) slab(-13.4, 2.02, -.90, -8.3, 2.18, -.75, M.Concrete, BASE) slab(-19.9, 2.18, -.90, -5.0, 9.99, -.75, M.Concrete, WALL)
slab(-19.9, 0, -15.25, -19.75, 9.99, -.90, M.Concrete, WALL) slab(-19.75, 0, -15.25, -5.0, 5.6, -15.1, M.Concrete, WALL) slab(-19.75, 5.6, -15.25, -14.6, 9.99, -15.1, M.Concrete, WALL) slab(-9.2, 5.6, -15.25, -5.0, 9.99, -15.1, M.Concrete, WALL)
slab(-5.15, 0, -15.1, -5.0, 9.99, -11.8, M.Concrete, WALL) slab(-5.15, 5.1, -11.8, -5.0, 9.99, -10, M.Concrete, WALL) slab(-5.15, 0, -3.7, -5.0, 9.99, -.90, M.Concrete, WALL)
for _, y in { 2.18, 5.10, 9.72 } do slab(-19.98, y, -.76, -4.95, y + .16, -.68, M.Concrete, BAND) slab(-19.98, y, -15.25, -19.89, y + .16, -.68, M.Concrete, BAND) end
for _, x in { -14.9, -9.9 } do slab(x - .01, 2.34, -.752, x + .01, 9.72, -.745, M.Concrete, "8f8679", FLAT) end
window(-18.7, 2.95, -15.5, 4.55, -.75, 3) window(-14.2, 2.95, -10.6, 4.55, -.75, 3) window(-9.2, 3.2, -7.6, 4.4, -.75, 2) window(-18.4, 6.0, -15.6, 8.3, -.75, 2) window(-14.0, 6.0, -10.8, 8.3, -.75, 2) window(-9.2, 6.4, -7.4, 8.0, -.75, 2) window(-18.6, .75, -16.6, 1.65, -.75, 2)
-- 3階のベランダ
slab(-18.9, 5.26, -.75, -10.3, 5.40, .30, M.Concrete, "a8a093") for k = 0, 43 do slab(-18.85 + k * .197, 5.40, .22, -18.82 + k * .197, 6.36, .25, M.Metal, "6d6a64") end slab(-18.9, 6.34, .20, -10.3, 6.40, .27, M.Metal, "6d6a64") for _, x in { -18.88, -10.36 } do slab(x, 5.40, -.72, x + .04, 6.38, .25, M.Metal, "6d6a64") end
slab(-7.0, 5.7, -.74, -6.2, 6.4, -.40, M.Metal, "d6d6d0") slab(-6.9, 5.76, -.40, -6.3, 6.34, -.37, M.Metal, "8a8c8a") pole(V(-5.4, 0, -.68), V(-5.4, 9.9, -.68), .05, M.Metal, "8f8a80")
-- 門から玄関までの、落ちないための見えない壁
wall(4.78, 2.2, -9.6, 4.92, 7, -.3) wall(2.44, 2.9, -4.4, 2.58, 7, -.3)

-- ───── 車庫 ─────
slab(-13.6, -.02, -7.25, -7.25, .012, -.76, M.Concrete, "8a8780") slab(-13.4, -.02, -.76, -8.3, .012, 1.05, M.Concrete, "a5a39d") slab(-13.75, 0, -7.4, -13.6, 2.05, -.90, M.Concrete, "a19c93") slab(-7.25, 0, -7.4, -7.10, 2.05, -.90, M.Concrete, "a19c93") slab(-13.75, 2.03, -7.4, -7.10, 2.17, -.90, M.Concrete, "77736c")
slab(-13.6, 0, -7.4, -8.9, 2.05, -7.25, M.Concrete, "a19c93") slab(-7.3, 0, -7.4, -7.25, 2.05, -7.25, M.Concrete, "a19c93") slab(-13.4, 1.86, -.98, -8.3, 2.03, -.90, M.Metal, "b5bab9") for k = 0, 3 do pole(V(-13.4, 1.90 + k * .03, -1.05 - k * .03), V(-8.3, 1.90 + k * .03, -1.05 - k * .03), .05, M.Metal, "c3c7c6") end   -- 巻き上げたシャッター
tube(-10.4, 2.02, -4.6, 1.3, "x", 7, .8) tube(-10.4, 2.02, -2.2, 1.3, "x", 6, .5)
slab(-13.55, 0, -7.2, -13.0, 1.7, -5.2, M.Metal, "5f656c") for k = 0, 2 do slab(-13.0, .5 + k * .5, -7.15, -12.98, .53 + k * .5, -5.25, M.Metal, "3d4147") end   -- 棚と、タイヤ
for k = 0, 3 do pole(V(-7.9, .11 + k * .21, -1.7), V(-7.9, .30 + k * .21, -1.7), .32, M.SmoothPlastic, "1b1b1e") pole(V(-7.9, .10 + k * .21, -1.7), V(-7.9, .31 + k * .21, -1.7), .17, M.Metal, "77797d") end
do   -- 黒い車。MV で走る車を、止めた形で写す
	local m, at = INMU.MvStreet:FindFirstChild("sedan"), LOTCF * CF(V(-11.35, .012, -4.0) * S) * A(0, -PI / 2, 0)
	for _, p in m:GetDescendants() do if p:IsA("BasePart") then local q = p:Clone() q.CFrame = at * p:GetAttribute("Home") q:SetAttribute("Home", nil) q.CanCollide, q.CanQuery = false, true q.Parent = home end end
	wall(-12.35, 0, -6.75, -10.35, 1.05, -1.25) wall(-12.15, 1.05, -5.4, -10.55, 1.5, -3.2)
end

-- ───── 2階から車庫と地下室への階段 ─────
-- 北へ下りると1階の踊り場。東へ回ると車庫、西へ回ると、居間と車庫の下を通って、地下室の西の扉へ下りる
do
	local C, D, TOP, FLOOR = "a29c92", "8d877d", "6f6a62", "4a4540"   -- 壁、段、天井、地下の床
	-- 2階と、吹き抜け
	slab(-11.6, 2.05, -13.95, -11.5, 5.03, -7.45, M.Concrete, C) slab(-11.6, -.4, -13.95, -7.1, 5.03, -13.8, M.Concrete, C) slab(-7.25, 2.17, -13.8, -7.1, 5.03, -7.4, M.Concrete, C) slab(-11.65, 5.0, -13.95, -7.1, 5.1, -7.4, M.Concrete, TOP)
	slab(-11.5, 2.05, -8.7, -9.0, 2.28, -7.45, M.Concrete, D) slab(-9.35, 2.18, -7.6, -7.25, 5.03, -7.45, M.Concrete, C) slab(-11.5, 2.18, -7.56, -10.95, 5.03, -7.45, M.Concrete, C) slab(-10.95, 4.40, -7.56, -9.35, 5.03, -7.45, M.Concrete, C)
	for k = 0, 7 do slab(-11.5, -.15, -8.7 - (k + 1) * .3, -9.0, 2.28 - (k + 1) * .285, -8.7 - k * .3, M.Concrete, D) slab(-11.5, 2.28 - (k + 1) * .285 - .03, -8.7 - k * .3 - .04, -9.0, 2.28 - (k + 1) * .285 + .004, -8.7 - k * .3, M.Metal, "6d6a64", FLAT) end
	slab(-9.0, -.4, -11.1, -8.9, 3.2, -7.45, M.Concrete, C)
	-- 1階の踊り場と、車庫への通路
	slab(-13.9, -.4, -13.8, -5.25, 0, -11.1, M.Concrete, D) slab(-8.9, -.4, -11.1, -5.25, 0, -7.25, M.Concrete, D)
	slab(-14.0, -.4, -13.95, -11.6, 2.05, -13.8, M.Concrete, C) slab(-7.1, -.4, -13.95, -5.15, 2.17, -13.8, M.Concrete, C) slab(-5.25, -.4, -13.8, -5.15, 2.17, -7.25, M.Concrete, C) slab(-7.25, -.4, -7.4, -5.25, 2.05, -7.25, M.Concrete, C)
	slab(-14.0, 2.05, -13.95, -11.6, 2.16, -7.4, M.Concrete, TOP) slab(-7.25, 2.05, -13.8, -5.15, 2.17, -7.25, M.Concrete, TOP)
	-- 地下室への階段と、下の踊り場
	slab(-14.0, -4.8, -13.8, -13.9, 2.05, -7.4, M.Concrete, C) slab(-14.0, -4.8, -7.4, -13.9, -.4, -1.6, M.Concrete, C) slab(-11.6, -4.8, -11.1, -11.5, 2.05, -7.4, M.Concrete, C) slab(-11.6, -4.8, -7.4, -11.5, -.4, -4.0, M.Concrete, C)
	for k = 0, 14 do local z, y = -11.1 + k * .3, -(k + 1) * .30667 slab(-13.9, y - .5, z, -11.6, y, z + .3, M.Concrete, D) slab(-13.9, y - .03, z + .26, -11.6, y + .004, z + .3, M.Metal, "6d6a64", FLAT) end
	slab(-13.9, -4.8, -11.25, -11.6, -.4, -11.1, M.Concrete, C) slab(-13.9, -1.5, -7.45, -11.6, 2.05, -7.4, M.Concrete, C) slab(-14.0, -1.5, -7.4, -11.5, -1.35, -1.6, M.Concrete, TOP) slab(-14.0, -4.8, -1.7, -11.5, -1.35, -1.6, M.Concrete, C) slab(-14.0, -4.8, -6.6, -11.5, -4.6, -1.6, M.Concrete, FLOOR)
	slab(-11.6, -4.8, -4.05, -10.9, -4.6, -1.75, M.Concrete, FLOOR) slab(-11.5, -4.8, -4.15, -11.1, -1.35, -4.0, M.Concrete, C) slab(-11.6, -4.8, -1.8, -11.1, -1.35, -1.6, M.Concrete, C) slab(-11.6, -2.3, -4.0, -11.1, -1.35, -1.8, M.Concrete, C)
	tube(-9.4, 4.95, -10.6, 1.0, "z", 8, .75) for _, q in { { -10.25, 1.75, -12.5, .5 }, { -12.75, 1.75, -12.4, .5 }, { -7.0, 1.75, -10.2, .55 }, { -12.75, -1.8, -4.4, .75 } } do glow(V(q[1], q[2], q[3]), 5.5, q[4], "ffe6c4", { Shadows = false }) end
	for _, q in { { -12.75, 2.05, -12.4 }, { -7.0, 2.05, -10.2 }, { -12.75, -1.5, -4.4 } } do slab(q[1] - .1, q[2] - .05, q[3] - .3, q[1] + .1, q[2], q[3] + .3, M.Neon, "ffe9c8", FLAT) end
	for _, q in { { -9.37, PI, -95 }, { -10.93, 0, 95 } } do door(CF(q[1], 2.28, -7.40) * A(0, q[2], 0), .78, 2.10, q[3], plain("2c1812")) end
	for _, q in { { -8.88, 0, -100 }, { -7.32, PI, 100 } } do door(CF(q[1], 0, -7.32) * A(0, q[2], 0), .78, 2.0, q[3], iron) end
	carve("Cellar", PLACE.cellar, { -5.25, -.001, -1.3, -3.95, 2.3, .9 }) for _, q in { { -3.99, -PI / 2, 90 }, { -1.81, PI / 2, -90 } } do door(CF(-11.5, -4.6, q[1]) * A(0, q[2], 0), 1.09, 2.28, q[3], iron) end
end

-- ───── 2階から3階への階段、3階の廊下、屋上への階段 ─────
-- 奥（-z）から、3階への階段、廊下、屋上への階段の3列。どれも幅は2.5m。ふもとは、カメラがうしろに下がれるだけあける
do
	local W, OAK = "e6e1d6", "b0703e"
	for k = 0, 8 do local x = -4.65 + k * .3 slab(x, 2.28 + (k + 1) * .32444 - .42, -11.65, x + .3, 2.28 + (k + 1) * .32444, -9.05, M.Wood, OAK) slab(x - .03, 2.28 + (k + 1) * .32444 - .03, -11.65, x + .3, 2.28 + (k + 1) * .32444 + .008, -9.02, M.Wood, "c8854c") end
	for k = 0, 9 do local x = -4.65 + k * .3 pole(V(x, 2.30 + k * .32444, -8.99), V(x, 3.15 + k * .32444, -8.99), .018, M.Metal, "26262a", QUIET) end beam(V(-4.68, 3.13, -8.99), V(-1.95, 6.08, -8.99), .05, .05, M.Wood, "7a452a", QUIET)
	slab(-1.95, 5.06, -11.75, 2.47, 5.2, -3.85, M.WoodPlanks, "c0966a") slab(-5.0, 5.06, -9.05, -1.95, 5.2, -3.85, M.WoodPlanks, "c0966a") slab(-5.02, 5.03, -11.75, -4.98, 5.28, -9.0, M.SmoothPlastic, W)
	for k = 0, 9 do pole(V(-4.9 + k * .325, 5.2, -8.95), V(-4.9 + k * .325, 6.05, -8.95), .018, M.Metal, "26262a", QUIET) end slab(-5.0, 6.05, -8.98, -1.9, 6.10, -8.92, M.Wood, "7a452a") wall(-5.0, 5.2, -9.0, -1.98, 6.3, -8.9)
	-- まわりの壁。外はタイル、中は白
	slab(-5.0, 0, -3.85, 2.62, 8.3, -3.70, M.Concrete, TILE) slab(-5.0, 0, -11.90, 2.62, 8.3, -11.75, M.Concrete, TILE) slab(2.47, 0, -11.75, 2.60, 4.88, -8.85, M.Concrete, TILE)
	slab(-4.98, 5.2, -11.75, 2.47, 8.2, -11.72, M.SmoothPlastic, W) slab(-4.98, 5.2, -3.88, 2.47, 8.3, -3.85, M.SmoothPlastic, W) slab(-5.0, 5.2, -11.72, -4.97, 8.2, -6.8, M.SmoothPlastic, W) slab(-5.0, 5.2, -4.8, -4.97, 8.3, -3.88, M.SmoothPlastic, W) slab(-5.0, 7.4, -6.8, -4.97, 8.3, -4.8, M.SmoothPlastic, W)
	-- 東の壁は、廊下と、屋上への階段のふもとの所を大きなガラスにする。すけた部品はカメラをさえぎらないので、すぐうしろが壁でも、背中が大写しにならない
	for _, q in { { 4.88, -11.75, 8.3, -8.95 }, { 4.88, -8.95, 5.50, -3.85 }, { 8.0, -8.95, 8.3, -6.40 }, { 5.50, -3.95, 8.3, -3.85 } } do slab(2.47, q[1], q[2], 2.60, q[3], q[4], M.Concrete, TILE) slab(2.44, math.max(5.2, q[1]), q[2], 2.47, q[3], q[4], M.SmoothPlastic, W) end
	for _, q in { { 8.3, -6.62, 12.4, -6.40 }, { 8.3, -3.95, 12.4, -3.85 }, { 12.4, -6.62, 13.45, -3.85 } } do slab(2.47, q[1], q[2], 2.60, q[3], q[4], M.Concrete, "b9b0a2") end
	slab(2.52, 5.50, -6.40, 2.55, 12.4, -3.95, M.Glass, "d4e4ec", { Transparency = .75, Reflectance = .05, CastShadow = false }) for _, z in { -6.40, -4.00 } do slab(2.49, 5.50, z, 2.58, 12.4, z + .05, M.Metal, "3e4146", FLAT) end for _, y in { 5.50, 12.35 } do slab(2.49, y, -6.40, 2.58, y + .05, -3.95, M.Metal, "3e4146", FLAT) end
	slab(2.52, 5.50, -8.95, 2.55, 8.0, -6.40, M.Glass, "d4e4ec", { Transparency = .75, Reflectance = .05, CastShadow = false }) slab(2.49, 5.50, -8.95, 2.58, 8.0, -8.90, M.Metal, "3e4146", FLAT) for _, y in { 5.50, 7.95 } do slab(2.49, y, -8.95, 2.58, y + .05, -6.40, M.Metal, "3e4146", FLAT) end
	slab(-5.0, 8.2, -11.90, 2.62, 8.45, -6.50, M.Concrete, "8f8a82") for _, q in { { -5.0, -11.92, 2.64, -11.75 }, { 2.47, -11.75, 2.64, -6.62 } } do slab(q[1], 8.45, q[2], q[3], 8.85, q[4], M.Concrete, TILE) end
	window(-1.9, 5.9, .3, 7.4, -3.70, 2)
	-- 20段で屋上へ。小屋の屋根を階段にそって下げると、登るときにカメラが天井に押されて背中に寄るので、平らにする
	for k = 0, 19 do local x, y = 1.35 - k * .262, 5.2 + (k + 1) * .29 slab(x - .262, y - .5, -6.40, x, y, -3.88, M.Concrete, "a8a297") slab(x - .04, y - .03, -6.40, x + .012, y + .006, -3.88, M.Metal, "6d6a64", FLAT) end
	for k = 0, 10 do local x, y = 1.2 - k * .5, 5.3 + k * .553 pole(V(x, y, -6.44), V(x, y + .95, -6.44), .018, M.Metal, "26262a", QUIET) end beam(V(1.35, 6.15, -6.44), V(-3.85, 11.9, -6.44), .05, .05, M.Wood, "7a452a", QUIET)
	for _, z in { -6.55, -3.775 } do slab(-4.4, 8.3, z - .075, 2.62, 13.45, z + .075, M.Concrete, "b9b0a2") end slab(-3.9, 8.28, -3.90, 2.44, 8.34, -3.85, M.Metal, "6d6a64", FLAT)
	slab(-5.0, 8.2, -6.50, -3.9, 9.99, -3.85, M.Concrete, "b9b0a2") slab(-4.6, 13.40, -6.69, 2.70, 13.52, -3.64, M.Concrete, "8f8a82") slab(-4.4, 13.05, -6.48, -4.3, 13.40, -3.85, M.Concrete, "b9b0a2")
	slab(-4.46, 10.99, -6.64, -4.28, 13.40, -6.45, M.Metal, "3e4146") slab(-4.46, 10.99, -3.87, -4.28, 13.40, -3.69, M.Metal, "3e4146") tube(-4.1, 13.32, -5.16, .9, "z", 5, .7) wall(-4.75, 13.5, -6.75, -4.45, 16, -3.6)   -- 室外機から小屋の屋根へ跳びのって、裏へ落ちないように
	carve("Roof", CF(), { 7.0, -.05, 3.95, 8.2, 3, 6.4 })
	for _, q in { { 0, -10.1 }, { .9, -5.1 } } do slab(q[1] - .35, 8.14, q[2] - .35, q[1] + .35, 8.2, q[2] + .35, M.Neon, "fff4e4", FLAT) end glow(V(-.4, 7.6, -8.2), 8, .95, "fff4e4") glow(V(-2.2, 11.6, -5.1), 6, .7, "fff4e4") glow(V(-6.0, 4.6, -10.0), 5, .5, "fff4e4", { Shadows = false })
	for k, q in { { .1, "8a4a32" }, { 1.35, "3f5f78" } } do slab(q[1] - .36, 6.35, -11.73, q[1] + .36, 7.25, -11.69, M.Wood, "3a2416", QUIET) slab(q[1] - .30, 6.41, -11.70, q[1] + .30, 7.19, -11.68, M.SmoothPlastic, "efe9da", FLAT) slab(q[1] - .22, 6.52, -11.69, q[1] + .22, 7.08, -11.67, M.SmoothPlastic, q[2], FLAT) end   -- 額と、植木
	pole(V(2.05, 5.2, -11.25), V(2.05, 5.62, -11.25), .17, M.SmoothPlastic, "e4ded2") for k = 0, 8 do local a = k * 2.4 beam(V(2.05, 5.6, -11.25), V(2.05 + cos(a) * (.18 + k * .02), 6.0 + k * .07, -11.25 + sin(a) * (.18 + k * .02)), .07, .02, M.Grass, k % 2 == 0 and "3f6b38" or "4f7d44", QUIET) end
	-- 食堂の入口
	carve("Hall", CF(V(0, -5.8, .5) * S), { 6.2, -.001, 3.0, 7.05, 2.2, 5.0 }, { -9, -1, 8.85, 9, 6, 12 }, { -9, -1, -9, 9, -.13, 12 }, { 6.9, -1, -9, 9, -.005, 12 }) slab(-5.35, 7.36, -6.87, -4.94, 7.50, -4.73, M.Wood, "4a2f20") for _, z in { -6.87, -4.80 } do slab(-5.35, 5.2, z, -4.94, 7.40, z + .07, M.Wood, "4a2f20") end slab(-5.4, 5.05, -6.8, -4.9, 5.206, -4.8, M.Wood, "5a3a26")
	door(CF(-5.10, 5.2, -6.79) * A(0, -PI / 2, 0), .99, 2.14, 100, plain("5a3420")) door(CF(-5.10, 5.2, -4.81) * A(0, PI / 2, 0), .99, 2.14, -100, plain("5a3420"))
end

-- ───── 道の下の広間。左に地下室、右に緑の部屋 ─────
do
	local C, D = "8f8b84", "5c5a55"
	slab(-11.1, -4.8, 2.3, 10.2, -4.6, 6.5, M.Concrete, D) slab(-11.1, -1.2, 2.2, 10.2, -1.1, 6.6, M.Concrete, "77746c") slab(-11.1, -4.6, 6.5, 10.35, -1.2, 6.65, M.Concrete, C) slab(-11.25, -4.6, 2.2, -11.1, -1.2, 6.6, M.Concrete, C)
	-- 部屋との仕切り。まん中が開いている
	slab(-11.1, -4.6, 2.2, -7.4, -1.2, 2.32, M.Concrete, C) slab(-4.4, -4.6, 2.2, 3.0, -1.2, 2.32, M.Concrete, C) slab(-7.4, -2.1, 2.2, -4.4, -1.2, 2.32, M.Concrete, C) slab(6.4, -4.6, 2.2, 10.35, -1.2, 2.32, M.Concrete, C) slab(3.0, -2.1, 2.2, 6.4, -1.2, 2.32, M.Concrete, C)
	for _, q in { { -7.4, -4.4 }, { 3.0, 6.4 } } do slab(q[1] - .08, -4.6, 2.16, q[1] + .04, -2.06, 2.40, M.Metal, "3e4146") slab(q[2] - .04, -4.6, 2.16, q[2] + .08, -2.06, 2.40, M.Metal, "3e4146") slab(q[1] - .08, -2.14, 2.16, q[2] + .08, -2.04, 2.40, M.Metal, "3e4146") end
	for k = 0, 13 do slab(-10.9 + k * 1.55, -4.6, 6.47, -10.87 + k * 1.55, -1.2, 6.5, M.Concrete, "6f6c66", FLAT) end for _, q in { { -1.42, 6.2, .09, "7a7d76" }, { -1.36, 5.9, .05, "8b5a3c" }, { -1.40, 2.65, .07, "72756e" } } do pole(V(-11.1, q[1], q[2]), V(10.2, q[1], q[2]), q[3], M.Metal, q[4], QUIET) end
	for _, x in { -8.6, -2.6, 3.4, 9.0 } do tube(x, -1.22, 4.4, 1.5, "x", 8.5, .85) end
	-- 長い階段。31段で、いちばん下の階へ
	for k = 0, 30 do local x, y = 10.2 + k * .3, -4.6 - (k + 1) * 9.4 / 31 slab(x, y - .5, 2.3, x + .3, y, 6.5, M.Concrete, k % 2 == 0 and "6a6862" or "716f69") slab(x, y + 9.4 / 31 - .03, 2.3, x + .04, y + 9.4 / 31 + .005, 6.5, M.Metal, "a08c3a", FLAT) end
	slab(10.2, -14.2, 2.15, 19.5, -1.0, 2.3, M.Concrete, C) slab(10.2, -14.2, 6.5, 19.5, -1.0, 6.65, M.Concrete, C) beam(V(10.1, -1.05, 4.4), V(19.6, -10.65, 4.4), 4.4, .2, M.Concrete, "77746c")
	for _, z in { 2.42, 6.38 } do beam(V(10.3, -3.72, z), V(19.5, -13.02, z), .05, .05, M.Metal, "b5b1a6", QUIET) for k = 0, 6 do local x = 10.8 + k * 1.4 pole(V(x, -4.22 - (x - 10.3) * 1.0109, z), V(x, -4.22 - (x - 10.3) * 1.0109, z < 4 and z - .12 or z + .12), .015, M.Metal, "8a8780", FLAT) end end
	for k = 0, 2 do local x = 11.8 + k * 3 local y = -2.86 - k * 3.03 box(V(1.3, .05, .1), CF(x, y, 4.4) * A(0, 0, -.79), M.Neon, hex "eef6f2", FLAT) glow(V(x - .2, y - .5, 4.4), 7, .75, "eaf4ee") end
	-- 廊下の手前の広間
	slab(19.5, -14.2, .9, 26.0, -14, 6.5, M.Concrete, "57584f", { Reflectance = .05 }) slab(19.5, -10.7, .9, 26.0, -10.5, 6.65, M.Concrete, "4c4f49") slab(19.5, -14, 6.5, 26.0, -10.5, 6.65, M.Concrete, "6f7269") slab(25.85, -14, .9, 26.0, -10.5, 6.5, M.Concrete, "6f7269") slab(19.4, -14, .85, 19.95, -10.5, 1.0, M.Concrete, "6f7269") slab(25.65, -14, .85, 26.0, -10.5, 1.0, M.Concrete, "6f7269") slab(19.4, -14, .85, 19.5, -10.5, 2.3, M.Concrete, "6f7269")
	tube(22.8, -10.72, 4.0, 1.5, "x", 8, .9) for _, q in { { 24.4, 5.6, .5 }, { 25.1, 5.0, .42 }, { 25.2, 5.9, .38 } } do slab(q[1] - q[3], -14, q[2] - q[3], q[1] + q[3], -14 + q[3] * 1.7, q[2] + q[3], M.WoodPlanks, vary("7a5a3a", .03)) end
end

-- ───── 洞穴。緑の部屋の落とし戸から落ちるか、廊下から岩の道で入る ─────
do
	local C, w = PLACE.cave, folder "WkCave" local before = here
	gone("Cave", C, function(p) return p:IsA("MeshPart") and p.Size.X > 9 * S end) home, here = w, C
	-- 土の床と、まわりの岩。cave.luau と同じ形で、+x の側だけ、床を平らにして口をあける
	local g = new(3) g:grid(48, 40, function(u, v) local x, z = (u - .5) * 13, (v - .5) * 11 local r, flat = math.sqrt((x / 5.4) ^ 2 + (z / 4.6) ^ 2), x > 0 and smooth((1.7 - math.abs(z)) / .8) or 0 return V(x, -.02 + (.10 * noise(x * .9, z * .9, 3) + .04 * noise(x * 3, z * 3, 5) - .06 * (1 - smooth(math.abs(x) - .4)) + 1.1 * smooth((r - .82) / .5)) * (1 - flat), z) end) g:done(M.Ground, hex "5a4430")
	local d = new(3) d:grid(56, 26, function(u, v) local a, b = -u * 2 * PI, (.16 + v * .92) * PI / 2 local k = 1 + .16 * noise(sin(a) * 2.2, v * 4, cos(a) * 2.2) + .07 * noise(sin(a) * 7, v * 13, cos(a) * 7) return V(.9 * (1 - v) + sin(a) * sin(b) * 6.0 * k, -.3 + cos(b) * 5.0 * (1 + .10 * noise(sin(a) * 4, v * 6, cos(a) * 4)), -.4 + cos(a) * sin(b) * 5.2 * k) end, nil, true)
	local keep = {} for _, f in d.f do local c = (d.v[f[1]] + d.v[f[2]] + d.v[f[3]]) / 3 if not (c.X > 3 and math.abs(c.Z) < 1.05 and c.Y < 2.3) then keep[#keep + 1] = f end end assert(#keep < #d.f, "岩の口があいていない") d.f = keep d:done(M.Ground, hex "4a382a", { DoubleSided = true })
	slab(-6, -.5, -5, 6.2, -.02, 5, M.Ground, "4a3828", { Transparency = 1, CanQuery = true, CastShadow = false })
	for k = 0, 27 do local a = k / 28 * 2 * PI if not (sin(a) > .9) then local x, z = sin(a) * 4.75, cos(a) * 4.0 local p = box(V(1.25, 4, .3), CFrame.lookAt(V(x, 1.9, z), V(0, 1.9, 0)), M.SmoothPlastic, WHITE, { Transparency = 1, CanQuery = false, CanTouch = false, CastShadow = false, Name = "Fence" }) end end
	wall(4.4, 0, -1.5, 6.2, 3, -.95) wall(4.4, 0, .95, 6.2, 3, 1.5) wall(3.95, 0, -2.15, 4.5, 4, -1.4) wall(3.95, 0, 1.4, 4.5, 4, 2.15)   -- あとの2枚は、囲いと口の壁のあいだの、体ひとつ分のすき間
	for _, q in { { -6.3, -4.85, -.2, 4.75 }, { 2.0, -4.85, 6.6, 4.75 }, { -.2, -4.85, 2.0, -1.05 }, { -.2, .25, 2.0, 4.75 } } do wall(q[1], 3.9, q[2], q[3], 4.4, q[4]).Name = "Lid" end   -- 岩に登って、囲いの上から外へ出ないように。たて穴の下はあける
	glow(V(-1.8, 2.6, 1.6), 9, .5, "ffd9b0", { Shadows = false }) glow(V(2.6, 2.4, -1.2), 8, .4, "ffe2c4", { Shadows = false }) spot(V(1.2, 4.4, -.9), V(0, 0, -.1), 60, 11, 1.2, "e8eef2")
	for _, q in { { -3.6, 1.9 }, { -2.6, -2.9 }, { 2.9, 2.6 } } do pole(V(q[1], .0, q[2]), V(q[1], .16, q[2]), .035, M.SmoothPlastic, "efe6d0") local f = ball(V(q[1], .21, q[2]), .025, M.Neon, "ffd9a0", FLAT) end
	here = before
	-- 岩の道
	home = INMU.WkTei slab(9.6, -14.3, -3.25, 20.3, -14.004, -1.05, M.Ground, "4f3b2a")
	for k = 0, 11 do local x = 9.9 + k * .86 local h = 2.25 + rng:NextNumber(-.12, .2)
		for _, z in { -3.38, -.92 } do box(V(1.05, 3.2, .62), CF(x, -12.6, z + (z < -2 and -.02 or .02) + rng:NextNumber(-.05, .05)) * A(rng:NextNumber(-.05, .05), rng:NextNumber(-.12, .12), rng:NextNumber(-.05, .05)), M.Slate, rock()) end
		box(V(1.05, .7, 2.9), CF(x, -14 + h + .35, -2.15) * A(rng:NextNumber(-.06, .06), rng:NextNumber(-.08, .08), rng:NextNumber(-.05, .05)), M.Slate, rock())
	end
	for k = 0, 9 do local x = 9.7 + rng:NextNumber(0, 9.8) local s = rng:NextNumber(.12, .3) box(V(s * 1.5, s, s), CF(x, -13.96, k % 2 == 0 and -2.95 or -1.35) * A(rng:NextNumber(0, 3), rng:NextNumber(0, 3), 0), M.Slate, rock(.04), QUIET) end
	for _, x in { 11.6, 16.2 } do pole(V(x, -12.6, -3.0), V(x, -12.35, -2.88), .03, M.Wood, "4a2f20", QUIET) ball(V(x, -12.28, -2.85), .055, M.Neon, "ffd9a0", FLAT) glow(V(x, -12.3, -2.6), 5, .85, "ffb86a", { Shadows = false }) end
	wall(3, -9.2, -29.3, 20, -9.0, -8.8).Name = "Lid"   -- 王の間。玉座に登って、うしろの壁を越えないように
	-- 落とし戸の下の、たて穴。ふたの上に立つと落ちる
	gone("Toko", PLACE.toko, function(p, a, b) return within(a, b, { -1.05, -3.35, -1.05, 1.05, -3.15, 1.05 }) end)
	for _, q in { { 2.5, -4.6, 3.71, -.6 }, { 5.69, -4.6, 6.9, -.6 }, { 3.71, -4.6, 5.69, -3.06 }, { 3.71, -2.04, 5.69, -.6 } } do slab(q[1], -9.62, q[2], q[3], -7.7, q[4], M.Slate, "3f3024") end
	slab(3.74, -4.72, -3.05, 5.66, -4.605, -2.05, M.SmoothPlastic, "ffffff", { Transparency = 1, CanQuery = false, CastShadow = false, Name = "Trap" })
end

-- ───── 廊下の戸口 ─────
do
	local T = PLACE.tunnel
	--- 廊下の壁に口をあける。side は -1 が西、1 が東。z0〜z1 は廊下の座標。n の壁は q で抜く
	local function gate(side, z0, z1, h, n, q)
		carve("Tunnel", T, side < 0 and { -2.95, -.001, z0, -2.05, h, z1 } or { 2.05, -.001, z0, 2.95, h, z1 }) if n then carve(n, PLACE[n:lower()], q) end
		local x0, x1 = side < 0 and 19.3 or 25.3, side < 0 and 20.3 or 26.3 slab(x0, -14.2, z0 - 8, x1, -13.995, z1 - 8, M.Concrete, "4c4f49")
		local x = 22.8 + side * 2.1 slab(x - .05, -14, z0 - 8.09, x + .05, -14 + h + .09, z0 - 8, M.Metal, "2f3134") slab(x - .05, -14, z1 - 8, x + .05, -14 + h + .09, z1 - 7.91, M.Metal, "2f3134") slab(x - .05, -14 + h, z0 - 8, x + .05, -14 + h + .09, z1 - 8, M.Metal, "2f3134")
	end
	--- 廊下の口の、向こうへ開く扉。両開きなら、2枚
	local function leaf(side, z0, z1, h, double, make)
		local x = 22.8 + side * 2.72 local w = double and (z1 - z0) / 2 or z1 - z0
		door(CF(x, -14, z0 - 8) * A(0, -PI / 2, 0), w - .01, h - .02, side < 0 and -96 or 96, make) if double then door(CF(x, -14, z1 - 8) * A(0, PI / 2, 0), w - .01, h - .02, side < 0 and 96 or -96, make) end
	end
	gate(-1, 4.95, 6.75, 2.2)
	gate(-1, -2.6, -1.4, 2.35, "Throne", { 6.3, -.001, 7.5, 7.45, 2.35, 8.7 }) leaf(-1, -2.6, -1.4, 2.35, false, plain("3a1620", "c9a23c"))
	gate(-1, -23.7, -22.3, 2.4, "Chapel", { 8.9, -.001, 6.6, 9.95, 2.4, 8.0 }) leaf(-1, -23.7, -22.3, 2.4, true, plain("4a2f20"))
	gate(1, 1.7, 3.7, 2.5, "Dark", { -13.45, -.001, 8, -12.8, 2.5, 10 }) leaf(1, 1.7, 3.7, 2.5, true, plain("141416", "b8bcc2", M.Metal))
	gate(1, -24.1, -22.7, 2.3, "Room", { -4.9, -.001, 1.5, -4.4, 2.3, 2.9 }) leaf(1, -24.1, -22.7, 2.3, false, plain("d8d4cc", "b8bcc2"))
	gate(1, -38, -36, 2.4)
	slab(26, -14, 1.7, 52.3, -7, 1.95, M.Concrete, "0b0b0c")   -- 暗い会場の手前の壁
	home = folder "WkDark" for _, q in { { 0, -2 }, { -7, 4 }, { 7, 4 }, { -7, -8 }, { 7, -8 } } do glow(V(39 + q[1], -9.6, -14.3 + q[2]), 13, q[1] == 0 and .6 or .35, "dfe6ff", { Shadows = false }) end home = INMU.WkTei   -- MV のときの照明は、曲に合わせて動くので使えない
	for _, z in { -41, -46.2 } do glow(V(22.8, -11.1, z), 8, .8, "e6f2e8") end   -- MV では映らない、廊下の奥の明かり
	-- 突き当たり。大聖堂の大きな扉
	carve("Tunnel", T, { -1.0, -.001, -40.4, 1.0, 2.6, -39.9 }) carve("Nave", PLACE.nave, { -1.0, -.001, 11.9, 1.0, 2.6, 12.5 }) slab(21.7, -14.2, -49.0, 23.9, -13.995, -47.9, M.Concrete, "6a665e")
	for _, q in { { 21.65, 21.8 }, { 23.8, 23.95 } } do slab(q[1], -14, -48.5, q[2], -11.25, -47.92, M.Limestone, "b8b0a0") end slab(21.65, -11.42, -48.5, 23.95, -11.2, -47.92, M.Limestone, "b8b0a0")
	door(CF(21.8, -14, -48.3), .99, 2.56, 96, plain("5a3a24", "c9a23c")) door(CF(23.8, -14, -48.3) * A(0, PI, 0), .99, 2.56, -96, plain("5a3a24", "c9a23c"))
	-- 行き先を選ぶ部屋。4つの扉の向こうは、ここから遠い場所
	local F, G = "d9d4c8", "c9c2b2"
	slab(25.3, -14.2, -47.65, 34.2, -14, -38.05, M.Marble, "8a867c", { Reflectance = .08 }) slab(25.7, -10.9, -47.65, 34.2, -10.7, -38.05, M.SmoothPlastic, F) slab(25.7, -14, -47.65, 34.2, -10.9, -47.5, M.SmoothPlastic, G) slab(25.7, -14, -38.2, 34.2, -10.9, -38.05, M.SmoothPlastic, G) slab(34.0, -14, -47.5, 34.2, -10.9, -38.2, M.SmoothPlastic, G) slab(25.7, -14, -47.5, 25.8, -10.9, -46, M.SmoothPlastic, G) slab(25.7, -14, -44, 25.8, -10.9, -38.2, M.SmoothPlastic, G) slab(25.7, -11.6, -46, 25.8, -10.9, -44, M.SmoothPlastic, G)
	for _, z in { -47.5, -38.23 } do slab(25.8, -14, z, 34.0, -13.86, z + .03, M.Wood, "6d4228", FLAT) end tube(29.9, -10.9, -42.85, 2.4, "x", 9, 1.0, "fff6e8") glow(V(29.9, -12.4, -42.85), 8, .35, "fff6e8", { Shadows = false })
	-- 奥の壁に、屋上の5人の絵
	local function paint(z0, y0, z1, y1, k, c) slab(33.96 - k * .012, -14 + y0, -42.85 + z0, 34, -14 + y1, -42.85 + z1, M.SmoothPlastic, c, FLAT) end
	paint(-1.5, .75, 1.5, 2.55, 1, "3a2416") paint(-1.42, .83, 1.42, 2.47, 2, "c4d2dc") paint(-1.42, 1.28, 1.42, 1.42, 3, "8c8478") paint(-1.42, .83, 1.42, 1.28, 3, "4f7f6c")
	for k, q in { { "1c3a2c", "15181c" }, { "6a2030", "2a1a1c" }, { "2347c0", "2347c0" }, { "1a1a1e", "15181c" }, { "eceae4", "eceae4" } } do local z, y = (k - 3) * .5, k == 3 and .92 or 1.0 paint(z - .11, y, z + .11, y + .42, 4, q[2]) paint(z - .15, y + .40, z + .15, y + .84, 5, q[1]) paint(z - .10, y + .84, z + .10, y + 1.06, 5, "e8b890") paint(z - .11, y + 1.0, z + .11, y + 1.13, 6, "181414") end
	for _, z in { -46.9, -38.8 } do pole(V(33.4, -14, z), V(33.4, -13.5, z), .2, M.SmoothPlastic, "e4ded2") for k = 0, 9 do local a = k * 2.4 beam(V(33.4, -13.52, z), V(33.4 + cos(a) * (.2 + k * .02), -13.1 + k * .08, z + sin(a) * (.2 + k * .02)), .08, .02, M.Grass, k % 2 == 0 and "3f6b38" or "4f7d44", QUIET) end end
	for _, q in { { "shibuya", "渋谷", 28.0, -1, "2f7fd6" }, { "bank", "銀行", 31.6, -1, "3f8f5a" }, { "jeru", "石の街", 28.0, 1, "c9983f" }, { "lane", "裏道", 31.6, 1, "5a4a9c" } } do
		local n, name, x, side, color = table.unpack(q) local z = side < 0 and -47.5 or -38.2 local d = -side   -- 部屋の中の向き
		for _, g in { -1, 1 } do slab(x + g * .62 - .08, -14, math.min(z, z + d * .12), x + g * .62 + .08, -11.55, math.max(z, z + d * .12), M.Wood, color) end slab(x - .70, -11.70, math.min(z, z + d * .12), x + .70, -11.52, math.max(z, z + d * .12), M.Wood, color)
		slab(x - .54, -14, math.min(z + d * .01, z + d * .03), x + .54, -11.70, math.max(z + d * .01, z + d * .03), M.Neon, "e8f0ff", FLAT)
		door(CF(x - .54, -14, z + d * .07), 1.08, 2.28, d > 0 and -100 or 100, plain(color, "e8dcb0"))
		local board = slab(x - .72, -11.48, math.min(z, z + d * .05), x + .72, -11.02, math.max(z, z + d * .05), M.Wood, "2c2420", FLAT) label(board, d > 0 and Enum.NormalId.Back or Enum.NormalId.Front, name, "f6f0e2", Font.new("rbxasset://fonts/families/NotoSansJP.json", Enum.FontWeight.Bold))
		local pad = slab(x - .5, -14, math.min(z, z + d * .28), x + .5, -12, math.max(z, z + d * .28), M.SmoothPlastic, "ffffff", { Transparency = 1, CanCollide = false, CanQuery = false, CastShadow = false, Name = "Warp" }) pad:SetAttribute("To", n)
	end
end

-- 地下をまるごと包む暗い箱。MV に映らない側のすき間から、空が見えないように
for _, q in { { -14.2, -15.4, -92, -14, -.4, 12 }, { 56, -15.4, -92, 56.2, -.4, 12 }, { -14, -15.4, 12, 56, -.4, 12.2 }, { -14, -15.4, -92.2, 56, -.4, -92 }, { -14.2, -15.6, -92.2, 56.2, -15.4, 12.2 }, { -14.2, -.6, -92.2, 56.2, -.4, -39.9 } } do slab(q[1], q[2], q[3], q[4], q[5], q[6], M.SmoothPlastic, "08080a", FLAT) end
for _, n in { "Chapel", "Nave" } do gone(n, PLACE[n:lower()], function(p) return p.Material == M.Neon and p.Transparency > .4 end) end   -- 正面から見る前提の、光の筋
do   -- MV には映らない、天井と床のすき間
	local before = here
	here, home = PLACE.nave, kept "WkNave" for _, g in { -1, 1 } do slab(math.min(g * 4.3, g * 6.9), 7.36, -26, math.max(g * 4.3, g * 6.9), 7.5, 12, M.Limestone, "8f846f") end
	here, home = PLACE.chapel, kept "WkChapel" slab(-8.6, -.1, 8.3, 9.6, -.005, 8.7, M.Marble, "c2bbac")
	here, home = PLACE.throne, kept "WkThrone" slab(-8.7, -.1, -6, -7.15, 0, 9, M.Marble, "c8bcab") for _, z in { -6.2, 8.8 } do slab(-9.0, 0, z, -7.1, 5.1, z + .35, M.Marble, "a59a8a") end
	here, home = before, INMU.WkTei
end

-- ───── 扉の先。MV の場所に、床と囲いと帰りの扉を足す ─────
do
	local before = here
	--- 立っている扉。くぐると、行き先を選ぶ部屋へもどる。面は -z を向く
	local function back(x, z, color)
		for _, g in { -1, 1 } do slab(x + g * .62 - .08, 0, z - .09, x + g * .62 + .08, 2.45, z + .09, M.Wood, color) end slab(x - .70, 2.30, z - .09, x + .70, 2.48, z + .09, M.Wood, color) slab(x - .54, 0, z + .02, x + .54, 2.30, z + .05, M.Neon, "e8f0ff", FLAT) slab(x - .60, 0, z + .05, x + .60, 2.36, z + .09, M.Wood, color)
		door(CF(x - .54, 0, z - .05), 1.08, 2.28, 100, plain(color, "e8dcb0"))
		slab(x - .5, 0, z - .25, x + .5, 2, z + .05, M.SmoothPlastic, "ffffff", { Transparency = 1, CanCollide = false, CanQuery = false, CastShadow = false, Name = "Warp" }):SetAttribute("To", "gate")
	end
	--- 床と、まわりの見えない壁
	local function yard(n, x0, z0, x1, z1)
		here, home = PLACE[n], folder("Wk" .. n:sub(1, 1):upper() .. n:sub(2)) slab(x0 - 1, -1, z0 - 1, x1 + 1, -.004, z1 + 1, M.Concrete, "77756f", { Transparency = 1, CastShadow = false })
		wall(x0 - .3, 0, z0, x0, 8, z1) wall(x1, 0, z0, x1 + .3, 8, z1) wall(x0, 0, z0 - .3, x1, 8, z0) wall(x0, 0, z1, x1, 8, z1 + .3)
	end
	yard("shibuya", -28, -8.5, 25.4, 34) back(0, 14, "2f7fd6")
	yard("bank", -15, -7.6, 18, 15) back(1.5, 12.5, "3f8f5a")
	yard("jeru", -5.2, -21, 5.2, 7) back(0, 6.9, "c9983f")
	slab(-14, 0, 7, -.72, 7.2, 7.6, M.Limestone, "d3c3a3") slab(.72, 0, 7, 14, 7.2, 7.6, M.Limestone, "d3c3a3") slab(-.72, 2.5, 7, .72, 7.2, 7.6, M.Limestone, "d3c3a3") for k = 0, 13 do slab(-14 + k * 2, 7.2, 7, -13 + k * 2, 7.9, 7.6, M.Limestone, "ccba98") end
	yard("lane", -4, -44, 9, 7) back(.55, 6.6, "5a4a9c")
	local function bend(z) return .010 * math.max(0, -z - 12) ^ 1.6 end   -- lane.luau の道の曲がり
	for k = 0, 19 do local a, b = 8 - k * 2.6, 8 - (k + 1) * 2.6 for _, x in { -2.0, 2.8 } do beam(V(x + bend(a), 3, a), V(x + bend(b), 3, b), .3, 6, M.SmoothPlastic, "ffffff", { Transparency = 1, CanQuery = false, CanTouch = false, CastShadow = false, Name = "Fence" }) end end
	here = before
end

-- ───── 歩ける所の、いちばん外の見えない壁 ─────
home = INMU.WkTei
wall(-29.3, 0, -1, -29, 9, 10) wall(24, 0, -1, 24.3, 9, 10) wall(-29, 1.9, 9.6, 24, 9, 9.75) wall(-29, 1.2, -.25, -20, 9, -.05) wall(5.3, .9, 0, 24, 9, .3) wall(-6.6, 3.0, -.1, 1.7, 9, .1) wall(1.6, 1.7, -.1, 2.6, 9, .1) wall(4.75, 1.8, -.2, 5.4, 9, .1)
-- 屋上のふち。階段の口だけあける（屋上の座標）
here = CF() wall(7.45, 0, -.1, 7.75, 5, 3.9) wall(7.45, 0, 6.35, 7.75, 5, 9.35) wall(-7.75, 0, -.1, -7.45, 5, 9.35) wall(-7.75, 0, 9.05, 7.75, 5, 9.35)
for _, g in { -1, 1 } do box(V(8.7, 5, .3), CF(g * 3.75, 2.5, -2.05) * A(0, -g * math.atan2(4.22, 7.4), 0), M.SmoothPlastic, WHITE, { Transparency = 1, CanQuery = false, CanTouch = false, CastShadow = false, Name = "Fence" }) end
return finish()
