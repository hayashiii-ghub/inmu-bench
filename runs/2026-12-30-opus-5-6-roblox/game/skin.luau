-- 絵を貼る物（床・木立の葉・顔）。絵は「プレイ」に持ち越されないので、プレイ中は遊ぶ人の側でも作る
local ROOF = { { 0, -4.08 }, { 7.4, .14 }, { 7.4, 9 }, { -7.4, 9 }, { -7.4, .14 } }
local function fbm(x, y, z, o) local s, a = 0, .5 for _ = 1, o or 4 do s += a * noise(x, y, z) * 1.7 a *= .5 x, y = 1.6 * x - 1.2 * y + 3.1, 1.2 * x + 1.6 * y + 3.1 end return s end

local function makeFloor()
	-- 床: 緑の防水塗装。はけの跡、板の継ぎ目、汚れを場所ごとに計算する
	local FW, FD, FX, FZ = 14.8, 13.08, -7.4, -4.08
	local NX, NZ = 1024, 896
	local rough, bump = buffer.create(NX * NZ), buffer.create(NX * NZ * 4)
	local function mix(a, b, t) return a + (b - a) * clamp(t, 0, 1) end
	local function gam(v) v = clamp(v, 0, 1) return (v <= .0031308 and v * 12.92 or 1.055 * v ^ (1 / 2.4) - .055) * 255 end
	local color = image(NX, NZ, function(i, j)
		local x, z = FX + (i + .5) / NX * FW, FZ + (j + .5) / NZ * FD
		local qx, qy = .866 * x - .5 * z, .5 * x + .866 * z
		local big, m, streak = fbm(x * .55, z * .55, 1.3), fbm(x * 2.3 + 5, z * 2.3 + 5, 7.1), fbm(qx * .7, qy * 6, 3.7)
		local fine = noise(x * 90, z * 90, .5)
		local t = smooth((big * .7 + m * .4 + streak * .35 + .5) / 1.05)
		local r, g, b = mix(.115, .205, t), mix(.205, .295, t), mix(.165, .250, t)
		-- 継ぎ目
		local ry = floor(qy) local jx = math.abs(((qx + 1.7 * (noise(ry * 3.7, .5, 9) + .5)) / 3.6) % 1 - .5) * 3.6 local jy = math.abs(qy % 1 - .5)
		local seam = math.max(1 - smooth((.5 - jy - .004) / .016), (1 - smooth((1.8 - jx - .003) / .016)) * .7) * .34
		r, g, b = mix(r, .36, seam), mix(g, .44, seam), mix(b, .40, seam)
		local dirt = smooth((fbm(x * 1.3 + 9, z * 1.3 + 9, 2.2) - .10) / .36) * .26
		r, g, b = mix(r, .13, dirt), mix(g, .155, dirt), mix(b, .14, dirt)
		local scuff = smooth((fbm(qx * 1.2 + 2, qy * 9 + 2, 5.5) - .22) / .3) * .22
		r, g, b = mix(r, .30, scuff), mix(g, .35, scuff), mix(b, .32, scuff)
		local near = 0   -- 壁ぎわの汚れと影
		for k = 1, 5 do local a, c = ROOF[k], ROOF[k % 5 + 1] local ex, ez = c[1] - a[1], c[2] - a[2] local l = math.sqrt(ex * ex + ez * ez) near = math.max(near, 1 - smooth(((x - a[1]) * -ez + (z - a[2]) * ex) / l / .5)) end
		local k = (1 + .06 * fine) * (1 - .30 * near)
		buffer.writeu8(rough, j * NX + i, clamp(.40 + .22 * m + .18 * dirt / .26 - .12 * smooth(big / .5) + .15 * near, .22, .85) * 255)
		buffer.writef32(bump, (j * NX + i) * 4, noise(x * 26, z * 26, 1) * .45 + noise(x * 5, z * 5, 2) * 1.6 + fine * .16 - seam * 1.2)
		return gam(r * k * 1.26), gam(g * k * 1.12), gam(b * k * 1.0)
	end)
	local ro = image(NX, NZ, function(i, j) return buffer.readu8(rough, j * NX + i) end)
	local no = image(NX, NZ, function(i, j)
		local h = buffer.readf32(bump, (j * NX + i) * 4)
		local nx, ny = h - buffer.readf32(bump, (j * NX + math.min(NX - 1, i + 1)) * 4), buffer.readf32(bump, (math.min(NZ - 1, j + 1) * NX + i) * 4) - h
		nx, ny = nx * .55, ny * .55 local l = 127.5 / math.sqrt(nx * nx + ny * ny + 1) return 127.5 + nx * l, 127.5 + ny * l, 127.5 + l
	end)
	local fl = new():grid(24, 24, function(u, v) return V(FX + u * FW, 0, FZ + v * FD) end)
	local top = fl:done(M.SmoothPlastic, Color3.new(1, 1, 1), { Name = "Floor", CastShadow = false })
	look({ ColorMap = color, NormalMap = no, RoughnessMap = ro }).Parent = top
