-- INMU BENCH の屋上を Roblox に組む。長さは m で書き、置くときに S 倍する。座標の向きは元のコードと同じ（+x＝画面の右、+z＝カメラ側）
local AS, Lighting, Enc, Http, RS = game:GetService("AssetService"), game:GetService("Lighting"), game:GetService("EncodingService"), game:GetService("HttpService"), game:GetService("ReplicatedStorage")
local M, rgb, V, CF, A, PI = Enum.Material, Color3.fromRGB, Vector3.new, CFrame.new, CFrame.Angles, math.pi
local noise, floor, clamp, sin, cos = math.noise, math.floor, math.clamp, math.sin, math.cos
local S = 3.5
local data = RS:WaitForChild("Inmu")
local function smooth(t) t = clamp(t, 0, 1) return t * t * (3 - 2 * t) end
local function folder(name)
	local root = workspace:FindFirstChild("INMU")
	if not root then root = Instance.new("Model") root.Name = "INMU" root.Parent = workspace end
	local o = root:FindFirstChild(name) if o then o:Destroy() end
	local f = Instance.new("Folder") f.Name = name f.Parent = root
	return f
end
local home   -- いま部品を入れる先
local here = CFrame.identity   -- いま組んでいる場所の原点（屋上は0、食堂は屋上の真下の階）
--- 作り終えた形か絵を Roblox の素材として上げ、番号で使う。同じ中身（seed）は1回しか上げない。番号は ServerStorage.Numbers に控える
--- Roblox に登録していない場面からは上げられないので、番号がまだ無い物は、保存すると消える「その場かぎりの物」にして使う（raw なら、それも受け付けない所へ渡す絵なので、そのまま）
local LIVE = game.GameId ~= 0
local function fixed(o, seed, raw)
	local mesh, store = o:IsA("EditableMesh"), game:GetService("ServerStorage")
	seed = seed or tostring(o.Size) .. buffer.tostring(o:ReadPixelsBuffer(Vector2.zero, o.Size))
	local key = "K" .. Enc:ComputeStringHash(seed, Enum.HashAlgorithm.Blake3):sub(1, 16):gsub(".", function(c) return ("%02x"):format(c:byte()) end)
	local list = store:FindFirstChild("Numbers") or Instance.new("Configuration") list.Name, list.Parent = "Numbers", store
	local uri, tries = list:GetAttribute(key) or "", 0
	if uri == "" and not LIVE then
		list:SetAttribute(key, "")
		if raw then return Content.fromObject(o) end
		local how, content = AS:CreateDataModelContentAsync(Content.fromObject(o))
		assert(how == Enum.CreateContentResult.Success, tostring(how)) o:Destroy()
		return content
	end
	while uri == "" do
		local n = 1 for _ in list:GetAttributes() do n += 1 end
		local ok, r = pcall(AS.CreatePlatformContentAsync, AS, o, mesh and Enum.AssetType.Mesh or Enum.AssetType.Image, { Name = `bench-{mesh and "shape" or "image"}-{n}`, Description = "INMU BENCH" })
		if ok then uri = r.Uri list:SetAttribute(key, uri)
		elseif typeof(r) == "table" and r.Code == "RateLimited" then task.wait((r.RetryAfter or 60) + 1)
		elseif typeof(r) == "table" and r.Code == "UploadFailed" and r.Retryable and tries < 3 then tries += 1 task.wait(5)
		else error(typeof(r) == "table" and `{r.Code} {r.Reason or ""} {r.Message}` or r) end
	end
	o:Destroy()
	return Content.fromUri(uri)
end
local function put(p, cf, mat, color, extra)
	p.Anchored, p.CFrame, p.Material, p.Color = true, here * cf, mat, color
	for k, v in extra or {} do p[k] = v end
	p.Parent = home
	return p
end
local function box(size, cf, mat, color, extra) local p = Instance.new("Part") p.Size = size * S return put(p, CF(cf.Position * S) * cf.Rotation, mat, color, extra) end
local function rod(a, b, r, mat, color, extra)
	local p, x = Instance.new("Part"), (b - a).Unit
	local z = x:Cross(math.abs(x.Y) < .9 and Vector3.yAxis or Vector3.xAxis).Unit
	p.Shape, p.Size = Enum.PartType.Cylinder, V((b - a).Magnitude, r * 2, r * 2) * S
	return put(p, CFrame.fromMatrix(a:Lerp(b, .5) * S, x, z:Cross(x), z), mat, color, extra)
end

