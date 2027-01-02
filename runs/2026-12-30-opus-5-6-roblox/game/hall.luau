-- 食堂。曲の最後にパイが飛ぶ石の広間を、屋上の真下の階に組む。形と人の位置は INMU BENCH の hall.js と同じ値
local HALL = CF(V(0, -5.8, .5) * S)   -- 屋上のすぐ下の階
here, home = HALL, folder("Hall")
local meta = Http:JSONDecode(data.hallmeta.Value)
local LO, HI = V(-6.6, 0, -4.7), V(6.6, 4.8, 8.6)   -- 歩ける広さ。手前は、遊ぶ人のうしろにカメラが入るだけ空ける
local MID, LONG = (LO.Z + HI.Z) / 2, HI.Z - LO.Z
local solid = { Transparency = 1, CanCollide = true, CanQuery = true, CastShadow = false }
local ghost = { CanCollide = false, CanQuery = false, CanTouch = false }

-- ───── 完成品から取り出した形 ─────
local raw do local text, i = "", 0 while data:FindFirstChild("shape" .. i) do text ..= data["shape" .. i].Value i += 1 end raw = Enc:DecompressBuffer(Enc:Base64Decode(buffer.fromstring((text:gsub("%s", "")))), Enum.CompressionAlgorithm.Zstd) end
local function baked(name, mat, color, extra, plain, gain)
	for _, h in meta.parts do if h.name == name then
		local em, vi, ni, ci, o = AS:CreateEditableMesh(), {}, {}, {}, h.at
		local lo, hi = V(table.unpack(h.lo)), V(table.unpack(h.hi)) local c = (lo + hi) / 2
		local seed = string.pack("<ffffffzz", lo.X, lo.Y, lo.Z, hi.X, hi.Y, hi.Z, tostring(plain), tostring(gain)) .. buffer.readstring(raw, o, h.v * 12 + h.f * 6)
		for i = 1, h.v do vi[i] = em:AddVertex((lo + (hi - lo) * V(buffer.readu16(raw, o), buffer.readu16(raw, o + 2), buffer.readu16(raw, o + 4)) / 65535 - c) * S) o += 6 end
		for i = 1, h.v do ni[i] = em:AddNormal(V(buffer.readi8(raw, o), buffer.readi8(raw, o + 1), buffer.readi8(raw, o + 2)).Unit) o += 3 end
		for i = 1, h.v do if not plain then ci[i] = em:AddColor(rgb(math.min(255, buffer.readu8(raw, o) * (gain or 1)), math.min(255, buffer.readu8(raw, o + 1) * (gain or 1)), math.min(255, buffer.readu8(raw, o + 2) * (gain or 1))), 1) end o += 3 end
		for _ = 1, h.f do
			local a, b, d = buffer.readu16(raw, o) + 1, buffer.readu16(raw, o + 2) + 1, buffer.readu16(raw, o + 4) + 1 o += 6
			if a ~= b and b ~= d and a ~= d then local ok, f = pcall(em.AddTriangle, em, vi[a], vi[b], vi[d]) if ok then em:SetFaceNormals(f, { ni[a], ni[b], ni[d] }) if not plain then em:SetFaceColors(f, { ci[a], ci[b], ci[d] }) end end end
		end
		local p = AS:CreateMeshPartAsync(fixed(em, seed), { CollisionFidelity = Enum.CollisionFidelity.Box })
		p.CanCollide, p.CanQuery, p.CanTouch, p.Name = false, false, false, name p:SetAttribute("Center", c)
		task.wait()
		return put(p, CF(c * S), mat, color, extra)
	end end
	error("形が無い " .. name)
end
local WHITE = Color3.new(1, 1, 1)

-- ───── 広間 ─────
local OLIVE, WINE, STONE = rgb(166, 158, 134), rgb(150, 120, 104), rgb(178, 168, 142)
local turn = CF(V(0, 0, HI.Z + LO.Z) * S) * A(0, PI, 0)   -- 奥の壁の物を、手前の壁へ写す向き
local function opposite(p) local q = p:Clone() q.CFrame = HALL * turn * (HALL:Inverse() * p.CFrame) q.Parent = home end
for i, name in { "wall", "splay", "frame", "pillar" } do
	local p = baked(name, i == 4 and M.Limestone or M.Plaster, i == 1 and OLIVE or i == 2 and rgb(240, 226, 190) or STONE, { DoubleSided = true }, true)
	if i == 4 then opposite(p) end