end

local function lines(name) return data[name].Value:gmatch("[^\n]+") end
local far = { CastShadow = false, CanCollide = false, CanQuery = false, CanTouch = false }
local function makeTrees()
	local back = home home = folder("Trees")
	-- 木立: 葉の束を描いた板を、球の形に散らしたかたまり
	local rng = Random.new(5)
	local leaves = {}
	for k = 1, 300 do leaves[k] = { rng:NextNumber(0, 2 * PI), math.sqrt(rng:NextNumber()) * 57, rng:NextNumber(0, PI), rng:NextNumber(.55, 1.1) } end
	local function leaf(tone)
		local px = table.create(128 * 128)
		for _, q in leaves do
			local cx, cy, c, s = 64 + cos(q[1]) * q[2], 64 + sin(q[1]) * q[2], cos(q[3]), sin(q[3])
			for y = math.max(0, cy // 1 - 6), math.min(127, cy // 1 + 6) do for x = math.max(0, cx // 1 - 6), math.min(127, cx // 1 + 6) do
				local dx, dy = x - cx, y - cy if ((dx * c + dy * s) / 5.8) ^ 2 + ((dy * c - dx * s) / 2.9) ^ 2 < 1 then px[y * 128 + x + 1] = q[4] end
			end end
		end
		return look({ ColorMap = image(128, 128, function(x, y) local l = px[y * 128 + x + 1] local k = (l or .7) * tone return 74 * k, 84 * k, 58 * k, l and 255 or 0 end), RoughnessMap = image(4, 4, function() return 215 end) }, { AlphaMode = Enum.AlphaMode.Transparency })
	end
	local clumps = {}
	for k, tone in { .62, .92, 1.25 } do
		local m = new()
		for _ = 1, 230 do
			local d = rng:NextUnitVector() local r = rng:NextNumber(.45, 1) ^ .4 * (1 + .22 * sin(math.atan2(d.Z, d.X) * 3 + d.Y * 5))
			local c, cf, s, base = V(d.X, d.Y * .85, d.Z) * r, CFrame.lookAt(Vector3.zero, rng:NextUnitVector()), rng:NextNumber(.20, .34), #m.v
			m:grid(1, 1, function(u, v) return c + cf * V((u - .5) * 2 * s, (.5 - v) * 2 * s, (u - .5) * .004) end)
			for i = base + 1, #m.v do m.n[i] = (d + V(0, .35, 0)).Unit end
		end
		clumps[k] = m:done(M.SmoothPlastic, Color3.new(1, 1, 1), { DoubleSided = true, CastShadow = false })
		leaf(tone).Parent = clumps[k]
	end
	local size = clumps[1].Size
	for l in lines("trees") do
		local v = l:split(" ") for i = 1, 5 do v[i] = tonumber(v[i]) end
		local r = v[4]
		local core = box(V(1, 1, 1) * r * 1.5, CF(v[1], v[2] - r * .95, v[3]), M.Grass, rgb(38, 44, 32), far) core.Shape = Enum.PartType.Ball
		for _ = 1, r > 2 and 2 or 1 do
			local p = clumps[v[5] < .7 and 1 or v[5] < 1.1 and 2 or 3]:Clone()
			p.Size = p.Size * r put(p, CF(V(v[1], v[2] - r * .9, v[3]) * S) * A(0, rng:NextNumber(0, 6), 0), M.SmoothPlastic, Color3.new(1, 1, 1), far) p.DoubleSided = true
		end
		if v[3] > -100 then rod(V(v[1], -11, v[3]), V(v[1], v[2] - r, v[3]), r * .07, M.Wood, rgb(62, 52, 44), far) end
	end
	for _, p in clumps do p:Destroy() end
	home = back

end

local HEAD = { { .1425, 0 }, { .1425, .05 }, { .1425, .098 }, { .1387, .118 }, { .128, .1335 }, { .112, .1415 }, { .094, .144 }, { 0, .144 }, { -.094, .144 }, { -.112, .1415 }, { -.128, .1335 }, { -.1387, .118 }, { -.1425, .098 }, { -.1425, 0 } }
-- ───── 顔。黒い目の Roblox らしい絵にして、眠たげな4人と歌うセンターを描き分ける ─────
local ARC = math.rad(56)
local function patch(y1, y0, arc, push) return new():grid(24, 12, function(u, v)
	local a, y = (u - .5) * 2 * arc, y1 + (y0 - y1) * v local _, r = rowY(HEAD, y) r += push
	return V(bend(sin(a), 2.25) * r, y, bend(cos(a), 2.25) * r)
end) end
local function ink(img, arc, y1, y0, list)
	local w, h = img.Size.X, img.Size.Y local px = 2 * arc * .144 / w
	paint(img, function(i, j)
		local X, Y, r, g, b, a = ((i + .5) / w - .5) * 2 * arc * .144, y1 + (y0 - y1) * (j + .5) / h, 0, 0, 0, 0
		for _, q in list do
			local d
			if q[1] == "oval" then d = (math.sqrt(((X - q[2]) / q[4]) ^ 2 + ((Y - q[3]) / q[5]) ^ 2) - 1) * math.min(q[4], q[5]) if q.top then d = math.max(d, Y - q.top) end
			else local vx, vy = q[4] - q[2], q[5] - q[3] local t = clamp(((X - q[2]) * vx + (Y - q[3]) * vy) / (vx * vx + vy * vy), 0, 1) d = math.sqrt((X - q[2] - vx * t) ^ 2 + (Y - q[3] - vy * t + (q.arc or 0) * 4 * t * (1 - t)) ^ 2) - q.r * (q.taper and (1 - q.taper * math.abs(t * 2 - 1)) or 1) end
			local k = clamp(.5 - d / px, 0, 1) * (q.a or 1)
			if k > 0 then local c = q.c local n = k + a * (1 - k) r, g, b = (c[1] * k + r * a * (1 - k)) / n, (c[2] * k + g * a * (1 - k)) / n, (c[3] * k + b * a * (1 - k)) / n a = n end
		end
		if a == 0 then local c = list[1].c return c[1], c[2], c[3], 0 end
		return r, g, b, a * 255
	end)
end
local INK, LIP = { 22, 18, 20 }, { 120, 62, 56 }
local function eyes(o)
	local l = {}
	for _, g in { 1, -1 } do
		if o.lid then l[#l + 1] = { "line", g * .030, o.lid + .001, g * .064, o.lid - .002, r = .0028, c = { 70, 44, 38 } } end
		l[#l + 1] = { "oval", g * .047, -.004, o.rx or .0115, o.ry or .0215, c = INK, top = o.lid }
		if not o.lid then l[#l + 1] = { "oval", g * .047 + .0035, .005, .0038, .0055, c = { 255, 255, 255 } } end
		l[#l + 1] = { "line", g * .026, .040 + (o.inn or 0), g * .072, .040 + (o.out or 0), r = o.brow or .0045, taper = .35, arc = -.006, c = o.hair or INK }
	end
	for _, q in ipairs(o) do l[#l + 1] = q end
	return l
end
local FACE = {
	eyes { lid = .003, inn = .002, out = -.004, { "line", -.017, -.062, .017, -.062, r = .0026, arc = .001, c = LIP } },
	eyes { lid = .006, inn = .006, out = -.003, hair = { 60, 38, 32 }, { "line", -.018, -.063, .018, -.063, r = .0026, arc = -.004, c = LIP } },
	eyes { inn = -.003, out = .003, brow = .0065 },
	eyes { lid = .001, inn = -.007, out = .002, brow = .0036, hair = { 92, 74, 64 }, { "line", -.024, -.048, .024, -.048, r = .0040, taper = .3, arc = -.005, a = .75, c = { 92, 72, 62 } }, { "oval", 0, -.084, .012, .010, a = .7, c = { 92, 72, 62 } }, { "line", -.017, -.062, .017, -.062, r = .0026, arc = -.003, c = LIP } },
	eyes { lid = .009, inn = .004, out = .004, brow = .0058, { "line", -.013, -.062, .013, -.062, r = .0028, arc = -.002, c = LIP } },
}
local MOUTH = {
	shut = { { "line", -.024, -.056, .024, -.056, r = .0032, arc = .009, taper = .3, c = { 60, 26, 26 } } },
	half = { { "oval", 0, -.060, .021, .012, c = { 74, 20, 24 } }, { "oval", 0, -.0535, .0165, .0038, c = { 250, 248, 244 } } },
	wide = { { "oval", 0, -.064, .024, .025, c = { 74, 18, 24 } }, { "oval", 0, -.080, .015, .009, c = { 214, 96, 98 } }, { "oval", 0, -.046, .0165, .0055, c = { 252, 250, 246 } } },
}

local function onHead(f, name, p)
	p.Name = name p:SetAttribute("Bone", "H") p:SetAttribute("Offset", CF(p:GetAttribute("Center") * S)) p.Parent = f
	return p
end
--- 顔の前に、絵だけが見える曲がった板を置く
local function mask(f, name, y1, y0, arc, push, w, h, list)
	local p = onHead(f, name, patch(y1, y0, arc, push):done(M.SmoothPlastic, Color3.new(1, 1, 1), { CastShadow = false, Transparency = 1 }))
	local img = AS:CreateEditableImage({ Size = Vector2.new(w, h) }) ink(img, arc, y1, y0, list)
	local d = Instance.new("Decal") d.ColorMapContent, d.Face, d.Parent = fixed(img), Enum.NormalId.Back, p
	return p
end
local function makeFace(f, i)
	mask(f, "Face", .105, -.120, ARC, .0012, 320, 256, FACE[i])
	if i == 3 then for k, l in MOUTH do mask(f, "Mouth", -.030, -.100, .35, .0016, 128, 88, l):SetAttribute("Mouth", k) end end
end