-- ───── 骨。立って腕を下ろした形のときの位置(m) ─────
local BONE = { "P", "C", "H", "SL", "EL", "WL", "JL", "KL", "AL", "SR", "ER", "WR", "JR", "KR", "AR" }
local REST = { P = V(0, .937, 0), C = V(0, 1.41, 0), H = V(0, 1.655, .012) }
for s, g in { L = 1, R = -1 } do for k, p in { S = V(.245, 1.431, 0), E = V(.245, 1.141, 0), W = V(.245, .871, 0), J = V(.095, .937, 0), K = V(.095, .512, 0), A = V(.095, .077, 0) } do REST[k .. s] = V(p.X * g, p.Y, p.Z) end end

-- ───── 形 ─────
local Mesh = {} Mesh.__index = Mesh
local function new(tile) return setmetatable({ v = {}, n = {}, t = {}, w = {}, f = {}, tile = tile }, Mesh) end
--- 格子の面。at(u, v) が位置、weight(p) が 骨1, 骨2, 骨2の効き を返す。u が右、v が下へ進む面が表になる
function Mesh:grid(nu, nv, at, weight, wrap)
	local base, P, wide, down = #self.v, {}, 1, table.create(nv + 1, 0)
	for j = 0, nv do for i = 0, nu do P[j * (nu + 1) + i] = at(i / nu, j / nv) end end
	if self.tile then
		wide = 0
		for j = 0, nv do
			local l, h = 0, 0
			for i = 0, nu do local p = P[j * (nu + 1) + i] if i > 0 then l += (p - P[j * (nu + 1) + i - 1]).Magnitude end if j > 0 then h += (p - P[(j - 1) * (nu + 1) + i]).Magnitude end end
			wide, down[j + 1] = math.max(wide, l), (down[j] or 0) + h / (nu + 1) / self.tile
		end
		wide = math.max(1, math.round(wide / self.tile))
	else for j = 0, nv do down[j + 1] = j / nv end end
	local function g(i, j) if wrap then i %= nu end return P[clamp(j, 0, nv) * (nu + 1) + clamp(i, 0, nu)] end
	for j = 0, nv do for i = 0, nu do
		local p, n = g(i, j), (g(i, j + 1) - g(i, j - 1)):Cross(g(i + 1, j) - g(i - 1, j))
		if n.Magnitude < 1e-10 then local k = j == 0 and 1 or nv - 1 n = (g(i, k + 1) - g(i, k - 1)):Cross(g(i + 1, k) - g(i - 1, k)) end
		local k = #self.v + 1
		self.v[k], self.n[k], self.t[k] = p, n.Magnitude > 0 and n.Unit or Vector3.yAxis, Vector2.new(i / nu * wide, down[j + 1])
		if weight then self.w[k] = { weight(p) } end
		if i < nu and j < nv then
			local a = base + j * (nu + 1) + i + 1
			local b = a + nu + 1
			table.insert(self.f, { b, b + 1, a + 1 }) table.insert(self.f, { b, a + 1, a })
		end
	end end
	return self