end
-- 窓のガラスと、ひし形の鉛の線。ガラスを Neon にすると、画質が上がったときに白く飛んで線が消える
baked("glass", M.SmoothPlastic, rgb(255, 250, 236), { CastShadow = false, Transparency = .02 }, true)
local lead = new()
for _, cx in { -1.79, -.06, 1.70 } do
	local function inside(x, y) return math.abs(x) < .262 and y > 1.228 and y < 2.70 + .147 * (1 - (x / .262) ^ 2) end
	for _, g in { 1, -1 } do for k = -16, 16 do
		local a, b   -- 傾き g の線が、窓の中に入る所と出る所
		for t = -.262, .2621, .004 do local y = 1.95 + (k * .116 + t * g) * .184 / .116 if inside(t, y) then a = a or V(cx + t, y, -5.166) b = V(cx + t, y, -5.166) end end
		if a and (b - a).Magnitude > .02 then lead:cord({ a, b }, .0036) end
	end end
	lead:cord({ V(cx - .262, 2.076, -5.16), V(cx + .262, 2.076, -5.16) }, .011)
end
lead:done(M.Metal, rgb(46, 42, 32), { CastShadow = false })
-- 腰の高さから下の赤い壁と、窓のあいだの板絵
for _, z in { LO.Z, HI.Z } do
	local g = z < 0 and 1 or -1
	for _, q in z < 0 and { { -2.775, .69 }, { -.93, .46 }, { .83, .48 }, { 2.69, .71 }, { -5.0, 1.7 }, { 5.0, 1.7 } } or { { -2.8, .69 }, { -1.1, 1.5 }, { 1.1, 1.5 }, { 2.7, .71 }, { -5.0, 1.7 }, { 5.0, 1.7 } } do box(V(q[2], 1.18, .03), CF(q[1] * g, 1.63, z + .01 * g), M.Plaster, WINE, ghost) end
	box(V(13.2, .05, .05), CF(0, .975, z + .02 * g), M.Limestone, STONE, ghost) box(V(13.2, .05, .05), CF(0, 2.515 + .62, z + .02 * g), M.Limestone, STONE, ghost)
end
for _, g in { 1, -1 } do
	local x = HI.X * g
	box(V(.3, 5, LONG + .4), CF(x + .15 * g, 2.4, MID), M.Plaster, OLIVE)
	for _, y in { .975, 3.135 } do box(V(.05, .05, LONG), CF(x - .02 * g, y, MID), M.Limestone, STONE, ghost) end
	for _, z in { -3.3, 3.9, 7.1 } do box(V(.03, 1.18, 1.5), CF(x - .01 * g, 1.63, z), M.Plaster, WINE, ghost) end
	for _, z in { -1.9, 2.5, 5.5 } do   -- 横の壁の柱
		box(V(.36, 4.8, .5), CF(x - .16 * g, 2.4, z), M.Limestone, STONE) box(V(.5, .16, .66), CF(x - .2 * g, 2.5, z), M.Limestone, STONE, ghost) box(V(.5, .2, .66), CF(x - .2 * g, .1, z), M.Limestone, STONE)
	end
end
box(V(13.8, .3, LONG + .8), CF(0, 4.95, MID), M.Plaster, rgb(92, 82, 62))
for z = -3.7, HI.Z - .4, 1.2 do box(V(13.2, .26, .2), CF(0, 4.68, z), M.Wood, rgb(62, 44, 28), ghost) end
box(V(13.8, 5.2, .3), CF(0, 2.4, HI.Z + .15), M.Plaster, OLIVE)
do   -- 見える壁のすぐうしろに、窓をよけた固い壁を置く。人もカメラも、部屋の外へ出ない
	local z = LO.Z - .13
	for _, q in { { -4.6, 4.62, 0, 4.8 }, { -.925, .73, 0, 4.8 }, { .82, .76, 0, 4.8 }, { 4.55, 4.7, 0, 4.8 }, { 0, 4.6, 0, .95 }, { 0, 4.6, 3.06, 4.8 } } do box(V(q[2], q[4] - q[3], .2), CF(q[1], (q[3] + q[4]) / 2, z), M.Plaster, OLIVE) end
	box(V(4.6, 2.2, .2), CF(0, 2, z), M.Plaster, OLIVE, { CastShadow = false, Transparency = 1 })
