-- 歩けるときの、通りと家の中。扉を入ると、家の中は通りの -x の向きへ続く
local WALK = { street = lot(0, 0, 0), house = lot(2.45, 2.28, -6.45) * A(0, -PI / 2, 0) }
local SPOTS = {} for n in PLACE do SPOTS[#SPOTS + 1] = n end table.sort(SPOTS)
do local store = game:GetService("ReplicatedStorage"):FindFirstChild("InmuMv") for _, f in store and store:GetChildren() or {} do f.Parent = workspace.INMU end end   -- ゲームに入れたあとは、ふだんここにしまってある
local WHITE = Color3.new(1, 1, 1)
local function hex(s) return typeof(s) == "Color3" and s or Color3.fromHex(s) end
local function called(n) return "Mv" .. n:sub(1, 1):upper() .. n:sub(2) end   -- 場所の名前から、セットのフォルダの名前
local function set(name) here, home = PLACE[name], folder(called(name)) end
--- 2つの角で決まる箱
local function slab(x0, y0, z0, x1, y1, z1, mat, color, extra) return box(V(x1 - x0, y1 - y0, z1 - z0), CF((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mat, hex(color), extra) end
--- ななめの箱。from から to へ、太さ w × h
local function beam(from, to, w, h, mat, color, extra)
	local d = to - from local up = math.abs(d.Unit.Y) > .99 and Vector3.zAxis or Vector3.yAxis
	return box(V(w, h, d.Magnitude), CFrame.lookAt((from + to) / 2, to, up), mat, hex(color), extra)
end
local function pole(a, b, r, mat, color, extra) return rod(a, b, r, mat, hex(color), extra) end
local function ball(at, r, mat, color, extra) local p = box(Vector3.one * r * 2, CF(at), mat, hex(color), extra) p.Shape = Enum.PartType.Ball return p end
--- くさび。高い側が -z（うしろ）、低い側が +z
local function wedge(size, cf, mat, color, extra) local p = Instance.new("WedgePart") p.Size = size * S return put(p, CF(cf.Position * S) * cf.Rotation * A(0, PI, 0), mat, hex(color), extra) end
--- 明かり。部品 p につける
local function lamp(class, p, props) local l = Instance.new(class) for k, v in props do l[k] = v end l.Parent = p return l end
local function glow(at, range, bright, color, extra) local p = box(Vector3.one * .02, CF(at), M.SmoothPlastic, WHITE, { Transparency = 1, CastShadow = false, CanCollide = false, CanQuery = false }) local l = lamp("PointLight", p, { Range = math.min(60, range * S), Brightness = bright, Color = hex(color), Shadows = true }) for k, v in extra or {} do l[k] = v end return l end
local function spot(from, to, angle, range, bright, color, extra)
	local p = box(Vector3.one * .02, CFrame.lookAt(from, to), M.SmoothPlastic, WHITE, { Transparency = 1, CastShadow = false, CanCollide = false, CanQuery = false })
	local l = lamp("SpotLight", p, { Face = Enum.NormalId.Front, Angle = angle, Range = math.min(60, range * S), Brightness = bright, Color = hex(color), Shadows = true }) for k, v in extra or {} do l[k] = v end return l
end
--- ふちのぼけた光の玉（煙にも使う）。いつもカメラを向く。size は m
local GLOW, SHAFT
local function puff(at, size, color, alpha)
	GLOW = GLOW or image(128, 128, function(x, y) local k = smooth(1 - math.sqrt((x - 63.5) ^ 2 + (y - 63.5) ^ 2) / 63.5) return 255, 255, 255, 255 * k ^ 1.6 end).Uri
	local p = box(Vector3.one * .02, CF(at), M.SmoothPlastic, WHITE, { Transparency = 1, CastShadow = false, CanCollide = false, CanQuery = false })
	local g, i = Instance.new("BillboardGui"), Instance.new("ImageLabel") g.Size, g.LightInfluence = UDim2.fromScale(size * S, size * S), 0 i.Size, i.BackgroundTransparency, i.Image, i.ImageColor3, i.ImageTransparency = UDim2.fromScale(1, 1), 1, GLOW, hex(color), 1 - alpha i.Parent = g g.Parent = p return p
end
--- 光の筋。原点から -z へ length（m）のびて、w0 から w1 まで広がる
local function shaft(length, w0, w1, color, alpha)
	SHAFT = SHAFT or image(64, 64, function(x, y) local function e(u) return smooth(math.min(u, 63 - u) / 30) end return 255, 255, 255, 255 * e(x) * e(y) end).Uri
	local p = box(Vector3.one * .02, CF(), M.SmoothPlastic, WHITE, { Transparency = 1, CastShadow = false, CanCollide = false, CanQuery = false }) local a, b, l = Instance.new("Attachment"), Instance.new("Attachment"), Instance.new("Beam") b.Position = V(0, 0, -length) * S a.Parent, b.Parent = p, p
	l.Attachment0, l.Attachment1, l.Width0, l.Width1, l.FaceCamera, l.LightEmission, l.LightInfluence, l.Texture, l.TextureMode, l.TextureLength, l.Segments = a, b, w0 * S, w1 * S, true, 1, 0, SHAFT, Enum.TextureMode.Stretch, 1, 8
	l.Color, l.Transparency = ColorSequence.new(hex(color)), NumberSequence.new({ NumberSequenceKeypoint.new(0, 1 - alpha), NumberSequenceKeypoint.new(1, 1 - alpha * .25) }) l.Parent = p return p
end
local QUIET = { CanCollide = false, CanQuery = false, CanTouch = false }
local FLAT = { CastShadow = false, CanCollide = false, CanQuery = false, CanTouch = false }
local GLASS = { Transparency = .35, Reflectance = .25, CanQuery = false }
--- 場所を作り終えたら、当たりを消して、数を返す
local function finish() local n = 0 for _, p in home:GetDescendants() do if p:IsA("BasePart") then p.CanTouch = false n += 1 end end return `{home.Name} {n} 個` end
local rng = Random.new(7)
local function vary(c, k) c = hex(c) local d = rng:NextNumber(-k, k) return Color3.new(clamp(c.R + d, 0, 1), clamp(c.G + d, 0, 1), clamp(c.B + d, 0, 1)) end
--- 木の葉のかたまり。屋上のまわりの木立から写す
local LEAF = {} for _, p in workspace.INMU.Trees:GetChildren() do if p:IsA("MeshPart") and p:FindFirstChildOfClass("SurfaceAppearance") and #LEAF < 40 then LEAF[#LEAF + 1] = p end end
local function bush(at, size, k) local p = LEAF[(k or rng:NextInteger(1, #LEAF)) % #LEAF + 1]:Clone() p.Size = (typeof(size) == "Vector3" and size or Vector3.one * size) * S return put(p, CF(at * S) * A(0, rng:NextNumber(0, 6), 0), M.SmoothPlastic, WHITE, FLAT) end
local function tree(x, z, h, r, base)
	base = base or 0 pole(V(x, base, z), V(x + r * .1, base + h - r * .8, z), r * .09, M.Wood, "4a3d33")
	for k = 0, 5 do local a = k * 2.4 bush(V(x + sin(a) * r * .5, base + h - r + (k % 3) * r * .42, z + cos(a) * r * .5), r * 1.55) end
	ball(V(x, base + h - r * .6, z), r * .62, M.Grass, "2c3524", FLAT)
end
--- 動かす物。場所の原点に組んで、時間割から prop(名前, 位置) で動かす
local function group(name, stay) local m = Instance.new("Model") m.Name = name m.Parent = home m:SetAttribute("Prop", stay and "stay" or "away") home = m return m end   -- stay なら、時間割に書かれていないときも元の場所に置いておく
local function close() local m = home for _, p in m:GetDescendants() do if p:IsA("BasePart") then p:SetAttribute("Home", here:Inverse() * p.CFrame) p.CanCollide, p.CanQuery = false, false end end home = m.Parent end
--- 部品の面に書く字
local function label(p, face, text, color, font, size, extra)
	local g = Instance.new("SurfaceGui") g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence = face, Enum.SurfaceGuiSizingMode.PixelsPerStud, 40, 1 g.Parent = p
	local t = Instance.new("TextLabel") t.BackgroundTransparency, t.Size, t.Text, t.TextColor3, t.FontFace, t.TextScaled = 1, UDim2.fromScale(1, 1), text, hex(color), font or Font.fromName("BuilderSans", Enum.FontWeight.ExtraBold), true for k, v in extra or {} do t[k] = v end t.Parent = g
	return t
end
--- 車。+x が前。kind が "police" なら白黒で赤い灯
local function car(name, kind)
	local police = kind == "police" group(name)
	local up, low, chrome = police and "eef0f2" or "0b0b0d", police and "0d0d0f" or "0b0b0d", { Reflectance = .22 }
	local shine = { Reflectance = .03 } local L = police and 2.42 or 2.62
	slab(-L, .30, -.90, L, .74, .90, M.SmoothPlastic, low, shine) slab(-L + .03, .74, -.88, L - .05, .93, .88, M.SmoothPlastic, police and up or low, shine) slab(-L + .10, .93, -.84, L - .14, .99, .84, M.SmoothPlastic, up, shine)
	slab(-1.02, 1.43, -.70, .52, 1.49, .70, M.SmoothPlastic, up, shine) slab(-.94, 1.485, -.62, .44, 1.51, .62, M.SmoothPlastic, up, shine)
	local dark = { Reflectance = .10, Transparency = .06 }
	slab(-1.02, .98, -.735, .52, 1.44, .735, M.Glass, "14161a", dark)
	wedge(V(1.44, .47, police and .82 or .62), CF((.52 + .52 + (police and .82 or .62)) / 2, 1.215, 0) * A(0, PI / 2, 0), M.Glass, "1b1f26", dark) wedge(V(1.44, .47, police and .74 or .50), CF((-1.02 - 1.02 - (police and .74 or .50)) / 2, 1.215, 0) * A(0, -PI / 2, 0), M.Glass, "14161a", dark)
	for _, g in { 1, -1 } do
		for _, x in { -1.0, -.22, .50 } do slab(x - .022, .98, g * .742 - .008, x + .022, 1.45, g * .742 + .008, M.SmoothPlastic, police and up or "c4c6ca", police and shine or chrome) end
		slab(-1.02, 1.432, g * .742 - .010, .52, 1.452, g * .742 + .010, M.Metal, police and "2a2a2e" or "d6d8dc", chrome) slab(-1.25, .975, g * .80 - .06, .95, .995, g * .80 + .06, M.Metal, police and "2a2a2e" or "d6d8dc", chrome)
		slab(-L + .05, .50, g * .905 - .01, L - .05, .525, g * .905 + .01, M.Metal, police and "18181a" or "c9ccd0", chrome)
		for _, x in { -.32, .40 } do slab(x - .16, .80, g * .90 - .015, x, .835, g * .90 + .015, M.Metal, "d2d4d8", chrome) slab(x + .06, .34, g * .902 - .004, x + .066, .98, g * .902 + .004, M.SmoothPlastic, "020203") end
		for _, x in { -1.55, 1.50 } do
			pole(V(x, .33, g * .60), V(x, .33, g * .905), .40, M.SmoothPlastic, "050506") pole(V(x, .33, g * .66), V(x, .33, g * .915), .325, M.SmoothPlastic, "17171a") pole(V(x, .33, g * .80), V(x, .33, g * .925), .20, M.Metal, police and "b9bcc2" or "c8cace", chrome) pole(V(x, .33, g * .88), V(x, .33, g * .935), .07, M.Metal, "8c8f94", chrome)
			for k = 0, 9 do local a = k / 10 * 2 * PI box(V(.028, .10, .012), CF(x + sin(a) * .145, .33 + cos(a) * .145, g * .926) * A(0, 0, -a), M.SmoothPlastic, hex("3a3c40")) end
		end
		if police then local t = slab(-1.15, .545, g * .912 - .004, 1.05, .735, g * .912 + .004, M.SmoothPlastic, low, { Reflectance = .05 }) label(t, g > 0 and Enum.NormalId.Back or Enum.NormalId.Front, "P O L I C E", "f4f5f6") slab(.62, 1.02, g * .86 - .09, .80, 1.13, g * .86 + .09, M.SmoothPlastic, up, shine)
		else beam(V(1.35, .99, g * .74), V(1.35, 1.13, g * .78), .03, .02, M.Metal, "c9ccd0", chrome) slab(1.31, 1.10, g * .80 - .09, 1.39, 1.20, g * .80 + .09, M.Metal, "c4c6ca", chrome) end
		slab(L - .04, .62, g * .66 - .19, L + .015, .80, g * .66 + .19, M.Glass, "e8edf2", { Reflectance = .3 }) slab(-L - .015, .60, g * .66 - .20, -L + .04, .80, g * .66 + .20, M.SmoothPlastic, "a01018", { Reflectance = .1 })
	end
	slab(L - .02, .56, -.42, L + .03, .82, .42, M.Metal, police and "1a1a1c" or "c4c6ca", chrome) if not police then for k = -6, 6 do slab(L + .028, .58, k * .06 - .008, L + .034, .80, k * .06 + .008, M.SmoothPlastic, "2a2b2e") end end
	slab(L - .05, .34, -.92, L + .10, .46, .92, police and M.SmoothPlastic or M.Metal, police and low or "cfd2d6", police and shine or chrome) slab(-L - .10, .34, -.92, -L + .05, .46, .92, police and M.SmoothPlastic or M.Metal, police and up or "cfd2d6", police and shine or chrome)
	for _, x in { L + .105, -L - .105 } do slab(x - .006, .35, -.17, x + .006, .45, .17, M.SmoothPlastic, "f1f1ec") end
	if police then
		slab(-.42, 1.51, -.58, -.16, 1.545, .58, M.Metal, "c4c6ca") for _, g in { 1, -1 } do slab(-.44, 1.545, g * .36 - .24, -.14, 1.66, g * .36 + .24, M.Neon, "e01820", { Transparency = .1 }) end slab(-.40, 1.545, -.12, -.18, 1.64, .12, M.SmoothPlastic, "d8dadd")
		local t = slab(-L - .006, .64, -.36, -L + .002, .76, .36, M.SmoothPlastic, low) label(t, Enum.NormalId.Left, "P O L I C E", "f4f5f6")
	end
	close()
end