end
local function row(T, t)
	local i = clamp(floor(t), 0, #T - 2) local a, b, k = T[i + 1], T[i + 2], t - i
	local r = {} for c = 1, #a do r[c] = a[c] + (b[c] - a[c]) * k end
	return table.unpack(r)
end
local function rowY(T, y) local i = 0 while i < #T - 2 and T[i + 2][1] > y do i += 1 end return row(T, i + clamp((T[i + 1][1] - y) / math.max(1e-6, T[i + 1][1] - T[i + 2][1]), 0, 1)) end
local function bend(c, n) return math.sign(c) * math.abs(c) ^ (2 / n) end
--- 角の丸い四角い筒。行は {高さ, 幅の半分, 奥行きの半分, 前後のずれ}
function Mesh:tube(T, cx, n, weight, seg)
	return self:grid(seg or 32, #T - 1, function(u, v)
		local y, hw, hd, cz = row(T, v * (#T - 1)) local a = u * 2 * PI
		return V(cx + bend(sin(a), n) * hw, y, (cz or 0) + bend(cos(a), n) * hd)
	end, weight, true)
end
function Mesh:cord(pts, r, weight)
	local K, side = #pts, nil
	local ring = table.create(K)
	for i, p in pts do
		local t = (pts[math.min(K, i + 1)] - pts[math.max(1, i - 1)]).Unit
		side = side and (side - t * side:Dot(t)).Unit or t:Cross(math.abs(t.Y) < .9 and Vector3.yAxis or Vector3.xAxis).Unit
		ring[i] = { p, side, t:Cross(side) }
	end
	return self:grid(6, K - 1, function(u, v) local q, a = ring[math.round(v * (K - 1)) + 1], -u * 2 * PI return q[1] + (q[2] * cos(a) + q[3] * sin(a)) * r end, weight, true)
end
--- 部品にする。paint(点, 向き, 絵の座標) があれば、場所ごとに色を塗る。作り終えた形は書き換えられない形へ変えて、メモリを軽くする
function Mesh:done(mat, color, extra)
	local lo, hi = Vector3.one * 1e9, Vector3.one * -1e9
	for _, p in self.v do lo, hi = lo:Min(p), hi:Max(p) end
	local c, em, id, vi, ni, ti, ci = (lo + hi) / 2, AS:CreateEditableMesh(), {}, {}, {}, {}, self.paint and {}
	local seed = { string.pack("<fff", c.X, c.Y, c.Z) }
	for i, p in self.v do
		vi[i], ni[i], ti[i] = em:AddVertex((p - c) * S), em:AddNormal(self.n[i]), em:AddUV(self.t[i])
		local w, n, t, col = self.w[i], self.n[i], self.t[i], ci and self.paint(p, self.n[i], self.t[i]) or Color3.new()
		if ci then ci[i] = em:AddColor(col, 1) end
		seed[i + 1] = string.pack("<fffffffffffzzf", p.X, p.Y, p.Z, n.X, n.Y, n.Z, t.X, t.Y, col.R, col.G, col.B, w and w[1] or "", w and w[2] or "", w and w[3] or 0)
		if w then
			for _, name in { w[1], w[2] } do id[name] = id[name] or em:AddBone({ Virtual = false, Name = name, CFrame = CF((REST[name] - c) * S) }) end
			local k = w[3] or 0
			if w[2] and k > .001 and k < .999 then em:SetVertexBones(vi[i], { id[w[1]], id[w[2]] }) em:SetVertexBoneWeights(vi[i], { 1 - k, k })
			else em:SetVertexBones(vi[i], { id[(w[2] and k >= .999) and w[2] or w[1]] }) em:SetVertexBoneWeights(vi[i], { 1 }) end
		end
	end
	for _, q in self.f do
		local a, b, d = q[1], q[2], q[3]
		seed[#seed + 1] = string.pack("<I4I4I4", a, b, d)
		if (self.v[a] - self.v[b]).Magnitude > 1e-7 and (self.v[b] - self.v[d]).Magnitude > 1e-7 and (self.v[a] - self.v[d]).Magnitude > 1e-7 then
			local f = em:AddTriangle(vi[a], vi[b], vi[d]) em:SetFaceNormals(f, { ni[a], ni[b], ni[d] }) em:SetFaceUVs(f, { ti[a], ti[b], ti[d] })
			if ci then em:SetFaceColors(f, { ci[a], ci[b], ci[d] }) end
		end
	end
	local p = AS:CreateMeshPartAsync(fixed(em, table.concat(seed)), { CollisionFidelity = Enum.CollisionFidelity.Box })
	for name in id do local b = Instance.new("Bone") b.Name, b.CFrame, b.Parent = name, CF((REST[name] - c) * S), p end
	p.CanCollide, p.CanQuery, p.CanTouch = false, false, false
	p:SetAttribute("Center", c)
	return put(p, CF(c * S), mat, color, extra)
end

-- ───── 絵と質感 ─────
local function paint(img, f)
	local w, h = img.Size.X, img.Size.Y local b = buffer.create(w * h * 4)
	for y = 0, h - 1 do
		for x = 0, w - 1 do
			local r, g, bl, a = f(x, y)
			buffer.writeu32(b, (y * w + x) * 4, bit32.bor(clamp(r, 0, 255) // 1, bit32.lshift(clamp(g or r, 0, 255) // 1, 8), bit32.lshift(clamp(bl or r, 0, 255) // 1, 16), bit32.lshift(clamp(a or 255, 0, 255) // 1, 24)))
		end
		if y % 16 == 15 then task.wait() end
	end
	img:WritePixelsBuffer(Vector2.zero, Vector2.new(w, h), b)
	return img
end
local function picture(w, h, f) return paint(AS:CreateEditableImage({ Size = Vector2.new(w, h) }), f) end
local function image(w, h, f) return fixed(picture(w, h, f), nil, true) end
-- CreateSurfaceAppearanceAsync は、番号で指す絵を受け取らない（2026-12-30 の Studio で確認）
local function look(maps, props) local s = Instance.new("SurfaceAppearance") for k, v in maps do s[k .. "Content"] = v end for k, v in props or {} do s[k] = v end return s end