end
-- 木の扉
for _, g in { 1 } do
	local x = HI.X * g - .05 * g
	for k = -2, 2 do box(V(.08, 2.2, .235), CF(x, 1.1, .3 + k * .24), M.WoodPlanks, rgb(86, 58, 34), ghost) end
	for _, y in { .45, 1.75 } do box(V(.1, .07, 1.2), CF(x - .02 * g, y, .3), M.Metal, rgb(40, 38, 36), ghost) end
	for _, z in { -.42, 1.02 } do box(V(.16, 2.4, .22), CF(x, 1.2, z), M.Limestone, STONE, ghost) end
	box(V(.16, .24, 1.66), CF(x, 2.42, .3), M.Limestone, STONE, ghost) box(V(.06, .06, .06), CF(x - .1 * g, 1.05, .72), M.Metal, rgb(196, 160, 84), ghost)
end
-- 床: 素焼きのタイル。4×4枚ぶんの絵をくり返す
do
	local n = 512 local rng = Random.new(8) local tone, tint = {}, {} for i = 0, 15 do tone[i], tint[i] = rng:NextNumber(.90, 1.06), rng:NextNumber() end
	local pic = picture(n, n, function(i, j)
		local u, v = i / n * 4, j / n * 4 local k = (v // 1) * 4 + u // 1 local fu, fv = math.abs(u % 1 - .5), math.abs(v % 1 - .5)
		local a, b = i / n * 2 * PI, j / n * 2 * PI local x, y, z = cos(a) * 1.4, sin(a) * 1.4 + cos(b) * 1.4, sin(b) * 1.4
		local cloud = .5 * noise(x * 1.1 + 3, y * 1.1, z * 1.1) + .4 * noise(x * 4, y * 4, z * 4 + 5) + .4 * noise(x * 13, y * 13 + 2, z * 13)
		local edge = smooth((math.max(fu, fv) - .455) / .03) local t = tone[k] * (1 + .16 * cloud) * (1 - .10 * smooth((math.max(fu, fv) - .36) / .1))
		local r, g, bl = 202 + 10 * tint[k], 164 + 16 * tint[k], 130 + 20 * tint[k]
		return (r * (1 - edge) + 128 * edge) * t, (g * (1 - edge) + 108 * edge) * t, (bl * (1 - edge) + 86 * edge) * t
	end)
	local x0, z0, w, d = LO.X, LO.Z - .2, HI.X - LO.X, LONG + .4
	local m = new():grid(16, 12, function(u, v) return V(x0 + u * w, 0, z0 + v * d) end)
	for i, p in m.v do m.t[i] = Vector2.new((p.X * .985 + p.Z * .17) / 1.6, (p.Z * .985 - p.X * .17) / 1.6) end
	local top = m:done(M.SmoothPlastic, WHITE, { Name = "Tiles", CastShadow = false }) top.TextureContent = fixed(pic) top.Reflectance = .02
	box(V(14, .5, LONG + 1), CF(0, -.26, MID), M.Slate, rgb(90, 70, 54), { Name = "Ground" })
end

-- ───── 明かり ─────
local function lamp(class, p, props, aim)
	local o = box(V(.02, .02, .02), aim and CFrame.lookAt(p, aim) or CF(p), M.SmoothPlastic, WHITE, { Transparency = 1, CastShadow = false, CanCollide = false, CanQuery = false, CanTouch = false, Name = "Lamp" })
	local l = Instance.new(class) for k, v in props do l[k] = v end l.Parent = o
end
for _, x in { -1.79, -.06, 1.70 } do lamp("PointLight", V(x, 2.15, -4.62), { Color = rgb(255, 236, 200), Brightness = .8, Range = 9.5, Shadows = false }) end
lamp("SpotLight", V(-2.4, 4.3, 4.6), { Color = rgb(255, 243, 226), Brightness = .6, Range = 60, Angle = 120, Shadows = true }, V(0, .8, -1))
lamp("PointLight", V(0, 3.4, 7), { Color = rgb(255, 232, 200), Brightness = .3, Range = 22, Shadows = false })
lamp("PointLight", V(1.5, 3.6, 1.5), { Color = rgb(255, 238, 214), Brightness = .15, Range = 34, Shadows = false })

-- ───── 食卓と小物 ─────
baked("linen", M.SmoothPlastic, rgb(240, 238, 232), { DoubleSided = true }, true) baked("wood", M.Wood, WHITE, nil, false, 1.45) baked("pewter", M.Metal, rgb(176, 176, 172), nil, true)
baked("china", M.SmoothPlastic, WHITE) baked("food", M.SmoothPlastic, WHITE) baked("steel", M.Metal, rgb(60, 60, 58), nil, true)
opposite(baked("candle", M.Metal, rgb(52, 70, 60), nil, true))
local TOP = .755
--- 白い布を掛けた長い机。手前の遊ぶ所の左右と、奥の配膳台
local function buffet(x, z, w, d)
	box(V(w, .03, d), CF(x, TOP - .015, z), M.SmoothPlastic, rgb(240, 238, 232), ghost)
	for _, q in { { 0, d / 2, w, .012 }, { 0, -d / 2, w, .012 }, { w / 2, 0, .012, d }, { -w / 2, 0, .012, d } } do box(V(q[3], .26, q[4]), CF(x + q[1], TOP - .14, z + q[2]), M.SmoothPlastic, rgb(234, 231, 224), ghost) end
	for _, sx in { -1, 1 } do for _, sz in { -1, 1 } do box(V(.07, .6, .07), CF(x + sx * (w / 2 - .1), .3, z + sz * (d / 2 - .1)), M.Wood, rgb(48, 32, 20), ghost) end end
	box(V(w, TOP, d), CF(x, TOP / 2, z), M.Wood, WHITE, solid)
end
buffet(-3.2, -3.1, 1.1, .55) buffet(3.3, -3.05, 1.1, .55) buffet(-4.4, 1.9, .8, 3.2) buffet(4.4, 1.9, .8, 3.2)
box(V(1.94, TOP, .6), CF(0, TOP / 2, -.3), M.Wood, WHITE, solid)

-- ───── パイ。皿の上に、焼いた生地・カスタード・いちご ─────
local CREAM, CRUST = rgb(250, 196, 70), rgb(196, 132, 66)
local function pie()
	local m = new()
	m:tube({ { .000, 0, 0 }, { .000, .080, .080 }, { .010, .120, .120 }, { .014, .124, .124 }, { .018, .112, .112 }, { .019, 0, 0 } }, 0, 2, nil, 40)
	m = new():tube({ { .078, 0, 0 }, { .076, .030, .030 }, { .066, .066, .066 }, { .052, .092, .092 }, { .046, .100, .100 }, { .058, .104, .104 }, { .058, .114, .114 }, { .044, .118, .118 }, { .016, .092, .092 }, { .014, 0, 0 } }, 0, 2, nil, 48)
	for i, p in m.v do local a, r = math.atan2(p.X, p.Z), math.sqrt(p.X ^ 2 + p.Z ^ 2) if r > .099 then local k = 1 + .035 * sin(a * 18) m.v[i] = V(p.X * k, p.Y + .004 * cos(a * 18), p.Z * k) elseif r > .02 and p.Y > .045 then m.v[i] = p + V(0, .006 * sin(a * 3 + r * 90), 0) end end
	m.paint = function(p) local r = math.sqrt(p.X ^ 2 + p.Z ^ 2) if r > .096 or p.Y < .04 then return CRUST:Lerp(rgb(236, 184, 104), clamp((p.Y - .02) / .045, 0, 1)) end return CREAM:Lerp(rgb(255, 232, 150), clamp((p.Y - .05) / .03, 0, 1)) end
	for k = 0, 5 do local a = k * PI / 3 local c = V(sin(a) * .058, .072, cos(a) * .058) if k == 5 then c = V(0, .086, 0) end
		local at = #m.v m:tube({ { .019, 0, 0 }, { .016, .009, .009 }, { .006, .015, .015 }, { -.004, .014, .014 }, { -.012, .006, .006 }, { -.014, 0, 0 } }, 0, 2, nil, 12) for i = at + 1, #m.v do m.v[i] += c end m.berry = m.berry or at end
	local paint, berry = m.paint, m.berry local seen = {} for i = berry + 1, #m.v do seen[m.v[i]] = true end
	m.paint = function(p) return seen[p] and rgb(206, 34, 42) or paint(p) end
	return m
end
local pieMesh = pie():done(M.SmoothPlastic, WHITE, { Name = "Pie", Reflectance = .03 })
local dish = baked("dish", M.SmoothPlastic, WHITE) dish.Name = "Dish"
--- 皿つきのパイ。原点は皿の底の真ん中
local function servePie(cf, parent, up)
	local f = Instance.new("Model") f.Name = "Pie"
	local d, p = dish:Clone(), pieMesh:Clone() for _, q in { d, p } do q:SetAttribute("Offset", CF(q:GetAttribute("Center") * S + V(0, q == p and .008 * S or 0, 0))) q.CFrame = HALL * CF(cf.Position * S) * cf.Rotation * q:GetAttribute("Offset") q.Parent = f end
	f.PrimaryPart = d f.Parent = parent or home return f
end
for _, g in { -1, 1 } do for k = 0, 4 do servePie(CF(4.4 * g + (k % 2 == 0 and -.14 or .14), TOP, .7 + k * .6) * A(0, k * 1.3, 0)) end end
servePie(CF(-3.35, TOP, -3.1)) servePie(CF(-2.98, TOP, -3.06)) servePie(CF(3.15, TOP, -3.02)) servePie(CF(3.52, TOP, -3.1))
-- 顔につくカスタード。頭の前の面に沿わせ、下へ何本か垂らす。原点は頭の真ん中
do
	local HEADFORM = { { .1425, .098 }, { .128, .1335 }, { .094, .144 }, { -.094, .144 }, { -.128, .1335 }, { -.1425, .098 }, { -.30, .098 } }
	local function edge(a) local d = .092 + .020 * noise(cos(a) * 1.6 + 2, sin(a) * 1.6, 4) + .010 * sin(a * 7 + 1) for _, q in { { -1.75, .10, .050 }, { -1.30, .07, .080 }, { -2.25, .08, .030 }, { -.9, .06, .022 } } do d += q[3] * math.exp(-((a - q[1]) / q[2]) ^ 2) end return d end
	local m = new():grid(72, 12, function(u, v)
		local a = u * 2 * PI - PI local r = v ^ .8 local d = edge(a) * r local x, y = cos(a) * d, sin(a) * d * .98 + .004
		local th = r > .985 and -.004 or .020 * (1 - r ^ 5) ^ .5 + .012 * noise(x * 26, y * 26, 1) * (1 - r ^ 4) + .002
		local _, hw = rowY(HEADFORM, y) local t = x / .144 return V(bend(sin(t), 2.25) * (hw + th), y, bend(cos(t), 2.25) * (hw + th))
	end)
	m.paint = function(p) local k = .5 + .5 * noise(p.X * 30, p.Y * 30, 2) return CREAM:Lerp(rgb(255, 224, 128), clamp(k, 0, 1)) end
	local at = #m.v
	for _, q in { { .040, .052, .013 }, { -.052, -.020, .011 }, { .058, -.030, .010 } } do local k = #m.v m:tube({ { q[3], 0, 0 }, { q[3] * .7, q[3] * .75, q[3] * .75 }, { 0, q[3], q[3] }, { -q[3] * .8, q[3] * .6, q[3] * .6 }, { -q[3], 0, 0 } }, 0, 2, nil, 10) for i = k + 1, #m.v do m.v[i] += V(q[1], q[2], .166) end end
	local base, seen = m.paint, {} for i = at + 1, #m.v do seen[m.v[i]] = true end m.paint = function(p) return seen[p] and rgb(206, 34, 42) or base(p) end
	m:done(M.SmoothPlastic, WHITE, { Name = "Splat", CastShadow = false, Reflectance = .03 }).CFrame = HALL * CF(V(6.5, 2, -1.9) * S)   -- ひな形は柱の中に隠す（床の中だと、下の居間の天井に出る）。場面の外へ出すと、形の中身が消える
end
local film = servePie(CF(.6, .9, .42)) film.Name = "FilmPie"
baked("cup", M.Metal, rgb(176, 176, 172), nil, true).Name = "FilmCup"
pieMesh:Destroy() dish:Destroy()
return "広間 " .. #home:GetChildren()
