-- 遊ぶ人の画面で動く所: 5人と自分の踊り、動画のカメラ、食堂とパイ、ボタン
local Run, Players, UIS, Tween = game:GetService("RunService"), game:GetService("Players"), game:GetService("UserInputService"), game:GetService("TweenService")
if not game:IsLoaded() then game.Loaded:Wait() end
local me, cam, root, net = Players.LocalPlayer, workspace.CurrentCamera, workspace:WaitForChild("INMU"), RS:WaitForChild("InmuNet")
local diners = root.Folk   -- 食堂から離れると、しまわれて root から見えなくなるので、入れ物を覚えておく
local crew, folk, hall = gather(root.Crew, 5), gather(diners, 9), root.Hall
track("free") track("cut") track("hall")
local reels = require(RS:WaitForChild("InmuFilm"))   -- 通しの MV と、歩くときの出し入れ
local zone, going = nil, nil   -- いまいる場所／移ろうとしている先（CFrame）
local function now() return workspace:GetServerTimeNow() end
local LOUD = workspace:GetAttribute("Quiet") and 0 or 1   -- 確かめのときだけ、音を消す
local film   -- MV を頭から始めた時刻。パイが当たったときの場面でも、その場面の秒に合わせて入れる
local gag, rest, lull = nil, 0, 0   -- パイが当たったときの場面（下の replay と enter）と、次に場面にしてよい時刻。lull は、当てられた場面のほう。料理人は8秒ごとに投げてくるので、長く休む
local SONG, TAIL, LAST = { 57.17, 116.72, 190.70 }, 87.29, 242.6   -- MV の秒: サビの踊りの始まり、先に作った屋上と食堂の終わり、MV の終わり
local function lead() local from = 0 if film then for k, s in SONG do if k == 1 or now() - film >= s then from = s end end end return from end
-- 歩くときの曲は、1回目のサビから数えて392拍目（終わり）まで行ったら、−84拍目（出だしの4小節のあと）へ戻る476拍のくり返し。
-- 3回のサビ（0・132・296拍目）で踊りも頭から始まるように、サビが終わった所で、踊りの先の拍へ飛ぶ: { 曲の拍, 踊りの拍 }
local TURN, OVER, LEAP = 476, 392, { { 0, 0 }, { 68, 4 }, { 132, 0 }, { 200, 40 }, { 296, 0 }, { 364, 24 } }
--- 踊りの拍、飛んでからの拍、曲の拍。時刻から決めるので、全員が同じ拍で踊る。walk なら、MV を流していても、歩くときの曲の拍を返す
local function beat(walk)
	local film = not walk and film or nil local b, from = (now() - (film or 0) - (film and lead() or 0)) * meta.BPM / 60 if film then return b % LAP end
	b %= TURN for _, q in LEAP do if b >= q[1] then from = q end end
	return (from[2] + b - from[1]) % LAP, b - from[1], b
end
local CENTER = Vector3.zero   -- センターの立ち位置の平均。ここからのずれを、自分の踊りの横の動きにする
for f = 0, meta.N - 1, 10 do CENTER += bones(reader("free", f), 3)[1].Position / math.ceil(meta.N / 10) end

-- ───── 画面 ─────
local function make(class, props, parent) local o = Instance.new(class) for k, v in props do o[k] = v end o.Parent = parent return o end
local gui = make("ScreenGui", { Name = "INMU", ResetOnSpawn = false, IgnoreGuiInset = true, ClipToDeviceSafeArea = false }, me:WaitForChild("PlayerGui"))
local bar = make("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, 1), Position = UDim2.new(.5, 0, 1, -22), Size = UDim2.new(1, 0, 0, 52) }, gui)
make("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Center, VerticalAlignment = Enum.VerticalAlignment.Bottom, Padding = UDim.new(0, 10), SortOrder = Enum.SortOrder.LayoutOrder }, bar)
local BOLD = Font.fromName("BuilderSans", Enum.FontWeight.ExtraBold)
-- 小さいマップと、指で遊ぶときの、たまに使うボタンを並べる棚。右下は、よく押す物だけにする
local shelf = make("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(420, 100) }, make("ScreenGui", { Name = "INMUShelf", DisplayOrder = -1, ResetOnSpawn = false, ScreenInsets = Enum.ScreenInsets.DeviceSafeInsets }, me.PlayerGui))
make("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, shelf) make("UIScale", {}, shelf)
local function button(order, color)
	local b = make("TextButton", { LayoutOrder = order, AutoButtonColor = true, FontFace = BOLD, TextSize = 19, TextColor3 = Color3.new(1, 1, 1), BackgroundColor3 = color, Size = UDim2.fromOffset(0, 50), AutomaticSize = Enum.AutomaticSize.X, RichText = true }, bar)
	make("UIPadding", { PaddingLeft = UDim.new(0, 20), PaddingRight = UDim.new(0, 20) }, b) make("UICorner", { CornerRadius = UDim.new(1, 0) }, b)
	make("UIStroke", { ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Color = Color3.new(1, 1, 1), Thickness = 2 }, b)
	return b
end
local main, pie, view, eye, dress = button(1, rgb(206, 34, 52)), button(2, rgb(214, 138, 20)), button(3, rgb(20, 66, 148)), button(4, rgb(24, 104, 96)), button(5, rgb(104, 46, 132))
local cream = make("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ZIndex = 0 }, gui)   -- 画面にかかるカスタードを入れる所
local score = make("TextLabel", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, 1), Size = UDim2.fromOffset(200, 30), FontFace = BOLD, TextSize = 24, TextColor3 = Color3.new(1, 1, 1), Visible = false }, gui)
make("UIStroke", { Thickness = 2, Color = rgb(30, 20, 10) }, score)
local veil = make("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(), BackgroundTransparency = 1, BorderSizePixel = 0, ZIndex = 8 }, gui)
local title = make("TextLabel", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(.5, .3), Size = UDim2.new(.8, 0, .2, 0), FontFace = BOLD, TextScaled = true, Text = "INMU KING", TextColor3 = Color3.new(1, 1, 1), ZIndex = 9 }, gui)
make("UITextSizeConstraint", { MaxTextSize = 110 }, title) make("UIStroke", { Thickness = 4, Color = rgb(16, 30, 70) }, title)

-- ───── マップ。家を横から切った形に並べた部屋を押すと、そこへ移る。右上の小さいマップを押すと開く ─────
local ROOMS = {   -- 段の名前と、部屋（行き先・字・幅）
	{ "屋上", { "roof", "屋上", 3 } }, { "3階", { "hall", "食堂", 3 } }, { "2階", { "living", "居間", 1.5 }, { "entry", "玄関", 1.5 } }, { "1階", { "garage", "車庫", 1.5 }, { "street", "家の前", 1.5 } },
	{ "地下1階", { "cellar", "地下室", 1.5 }, { "toko", "緑の部屋", 1.5 } }, { "地下2階", { "cave", "洞穴", 1 }, { "tunnel", "長い廊下", 1 }, { "dark", "ステージ", 1 } }, { "", { "throne", "王の間", 1 }, { "chapel", "礼拝堂", 1 }, { "room", "灰色の部屋", 1 } }, { "", { "nave", "大聖堂", 1.5 }, { "gate", "扉の部屋", 1.5 } },
	{ "扉の先", { "shibuya", "渋谷", .75 }, { "bank", "王道銀行", .75 }, { "jeru", "石の街", .75 }, { "lane", "裏道", .75 } },
}
local atlas = make("Frame", { Visible = false, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(.5, .48), BackgroundColor3 = rgb(12, 16, 28), BackgroundTransparency = .12, ZIndex = 5 }, gui)
make("UICorner", { CornerRadius = UDim.new(0, 14) }, atlas) make("UIStroke", { Color = Color3.new(1, 1, 1), Thickness = 2 }, atlas) make("UIAspectRatioConstraint", { AspectRatio = 1.28 }, atlas) make("UISizeConstraint", { MaxSize = Vector2.new(760, 600) }, atlas)
local rack = atlas:Clone() rack.Parent = gui   -- スキンの一覧
for _, f in { atlas, rack } do   -- 右上の角の、閉じるボタン
	local x = make("TextButton", { AnchorPoint = Vector2.new(.5, .5), Position = UDim2.new(1, -6, 0, 6), Size = UDim2.fromOffset(48, 48), BackgroundColor3 = rgb(206, 34, 52), Text = "×", TextColor3 = Color3.new(1, 1, 1), FontFace = BOLD, TextSize = 40, ZIndex = 10 }, f)
	make("UICorner", { CornerRadius = UDim.new(1, 0) }, x) make("UIStroke", { ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Color = Color3.new(1, 1, 1), Thickness = 2 }, x) x.Activated:Connect(function() f.Visible = false end)
end
local map = make("TextButton", { LayoutOrder = 9, Text = "", Size = UDim2.fromOffset(120, 112), BackgroundColor3 = rgb(12, 16, 28), BackgroundTransparency = .15 }, shelf) make("UICorner", { CornerRadius = UDim.new(0, 12) }, map) make("UIStroke", { ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Color = Color3.new(1, 1, 1), Thickness = 2 }, map)
-- 小さいマップの中。床の形（plan.luau）を、自分がまん中に来るように動かす。黄色い点は、パイを当てられる人
local DOT, sheets, dots = 4.4, {}, {}   -- 1m を何ドットで描くか
local pane = make("Frame", { ClipsDescendants = true, BackgroundTransparency = 1, Position = UDim2.fromOffset(4, 4), Size = UDim2.new(1, -8, 1, -28) }, map)
for n, l in PLAN do
	sheets[n] = make("Frame", { BackgroundTransparency = 1, Visible = false }, pane)
	for i = 1, #l, 4 do make("Frame", { BorderSizePixel = 0, BackgroundColor3 = rgb(108, 130, 186), Position = UDim2.fromOffset(l[i] * DOT / 10, l[i + 1] * DOT / 10), Size = UDim2.fromOffset((l[i + 2] - l[i]) * DOT / 10 + 1, (l[i + 3] - l[i + 1]) * DOT / 10 + 1) }, sheets[n]) end
end
local arrow = make("TextLabel", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(.5, .5), Size = UDim2.fromOffset(16, 16), Text = "▲", FontFace = BOLD, TextSize = 13, TextColor3 = Color3.new(1, 1, 1), ZIndex = 3 }, pane) make("UIStroke", { Thickness = 1.5, Color = rgb(206, 34, 52) }, arrow)
local spot = make("TextLabel", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -4), Size = UDim2.new(1, 0, 0, 18), FontFace = BOLD, TextSize = 15, TextColor3 = Color3.new(1, 1, 1), RichText = true }, map)
local cells = {}
for k, row in ROOMS do
	local y = .03 + (k - 1) * .105 make("TextLabel", { BackgroundTransparency = 1, Position = UDim2.fromScale(.025, y), Size = UDim2.fromScale(.15, .09), Text = row[1], TextColor3 = rgb(196, 206, 226), FontFace = BOLD, TextScaled = true, TextXAlignment = Enum.TextXAlignment.Left, ZIndex = 6 }, atlas):SetAttribute("Row", k)
	local x = .185 for i = 2, #row do
		local q = row[i] local w = q[3] / 3 * .79 local b = make("TextButton", { AutoButtonColor = true, Position = UDim2.fromScale(x + .004, y), Size = UDim2.fromScale(w - .008, .092), BackgroundColor3 = rgb(38, 54, 92), Text = q[2], TextColor3 = Color3.new(1, 1, 1), FontFace = BOLD, TextScaled = true, ZIndex = 6 }, atlas) x += w
		make("UICorner", { CornerRadius = UDim.new(0, 6) }, b) make("UIPadding", { PaddingTop = UDim.new(.16, 0), PaddingBottom = UDim.new(.16, 0), PaddingLeft = UDim.new(.04, 0), PaddingRight = UDim.new(.04, 0) }, b) cells[q[1]] = b
	end
end
local HERE = { upstairs = "hall", steps = "garage", lobby = "cellar" }   -- 部屋の表に無い所は、となりの部屋の印を使う

local function human() return me.Character and me.Character:FindFirstChildOfClass("Humanoid") end
local function dancing() return me.Character and me.Character:GetAttribute("Dance") end
local KEYS = { [main] = { "E", "X" }, [pie] = { "F", "B" }, [map] = { "M", "十字キー上" }, [view] = { "C", "Y" }, [eye] = { "V" }, [dress] = { "G", "十字キー左" } }
local ARC = { [main] = { 180, 94, 78, 19 }, [pie] = { 122, 98, 68, 17 } }   -- 指で遊ぶときの、ジャンプのボタンから見た向き（度）と遠さ、大きさ、字の大きさ
local jump   -- Roblox が出すジャンプのボタン
local function refresh()
	local pad, inside = UIS.PreferredInput, me.CameraMode == Enum.CameraMode.LockFirstPerson
	local thumb, k = pad == Enum.PreferredInput.Touch and jump, 1 if thumb then k = jump.AbsoluteSize.X / 70 end   -- ジャンプのボタンは、スマホで 70、タブレットで 120
	local function key(b) return pad == Enum.PreferredInput.Touch and "" or `  <font size="14" transparency="0.35">{KEYS[b][pad == Enum.PreferredInput.Gamepad and 2 or 1] or ""}</font>` end
	for b, t in { [main] = dancing() and "やめる" or "踊る", [pie] = "パイ", [view] = film and "もどる" or "MVを見る", [eye] = inside and "三人称" or "一人称", [dress] = rack.Visible and "とじる" or "スキン" } do
		local a = thumb and ARC[b] local gap = UDim.new(0, a and 0 or thumb and 15 or 20)
		b.Parent, b.Text, b.UIPadding.PaddingLeft, b.UIPadding.PaddingRight = a and gui or thumb and shelf or bar, t .. key(b), gap, gap
		if a then
			local at, turn = jump.AbsolutePosition - gui.AbsolutePosition + jump.AbsoluteSize / 2, math.rad(a[1])
			b.TextSize, b.AutomaticSize, b.Size = a[4] * k, Enum.AutomaticSize.None, UDim2.fromOffset(a[3] * k, a[3] * k)
			b.AnchorPoint, b.Position = Vector2.new(.5, .5), UDim2.fromOffset(at.X + math.cos(turn) * a[2] * k, at.Y - math.sin(turn) * a[2] * k)
		else
			b.TextSize, b.AutomaticSize, b.Size = thumb and 16 or 19, Enum.AutomaticSize.X, UDim2.fromOffset(0, thumb and 44 or 50)
		end
	end
	-- 棚は、指で遊ぶときは右上（タブレットでは、Roblox が右上に出す名前の一覧の左）。ほかでは、右上に名前の一覧、左上に会話が出るので、左下
	local big = thumb and math.min(k, 1.35) or 1.2 shelf.UIScale.Scale, atlas.Size = big, UDim2.new(1, -290 * big, .92, 0) rack.Size = atlas.Size
	shelf.AnchorPoint, shelf.Position = Vector2.new(thumb and 1 or 0, thumb and 0 or 1), thumb and UDim2.new(1, k > 1.2 and -312 or -12, 0, 12) or UDim2.new(0, 16, 1, -16)
	shelf.UIListLayout.HorizontalAlignment, shelf.UIListLayout.VerticalAlignment = thumb and Enum.HorizontalAlignment.Right or Enum.HorizontalAlignment.Left, thumb and Enum.VerticalAlignment.Top or Enum.VerticalAlignment.Bottom
	local at = zone and (HERE[zone[1]] or zone[1]) spot.Text = ((atlas.Visible or rack.Visible) and "とじる" or at and cells[at].Text or "マップ") .. key(map)
	for n, b in cells do b.BackgroundColor3 = n == at and rgb(206, 34, 52) or rgb(38, 54, 92) end   -- いまいる所を赤くする
	local free = not film and not gag cream.Visible, game:GetService("GuiService").TouchControlsEnabled = not gag, free
	main.Visible, pie.Visible, map.Visible, dress.Visible, view.Visible, score.Visible = free, free, free, free, not gag, free and zone ~= nil and zone[1] == "hall"
	eye.Visible = free and pad ~= Enum.PreferredInput.Gamepad   -- コントローラーでは、右スティックを押すと切り替わる（Roblox の標準）
	score.Position = UDim2.new(.5, 0, 1, thumb and -22 or -82)
end
task.spawn(function()
	local pad = me.PlayerGui:WaitForChild("TouchGui", math.huge):WaitForChild("TouchControlFrame")
	-- Roblox は遊びはじめの約5秒、動かせる所の印として、画面の左半分に灰色をかける。その面だけを見えなくする（指の下に出る丸い印は、中の別の部品なので残る）
	local function bare(f) if f.Name == "DynamicThumbstickFrame" then make("UIGradient", { Transparency = NumberSequence.new(1) }, f) end end
	pad.ChildAdded:Connect(bare) for _, f in pad:GetChildren() do bare(f) end
	jump = pad:WaitForChild("JumpButton")
	jump:GetPropertyChangedSignal("AbsolutePosition"):Connect(refresh) jump:GetPropertyChangedSignal("AbsoluteSize"):Connect(refresh) refresh()
end)
atlas:GetPropertyChangedSignal("Visible"):Connect(refresh) rack:GetPropertyChangedSignal("Visible"):Connect(refresh) cam:GetPropertyChangedSignal("ViewportSize"):Connect(refresh) UIS:GetPropertyChangedSignal("PreferredInput"):Connect(refresh)
task.spawn(function() local n = me:WaitForChild("leaderstats"):WaitForChild("命中") local function f() score.Text = "命中 " .. n.Value end n.Changed:Connect(f) f() end)
local function fade(to, t) Tween:Create(veil, TweenInfo.new(t), { BackgroundTransparency = to }):Play() end

-- ───── 動画のカメラ。センターが自分の人形に入れかわる ─────
local double, cook   -- センターを踊る、自分の人形の写し／パイの場面で、料理人の代わりに投げる人形の写し。{ c = 入れ物, r = 関節 }。スキンを着ている人は { c = 入れ物, one = 姿, name = 姿の名前 }
local splats = {}   -- 顔についたカスタード
local worn = {}   -- スキンを着ている人形 → { c, one, name, was = 人形の元の濃さ, on = 合図 }。人形は見えなくして、動きと当たりだけを使う
local AWAY = CF(0, -900, 0)
local function hide(list) local parts, places = {}, {} for _, l in { list.hard, list.soft } do for _, q in l do parts[#parts + 1], places[#places + 1] = q[1], AWAY end end move(parts, places) end
local function others(on)   -- 動画のあいだは、歩いている人と名前の字を消す
	for _, p in Players:GetPlayers() do local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid") if h then
		h.DisplayDistanceType = on and not worn[p.Character] and Enum.HumanoidDisplayDistanceType.Viewer or Enum.HumanoidDisplayDistanceType.None
		for _, o in p.Character:GetDescendants() do if o:IsA("BasePart") or o:IsA("Decal") then o.LocalTransparencyModifier = on and 0 or 1 end end
	end end
	if not on then for _, w in worn do hide(w.one) end end
end
local smear   -- 顔にカスタードをつける（下で決める）
--- 人形の部品につける。自作の形は、人形（Humanoid のある入れ物）の中に入れると描かれないので、外に置く
local function glue(p, to, at)
	p.Anchored, p.CanCollide, p.Massless = false, false, true p.CFrame = to.CFrame * at p.Parent = workspace make("Weld", { Part0 = to, Part1 = p, C0 = at }, p)
end
--- 部品 p を、姿 one の骨 k につける。p が消えると、外れる
local function stick(one, p, k, at, home)
	local q = { p, k, at } table.insert(one.hard, q) p.Anchored, p.CanCollide, p.Parent = true, false, home
	p.Destroying:Connect(function() table.remove(one.hard, table.find(one.hard, q)) end)
end
--- 遊ぶ人の頭と、顔に付けた物（眼鏡など）を、5人の頭の大きさにして写しておく。髪と帽子は、スキンのほうを使う。スキンを着ると元の人形は見えなくなるので、着る前に anew で写し直す
local face do
	local kept = setmetatable({}, { __mode = "k" })
	function face(char, anew)
		if kept[char] and not anew then return kept[char] end
		local m, head = Instance.new("Model"), char.Head:Clone() head.Parent = m kept[char] = m
		-- 顔の絵のすき間から肌の色が見えるのは、人形（Humanoid のある入れ物）の中だけで、外では白くなる。わずかに透かした部品なら、すき間が抜ける。肌だけの頭に重ねる
		if head:IsA("MeshPart") and head.TextureID ~= "" and not head:FindFirstChildOfClass("SurfaceAppearance") then head.Material = Enum.Material.SmoothPlastic local p = head:Clone() p.Name, p.Size, p.Transparency, p.Parent = "Paint", head.Size * 1.006, .01, m head.TextureID = "" end
		for _, a in char:GetChildren() do
			local h = a:IsA("Accessory") and a.AccessoryType ~= Enum.AccessoryType.Hair and a.AccessoryType ~= Enum.AccessoryType.Hat and a:FindFirstChild("Handle") local at = h and h:FindFirstChildOfClass("Attachment")
			if at and char.Head:FindFirstChild(at.Name) and not h:FindFirstChildOfClass("WrapLayer") then h:Clone().Parent = m end   -- 体に合わせて伸びる物（WrapLayer）は、人形の外では小さいまま
		end
		for _, o in m:GetDescendants() do
			if o:IsA("BasePart") then o.CanQuery, o.CanTouch = false, false elseif not (o:IsA("Decal") or o:IsA("SurfaceAppearance") or o:IsA("DataModelMesh")) then o:Destroy() end
		end
		local z, w = head.Size, .288 * S m.PrimaryPart = head m:ScaleTo(math.min(w / z.X, w * 1.1 / z.Y, w * 1.06 / z.Z))
		for _, p in m:GetChildren() do p:SetAttribute("At", CF(0, .132 * S - head.Size.Y / 2, 0) * HALF * head.CFrame:ToObjectSpace(p.CFrame)) end   -- 短い髪からも頭が出ないように、てっぺんを役の頭より少し下げる
		return m
	end
end
--- スキンの姿を、1人ぶん写す。own を渡すと、顔と肌の色は、その人形の物にする
local function figure(name, own)
	local f = (name == "chef" and diners["6"] or reels.cast[name]):Clone() f.Name = "Skin"
	for _, n in { "Hit", "Splat" } do local p = f:FindFirstChild(n) if p then p:Destroy() end end
	f.Hair.DoubleSided = true   -- 人によってはあごが細く、長い髪の裏側が見える
	local crown, m = {}, own and face(own) if name == "king" then for k, p in reels.cast.crown:GetChildren() do crown[k] = p:Clone() crown[k].Parent = f end end
	if m then
		local bare = f.Head.Color
		for _, p in f:GetChildren() do
			local top = p:GetAttribute("Bone") == "H"
			if p.Name == "Head" or p:GetAttribute("Face") or p:GetAttribute("Mouth") or top and p.Color == bare or top and name == "shades" and p.Name == "Bit" and m:FindFirstChild("Handle") then p:Destroy()   -- 耳と、自分の眼鏡に重なる眼鏡も外す
			elseif p:IsA("BasePart") and p.Color == bare and name ~= "lizard" then p.Color = m.PrimaryPart.Color end
		end
	end
	local one = gather({ ["1"] = f }, 1)[1] if m then for _, p in m:GetChildren() do stick(one, p:Clone(), 3, p:GetAttribute("At"), f) end end
	for _, p in f:GetDescendants() do if p:IsA("BasePart") or p:IsA("Decal") then p.LocalTransparencyModifier = 0 end end f.Parent = workspace hide(one) express(one)
	local leg for _, q in SKIN do if q[1] == name then leg = q[3] end end return { c = f, one = one, name = name, leg = leg, own = own, crown = crown }
end
local function understudy(char, clean)
	local w = worn[char] if w then w = figure(w.name, w.own) if not clean then smear(w.c, true, w.one) end return w end
	if not char or not rig(char) then return end
	char.Archivable = true local c = char:Clone() if not c then return end
	for _, o in c:GetDescendants() do if o:IsA("BaseScript") or o:IsA("Tool") or o:IsA("Animator") then o:Destroy() elseif o:IsA("BasePart") then o.CanCollide, o.CanQuery, o.CanTouch, o.LocalTransparencyModifier = false, false, false, 0 end end
	local h = c:FindFirstChildOfClass("Humanoid") h.DisplayDistanceType, h.EvaluateStateMachine = Enum.HumanoidDisplayDistanceType.None, false
	c.Name, c.PrimaryPart = "Center", c.HumanoidRootPart c.PrimaryPart.Anchored = true
	-- 背は5人にそろえたいが、人形は横に広い。間をとって、少しだけ大きくする。踊りの途中（逆立ちなど）でも呼ばれるので、背は、いまの姿勢ではなく関節の位置から出す
	local r, up = rig(c), 0 for _, k in { "LowerTorso", "UpperTorso", "Head" } do up += r.j[k].c0.Y - r.j[k].c1.Y end
	local tall, wide = REST.H.Y * S / (up - r.rest + REST.AL.Y * S), .62 * S / (c.UpperTorso.Size.X + c.RightUpperArm.Size.X * 2)
	c:ScaleTo(c:GetScale() * tall ^ .75 * wide ^ .25) c:PivotTo(AWAY) c.Parent = workspace
	if not clean then smear(c, true) end
	return { c = c, r = rig(c) }
end
local reeling   -- 先に作った屋上と食堂の外を映しているか
local caption = make("TextLabel", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(.5, .48), Size = UDim2.fromOffset(500, 140), FontFace = Font.fromEnum(Enum.Font.Garamond), TextSize = 100, Text = "INMU KING", TextColor3 = Color3.new(1, 1, 1), TextTransparency = 1, ZIndex = 7 }, gui)
make("UIScale", {}, caption)   -- 字の大きさは 100 までしか選べないので、拡大をかけて画面の幅に合わせる（100 のときの幅は 384）
-- 終わりの縦書きの字。Roblox には縦書きも明朝も無いので、絵（title.png）を使う。大きさと右のあきは、画面の高さとの比
local sorry = make("ImageLabel", { BackgroundTransparency = 1, SizeConstraint = Enum.SizeConstraint.RelativeYY, Size = UDim2.fromScale(.3155, .8205), AnchorPoint = Vector2.new(1, 0), ImageContent = hall.Title.ImageContent, ImageTransparency = 1, ZIndex = 7 }, gui)
task.spawn(function() game:GetService("ContentProvider"):PreloadAsync({ sorry }) end)
local shot   -- 自分の人形の、頭のあるはずの所と、いまある所（studs）
--- MV の主役を、自分の人形にさせる。W は立つ所、B は骨。手に持つ物・冠・横木が合うように、手と頭と首の位置を骨へ書き戻す。who を渡すと、その人形にさせる。mouth と role は、役の顔と名前。grab は、左右の手の { 元の役の手と同じ所へ届かせる強さ（0〜1）, 1 なら物の上に置く手・-1 なら物を握る手 }
local function star(W, B, who, grab, mouth, role)
	who = who or double if not who then return end
	if who.one then   -- スキンの姿は、役と骨が同じなので、そのまま演じる。顔までその役の姿なら、元の人に任せる。王の冠は、場面が頭にのせる
		if role == who.name and not who.own then return false end for _, p in who.crown do p.LocalTransparencyModifier = role == "king" and 1 or 0 end local ps, cs, y = {}, {}, B[1].Y / S if who.leg and y > .76 and y < 1.2 then B = hem(B, who.leg) end fit(who.one, B, W, ps, cs) move(ps, cs) express(who.one, mouth) shot = {} return
	end
	local r, c, y = who.r, who.c, B[1].Y / S local seat = y < .76 or y > 1.2   -- 座る所と宙に浮く所は、床ではなく腰の高さに合わせる
	local at = seat and W * CF(B[1].Position) * HALF * CF(-r.j.LowerTorso.c0.Position) or W * CF(B[1].X, -r.rest + REST.AL.Y * S, B[1].Z) * HALF
	--- 人形は腕が短く手が大きいので、祈る手やお盆を持つ手は、向きをまねるだけだと左右に離れる。首から見た手の位置を、役にそろえる
	local function grip(P, Q, lift)
		local neck, l = B[3] * V(0, -.1425 * S, 0), {} B.big = r.j.RightHand.size.Z / 2 - .045 * S local both = smooth((.56 - (B[6].Position - B[12].Position).Magnitude / S) / .1)
		for k, g in { [6] = 1, [12] = -1 } do
			local o, j = B[2].Rotation:Inverse() * (B[k].Position - neck), r.j[ORDER[k]]
			o = V(g * math.max(g * o.X, j.size.X * .45), o.Y, o.Z + .05 * S)
			l[k - 2] = (P[k] + Q[k] * j.c1.Position):Lerp(P[2] + Q[2] * r.j.Head.c0.Position + Q[2] * HALF * o, both):Lerp(at:Inverse() * W * (B[k] * V(0, 0, grab[k][2] * B.big)) - lift, grab[k][1])
		end
		return l
	end
	c.PrimaryPart.CFrame = at local P, Q, lift = puppet(r, B, Vector3.zero, seat, grab and grip)
	shot = { (W * B[3]).Position, (at * CF(P[3] + lift)).Position } at = W:Inverse() * at * CF(lift)
	for _, k in { 6, 12 } do B[k] = at * CF(P[k] + Q[k] * r.j[ORDER[k]].c1.Position) * Q[k].Rotation * HALF end
	B[3] = at * CF(P[3]) * Q[3].Rotation * HALF
	B[2] = at * CF(P[2] + Q[2] * r.j.Head.c0.Position) * Q[2].Rotation * HALF * CF(0, -.09 * S, .10 * S - c.Head.Size.Z / 2)   -- 横木（胸の骨の .09m 上、.17m うしろ）が、首のつけ根の高さで、頭のすぐうしろに来る
end
--- 冠の大きさ（役の頭の何倍か）。髪や帽子の外に出るように、その幅に合わせる
local function brim(c)
	local k, wide = c.Head.Size.Y / (.285 * S), 0
	for _, a in c:GetChildren() do if a:IsA("Accessory") and (a.AccessoryType == Enum.AccessoryType.Hair or a.AccessoryType == Enum.AccessoryType.Hat) then
		local p = a:FindFirstChildWhichIsA("BasePart") if p then wide = math.max(wide, math.min(p.Size.X, p.Size.Z)) end
	end end
	return clamp(wide / (.32 * S), k, k * 1.4)
end
local function reel(t)
	shot = nil local eye, still = reels.show(t)
	if double then
		splats[double.c].LocalTransparencyModifier = 1
		if double.one then if not shot then hide(double.one) end
		elseif shot and not still then   -- 顔の大写しは、自分の人形の頭の高さと大きさに合わせる
			local d = eye.Position - shot[1] eye += (shot[2] - shot[1] + d * (double.c.Head.Size.Y / (.285 * S) - 1)) * (1 - smooth((d.Magnitude / S - 1.4) / 1.2))
		elseif not shot then double.c.PrimaryPart.CFrame = AWAY end
	end
	caption.TextTransparency, caption.UIScale.Scale = t >= 10.3 and t < 12.6 and 0 or 1, cam.ViewportSize.X * .84 / 384
	sorry.Position, sorry.ImageTransparency = UDim2.new(1, -.1574 * cam.ViewportSize.Y, .1089, 0), 1 - math.clamp((t - 237.75) / .35, 0, 1) * (1 - smooth((t - 240.85) / 1.25))
	-- 部屋の明かりは Focus の近くから付いていくので、近いあいだは動かさない
	local at = eye for _, q in { reels.lit, gag and gag.at or nil } do if (eye.Position - q.Position).Magnitude < 450 then at = q end end
	cam.CameraType, cam.CFrame, cam.Focus = Enum.CameraType.Scriptable, eye, at
end
--- パイの場面を終えて、自分の目にもどる
local function over()
	if not gag then return end local eye = gag.eye rest, gag = now() + 3, nil
	if film then film = nil caption.TextTransparency, sorry.ImageTransparency = 1, 1 end
	for _, p in splats do p.LocalTransparencyModifier = 0 end
	if double then splats[double.c]:Destroy() splats[double.c] = nil double.c:Destroy() end if cook then cook.c:Destroy() end double, cook = nil, nil
	reels.back() others(true) focus() cam.CFrame, cam.CameraType, cam.FieldOfView = eye, Enum.CameraType.Custom, 60 refresh()
end
local function switch(on)
	over() if (film ~= nil) == on then return end
	for _, p in splats do p:Destroy() end table.clear(splats)
	if on then
		local body = me.Character and me.Character:FindFirstChild("HumanoidRootPart") if body then body.Anchored = true end   -- MV のあいだは、立っていた床もしまうので、落ちないように止めておく
		local w = worn[me.Character] if not w or w.name ~= "c3" or w.own then double = understudy(me.Character) end net:FireServer("dance", false)   -- 主役と同じ姿なら、MV のまま流す
		reels.star(double and star, double and double.r and brim(double.c)) reels.stage(0) reels.clear()
	else reels.star() reels.back() if double then double.c:Destroy() double = nil end end
	film, reeling, caption.TextTransparency, sorry.ImageTransparency = on and now() or nil, nil, 1, 1
	if not on then focus() cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 60 end
	others(not on) refresh()
end

-- ───── 食堂の人たち: ふだんは食べて話し、だれかの顔にパイが当たると笑う ─────
local laugh, mirth, chef = {}, table.create(9, 0), { yaw = 0, want = 0, t = -9 }
local function swing(t, a, b, speed) local n = b - a local x = (t * speed) % (2 * n) return a + (x < n and x or 2 * n - x) end
local function dine(b, dt)
	local film, seat, n = film or gag, gag and gag.seat or 3, frame(b) + hallMeta.zero   -- MV とパイの場面では、MV の動きのとおりにする
	local t, parts, places, at, reach = now(), {}, {}, film and reader("hall", n - hallMeta.first), nil
	local step, windup, hand = math.min(1, dt * 6), t - chef.t, nil
	for i, one in folk do
		local B
		if film then   -- MV で当たるのは、まん中の席の3番の人。ほかの人に当てたときは、3番の人と席をかわる
			local k = i == seat and 3 or i == 3 and seat or i B = bones(at, k) express(one, k ~= 3 and at(1014 + k) > 100 and "laugh")
		elseif i == 6 then
			B = bones(reader("hall", windup < 1.1 and 27 + windup * 38 or swing(t, 22, 27, 4)), 6)
			chef.yaw += ((chef.want - chef.yaw + PI) % (2 * PI) - PI) * math.min(1, dt * 9)
			local P = B[1].Position local turn = CF(P) * A(0, chef.yaw, 0) * CF(-P) for k = 1, 15 do B[k] = turn * B[k] end chef.turn = turn
		else
			local on = (laugh[i] or 0) > t mirth[i] += ((on and 1 or 0) - mirth[i]) * step express(one, mirth[i] > .4 and "laugh")
			B = mix(bones(reader("hall", swing(t + i * 1.7, 0, 27, 11 + i)), i), bones(reader("hall", swing(t + i * .4, 75, 94, 26)), i), mirth[i])
		end
		if i == 3 then hand = B[12] end
		if film and i == 3 and double then
			hide(one) if double.one then star(HALL, B) else
				puppet(double.r, B, Vector3.zero, true)
				double.c.PrimaryPart.CFrame = HALL * CF(B[1].Position) * HALF * CF(-double.r.j.LowerTorso.c0.Position)
			end
		elseif i == 6 and cook then hide(one) local was = B[12].Position star(HALL, B, cook) reach = B[12].Position - was   -- 腕の長さがちがうぶん、パイも動かす
		else fit(one, B, HALL, parts, places) end
	end
	-- 杯と、料理人のパイ
	local cup, pie = hall.FilmCup, hall.FilmPie local base = pie.PrimaryPart:GetAttribute("Offset")
	local still = at or reader("hall", 20) local c = seven(still, 1006)
	if not film then c = hand * bones(still, 3)[12]:Inverse() * c   -- 笑っても、右手から離さない
	elseif double and double.r then c += HALL:PointToObjectSpace((double.c.RightHand.CFrame * double.r.j.RightHand.c1).Position) - hand.Position + (c.Position - hand.Position) * .9 end   -- 人形の手は大きいので、少し外に持たせる
	parts[#parts + 1], places[#places + 1] = cup, HALL * c * CF(cup:GetAttribute("Center") * S)
	local cf
	if film then
		cf = seven(at, 999)
		if double and double.r then   -- パイは、自分の人形の顔へ届かせる
			local head = double.c.Head
			cf += (HALL:PointToObjectSpace(head.Position) + V(0, 0, head.Size.Z / 2 - .144 * S) - bones(at, 3)[3].Position) * (smooth((n - 975) / 11) * (1 - smooth((n - 999) / 7)))
		end
		if reach then cf += reach * (1 - smooth((n - 973) / 6)) end
	else cf = (windup > .5 and windup < 2.2) and AWAY or chef.turn * seven(reader("hall", windup < .5 and 27 + windup * 38 or swing(t, 22, 27, 4)), 999) end
	for _, p in pie:GetChildren() do parts[#parts + 1], places[#places + 1] = p, HALL * cf * p:GetAttribute("Offset") end
	move(parts, places)
end

-- ───── パイ ─────
local GRAVITY, flying, arms = 60, {}, {}
local function sound(name, where, speed, volume)
	local a = make("Attachment", { WorldPosition = where }, workspace.Terrain) local s = make("Sound", { SoundId = "rbxasset://sounds/" .. name, PlaybackSpeed = speed, Volume = volume * LOUD, RollOffMaxDistance = 120 }, a) s:Play() task.delay(2, a.Destroy, a)
end
local function drops(where)   -- 飛び散るカスタード。目のすぐ前では画面をふさぐので出さない（自分に当たったときは、blind の絵がかかる）
	if (workspace.CurrentCamera.CFrame.Position - where).Magnitude < 3 then return end
	for _ = 1, 12 do
		local r = math.random() * .22 + .1 local p = make("Part", { Shape = Enum.PartType.Ball, Size = Vector3.one * r * 2, Color = rgb(250, 212, 104), Material = M.SmoothPlastic, Position = where, CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false, Massless = true }, workspace)
		p.AssemblyLinearVelocity = V(math.random() * 26 - 13, math.random() * 18 + 4, math.random() * 26 - 13) task.delay(.9, p.Destroy, p)
	end
end
local function melt(p) if p.Parent then local t = Tween:Create(p, TweenInfo.new(.5), { Transparency = 1 }) t:Play() t.Completed:Wait() p:Destroy() end end
function smear(model, stay, one)   -- 人形の頭の大きさに合わせる。stay なら、消さずに置いておく。one は、スキンの写しの姿
	local head, w = model:FindFirstChild("Head"), worn[model] if not head then return end
	if splats[model] then splats[model]:Destroy() end
	local p = hall.Splat:Clone() one = one or w and w.one or model.Parent == diners and folk[tonumber(model.Name)]
	if one then stick(one, p, 3, CF(p:GetAttribute("Center") * S), w and w.c or model)
	else
		local k = head.Size.Y / (.285 * S) p.Size *= k
		glue(p, head, HALF * CF(0, 0, head.Size.Z / 2 - .144 * S * k) * CF(p:GetAttribute("Center") * S * k))
	end
	splats[model] = p if stay then return end
	task.delay(4.5, function() melt(p) if splats[model] == p then splats[model] = nil end end)
end
local function blind()   -- 自分の顔に当たると、画面にもカスタードがかかって垂れる
	for _, q in { { .2, .3, .5 }, { .78, .24, .58 }, { .5, .52, .42 }, { .1, .74, .34 }, { .9, .68, .4 }, { .46, .1, .3 } } do
		local size, x, y = q[3] * (.85 + math.random() * .3), q[1] + math.random() * .08 - .04, q[2] + math.random() * .08 - .04
		local f = make("ImageLabel", { ImageContent = hall.Cream.ImageContent, BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(x, y), Size = UDim2.fromScale(size * .5, size * .6), SizeConstraint = Enum.SizeConstraint.RelativeYY, Rotation = math.random(-16, 16) }, cream)
		Tween:Create(f, TweenInfo.new(.14, Enum.EasingStyle.Back), { Size = UDim2.fromScale(size, size * 1.18) }):Play()
		task.delay(.45 + math.random() * .3, function()
			Tween:Create(f, TweenInfo.new(1.5, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Position = UDim2.fromScale(x, y + .55) }):Play()
			Tween:Create(f, TweenInfo.new(.7, Enum.EasingStyle.Linear, Enum.EasingDirection.In, 0, false, .8), { ImageTransparency = 1 }):Play() task.delay(1.6, f.Destroy, f)
		end)
	end
end
--- パイが当たる物だけを調べるきまり。投げた人は除く
local function sift(char) local r = RaycastParams.new() r.FilterDescendantsInstances, r.CollisionGroup = { char }, "Pie" return r end
--- a から b までのあいだで、最初に体に触れる人（MV と屋上の人たち）と、その所。壁があれば、そこまで。3つ目は、壁があったか
local function touch(a, b, rule)
	local d = b - a local far = d.Magnitude if far < .01 then return end
	local wall = workspace:Raycast(a, d, rule) d /= far far = wall and wall.Distance or far local who, near = nil, far + .01
	for _, m in reels.marks do for _, j in { 3, 2, 1, 8, 14 } do   -- 頭・胸・腰・ひざ
		local c = (m[2] * m[3][j]).Position - a local k = clamp(c:Dot(d), 0, far) if k < near and (c - d * k).Magnitude < .42 * S then who, near = m, k end
	end end
	return who, a + d * near, wall ~= nil
end
local SHOW = {}
function SHOW.pie(id, from, v, t, char)
	if film or gag then return end   -- 場面のあいだは、ほかのパイを出さない（カメラのすぐ前を横切るので）
	local m, rule = hall.FilmPie:Clone(), sift(char) m.Parent = workspace flying[id] = { m = m, from = from, at = from, v = v, t = t, by = char, rule = rule }
	if char and char:FindFirstChildOfClass("Humanoid") then arms[char] = arms[char] or {} if char ~= me.Character then arms[char].t = os.clock() end end
	sound("action_jump.mp3", from, 1.7, .8)
end
--- 自分が当てたか、当てられたとき、MV の場面で見せなおす: パイを構える所から、顔に当たって、みんなが笑う所まで
local function replay(target, by)
	local cook6, mine = diners["6"], me.Character local own = by == mine if target == cook6 and own then target, by = mine, cook6 end   -- 料理人に当てると、投げ返される
	local seat = target.Parent == diners and tonumber(target.Name)
	if film or gag or going or now() < rest or not own and now() < lull or not mine or not zone or zone.far or target ~= mine and by ~= mine or seat and seat > 5 then return end
	rest = now() + 15
	local a, b = not seat and understudy(target) or nil, by ~= cook6 and understudy(by, true) or nil
	local at = reader("hall", 31) if a and a.r then puppet(a.r, bones(at, 3), Vector3.zero, true) end if b and b.r then puppet(b.r, bones(at, 6), Vector3.zero) end   -- 関節は1コマおくれて動くので、先に始めの形にしておく
	task.wait(.4)   -- 本当に当たった所を、先に見せる
	local body = mine:FindFirstChild("HumanoidRootPart")
	if film or going or not body or not seat and not a then for _, u in { a or false, b or false } do if u then u.c:Destroy() end end if a then splats[a.c]:Destroy() splats[a.c] = nil end return end
	body.Anchored = true double, cook, gag = a, b, { seat = seat or 3, t = now(), last = 2.75, eye = cam.CFrame, who = a and a.c or target } if not own then lull = now() + 18 end reels.back() others(false) refresh()
	for i in folk do if i ~= 6 and i ~= seat then laugh[i] = now() + 4 + (i * .37) % 1 end end
end
local struck = {}   -- 人に当たって消えたパイ。その人たちはサーバーにはいないので、あとから届く、壁に当たった知らせは聞き流す
--- MV の人の顔に、カスタードをつける。場面のあいだは残しておく
local function daub(m) local p = hall.Splat:Clone() reels.cream(m, p) task.delay(4.5, function() while gag do task.wait(.2) end melt(p) end) return p end
--- パイが MV の人に当たったとき。自分が投げたパイなら、その場所の MV の場面を流す。当たった人がそのまま演じる（自分が主役になるのは「MVを見る」だけ）
local function enter(id, q, m, where)
	flying[id], struck[id] = nil, true q.m:Destroy() drops(where) sound("impact_water.mp3", where, 1.5, .5)
	daub(m) local mine, name = me.Character, (m[5] or ""):match("^[^+]*")
	if q.by ~= mine then return end net:FireServer("struck", id)
	if film or gag or going or now() < rest then return end rest = now() + 15
	task.wait(.4)   -- 本当に当たった所を、先に見せる
	local body = mine:FindFirstChild("HumanoidRootPart")
	if film or gag or going or not body then rest = now() + 1 return end
	if m[5] and m[5] ~= name then daub({ reels.who[name] }) end   -- 同じ人の2人目は、場面では1人目になる
	local from, to = reels.scene(m[4], select(3, beat())) body.Anchored = true reels.clear()
	gag = { t = now(), last = to - from, to = to, eye = cam.CFrame, at = body.CFrame } film = now() - from
	for _, k in flying do k.m:Destroy() end table.clear(flying) others(false) refresh()
end
function SHOW.hit(id, where, normal, target, front)
	if struck[id] then struck[id] = nil return end local q = flying[id] flying[id] = nil
	if film or gag or (cam.CFrame.Position - where).Magnitude > 250 then if q then q.m:Destroy() end return end
	drops(where) sound("impact_water.mp3", where, 1.5, .5)
	if target then
		if q then q.m:Destroy() end if not front then return end   -- 横やうしろから当たったときは、しぶきだけ
		smear(target) if target == me.Character then blind() end
		for i in folk do if i ~= 6 and target.Name ~= tostring(i) then laugh[i] = now() + 2.2 + (i * .37) % 1 end end
		if q then task.spawn(replay, target, q.by) end
	elseif q then   -- 壁や床に貼りついて、少しして消える
		q.m:PivotTo(CFrame.lookAlong(where + normal * .15, normal) * A(PI / 2, 0, 0)) task.delay(2.5, q.m.Destroy, q.m)
	end
end
function SHOW.chef(char, t)
	local P, h = (HALL * bones(reader("hall", 27), 6)[1]).Position, char:FindFirstChild("Head") if not h then return end
	local d = h.Position - P chef.t, chef.want = t, math.atan2(d.X, d.Z) - math.atan2(-.62, -1.37)
end
net.OnClientEvent:Connect(function(what, ...) SHOW[what](...) end)

local thrown, charted = 0, 0
--- ねらえる人の頭を、順に try へ渡す。2つ目が true なら、壁の向こうかどうかは見なくてよい
local function heads(try)
	if dining(me.Character) then for i = 1, 9 do try(diners[tostring(i)].Head.Position, true) end end
	for _, p in Players:GetPlayers() do if p ~= me and p.Character and p.Character:FindFirstChild("Head") then try(p.Character.Head.Position, true) end end
	for _, m in reels.marks do try((m[2] * m[3][3]).Position) end
end
--- 小さいマップを、自分の立つ所と向き（studs）に合わせる
local function chart(me)
	local from, look = zone.far and PLACE[zone[1]].Position / S or LOT, me.LookVector local at = me.Position / S - from local y = at.Y
	local n = zone.far and zone[1] or y > 10 and "5" or y > 4.6 and "4" or y > 1.6 and "3" or y > -1 and "2" or y > -6 and "1" or "0"
	for k, f in sheets do f.Visible = k == n end sheets[n].Position = UDim2.new(.5, -at.X * DOT, .5, -at.Z * DOT) arrow.Rotation = math.deg(math.atan2(look.X, -look.Z))
	if os.clock() < charted then return end charted = os.clock() + .1 local k = 0
	heads(function(w)
		local d = w / S - from - at if k > 60 or math.abs(d.Y) > 3 or math.abs(d.X) * DOT > 58 or math.abs(d.Z) * DOT > 44 then return end k += 1
		if not dots[k] then dots[k] = make("Frame", { BorderSizePixel = 0, AnchorPoint = Vector2.new(.5, .5), Size = UDim2.fromOffset(5, 5), BackgroundColor3 = rgb(255, 206, 60), ZIndex = 2 }, pane) make("UICorner", { CornerRadius = UDim.new(1, 0) }, dots[k]) end
		dots[k].Visible, dots[k].Position = true, UDim2.new(.5, d.X * DOT, .5, d.Z * DOT)
	end)
	for i = k + 1, #dots do dots[i].Visible = false end
end
local function toss(target)   -- target へ投げる。無ければ、画面の真ん中に近い人をねらう
	if film or gag or os.clock() - thrown < .45 or not me.Character then return end
	if not target then
		local best, eye, mid, head, rule = .75, cam.CFrame.Position, cam.CFrame.LookVector, me.Character:FindFirstChild("Head"), sift(me.Character) target = eye + mid * 50
		heads(function(at, open)
			local a = math.acos(clamp((at - eye).Unit:Dot(mid), -1, 1)) if a < best and (at - eye).Magnitude < 90 and (open or head and not workspace:Raycast(head.Position, at - head.Position, rule)) then best, target = a, at end
		end)
	end
	thrown = os.clock() arms[me.Character] = arms[me.Character] or {} arms[me.Character].t = thrown
	net:FireServer("throw", target)
	local hrp = me.Character:FindFirstChild("HumanoidRootPart") local d = hrp and (target - hrp.Position) * V(1, 0, 1) if hrp and d.Magnitude > 1 then hrp.CFrame = CFrame.lookAlong(hrp.Position, d) end
end

--- 画面の点を押したとき。人を押したら、その人へ投げる。食堂では、人のいない所へも投げる
local function pick(x, y)
	if not me.Character then return end local ray, rule = cam:ViewportPointToRay(x, y), sift(me.Character) local far = ray.Direction * 200
	local m, at = touch(ray.Origin, ray.Origin + far, rule) if not m then at = nil end
	if not at then   -- 指では、小さく見える人を正しくは押せない。30ドットまでの近さなら、その人の頭をねらう
		local best = 30 heads(function(w, open)
			local a, b = cam:WorldToViewportPoint(w + V(0, open and .35 * S or 0, 0)), cam:WorldToViewportPoint(w - V(0, .8 * S, 0))   -- スキンの顔は、人形の頭より高い所にある
			local k = clamp((y - a.Y) / math.max(b.Y - a.Y, 1), 0, 1) local d = ((a:Lerp(b, k) - V(x, y, 0)) * V(1, 1, 0)).Magnitude
			if a.Z > 0 and d < best and (open or not workspace:Raycast(ray.Origin, w - ray.Origin, rule)) then best, at = d, w end
		end)
	end
	if at then toss(at) elseif dining(me.Character) then local hit = workspace:Raycast(ray.Origin, far, rule) toss(hit and hit.Position or ray.Origin + ray.Direction * 60) end
end

-- ───── 操作 ─────
local PRESS = {}
PRESS[main] = function()
	local h, hrp = human(), me.Character and me.Character:FindFirstChild("HumanoidRootPart") if film or gag or not h or not hrp then return end
	if not dancing() then   -- 屋上では5人と同じ向き、ほかではカメラの方を向く
		hrp.AssemblyLinearVelocity = Vector3.zero
		hrp.CFrame = zone and zone[1] == "roof" and CF(hrp.Position) * HALF or CFrame.lookAlong(hrp.Position, cam.CFrame.LookVector * V(-1, 0, -1))
	end
	net:FireServer("dance", not dancing())
end
PRESS[view] = function() atlas.Visible, rack.Visible = false, false fade(0, .15) task.wait(.18) switch(not film) fade(1, .4) end
PRESS[pie] = function() toss() end
--- 行き先へ移る。先に行き先の物を出してから、サーバーに動かしてもらう
local function travel(name)
	if film or gag or going then return end atlas.Visible = false fade(0, .15) going = goal(name) task.wait(.2) net:FireServer("go", name)
	local t0 = os.clock() repeat task.wait() until not me.Character or not me.Character.PrimaryPart or (me.Character:GetPivot().Position - going.Position).Magnitude < 4 * S or os.clock() - t0 > 2
	cam.CFrame = going * CFrame.lookAt(V(0, 2.2, 5) * S, V(0, 1.2, 0) * S) task.wait(.1) going = nil fade(1, .35)
end
PRESS[map] = function() if not film and not gag then atlas.Visible, rack.Visible = not atlas.Visible and not rack.Visible, false end end
--- スキンの一覧。はじめて開いたときと、顔を切り替えたときに並べる。上の段で、自分の顔のまま着るか、顔までその人になるかを選ぶ
local stock do
	local list, pair, RED, NAVY = {}, {}, rgb(206, 34, 52), rgb(38, 54, 92)
	local function mark()
		local skin, mask = me:GetAttribute("Skin") or "", me:GetAttribute("Mask") and 2 or 1
		for n, b in list do b.BackgroundColor3 = n == skin and RED or NAVY end for k, b in pair do b.BackgroundColor3 = k == mask and RED or NAVY end
	end
	local function cell(x, y, w, h, text) local b = make("TextButton", { AutoButtonColor = true, Text = text, TextColor3 = Color3.new(1, 1, 1), FontFace = BOLD, TextScaled = true, Position = UDim2.fromScale(x, y), Size = UDim2.fromScale(w, h), ZIndex = 6 }, rack) make("UICorner", { CornerRadius = UDim.new(0, 8) }, b) return b end
	function stock()
		if not pair[1] then
			for k, t in { "自分の顔", "キャラの顔" } do
				pair[k] = cell(.012 + (k - 1) * .4414, .018, .4354, .15, t) make("UIPadding", { PaddingTop = UDim.new(.28, 0), PaddingBottom = UDim.new(.28, 0) }, pair[k])
				pair[k].Activated:Connect(function() net:FireServer("mask", k == 2) end)
			end
			me:GetAttributeChangedSignal("Skin"):Connect(mark) me:GetAttributeChangedSignal("Mask"):Connect(stock)
		end
		for _, b in list do b:Destroy() end
		local own = not me:GetAttribute("Mask") and me.Character and me.Character:FindFirstChild("Head") and me.Character or nil
		for i = 0, #SKIN do
			local name, text = nil, "もとの姿" if i > 0 then name, text = SKIN[i][1], SKIN[i][2] end
			local b = cell(.012 + i % 7 * .1396, .18 + i // 7 * .405, .1336, .397, "") list[name or ""] = b
			make("UITextSizeConstraint", { MaxTextSize = clamp(cam.ViewportSize.Y * .032, 9, 24) }, make("TextLabel", { BackgroundTransparency = 1, Position = UDim2.fromScale(.04, .81), Size = UDim2.fromScale(.92, .17), Text = text, TextColor3 = Color3.new(1, 1, 1), FontFace = BOLD, TextScaled = true, ZIndex = 8 }, b))
			if name then
				local v, u, parts, places = make("ViewportFrame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, .81), Ambient = rgb(170, 170, 176), LightColor = rgb(255, 250, 240), LightDirection = V(-.4, -.8, -1), ZIndex = 7 }, b), figure(name, own), {}, {}
				v.CurrentCamera = make("Camera", { FieldOfView = 27, CFrame = CFrame.lookAt(V(.5, 1.3, 4.6) * S, V(0, 1, 0) * S) }, v)
				local B = {} for k, n in BONE do B[k] = CF(REST[n] * S) end for k = 16, 21 do B[k] = 0 end fit(u.one, B, CFrame.identity, parts, places) for k, p in parts do p.CFrame = places[k] end u.c.Parent = v
			else make("ImageLabel", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, .81), ScaleType = Enum.ScaleType.Crop, Image = `rbxthumb://type=Avatar&id={me.UserId}&w=420&h=420`, ZIndex = 7 }, b) end
			b.Activated:Connect(function() rack.Visible = false net:FireServer("skin", name) end)
		end
		mark()
	end
end
PRESS[dress] = function() if film or gag then return end if stock then stock() stock = nil end atlas.Visible, rack.Visible = false, not rack.Visible end
PRESS[eye] = function()
	if film or gag then return end
	local inside = me.CameraMode == Enum.CameraMode.LockFirstPerson
	me.CameraMode = inside and Enum.CameraMode.Classic or Enum.CameraMode.LockFirstPerson
	if inside then me.CameraMinZoomDistance = 11 Run.RenderStepped:Wait() Run.RenderStepped:Wait() me.CameraMinZoomDistance = .5 end   -- 戻しただけでは、寄りきったままになる
	refresh()
end
for b, f in PRESS do b.Activated:Connect(f) end for n, b in cells do b.Activated:Connect(function() travel(n) end) end
local BIND = { V = eye, E = main, ButtonX = main, C = view, ButtonY = view, F = pie, ButtonB = pie, M = map, DPadUp = map, G = dress, DPadLeft = dress }
UIS.InputBegan:Connect(function(i, used)
	if used then return end
	if i.UserInputType == Enum.UserInputType.MouseButton1 then local p = UIS:GetMouseLocation() pick(p.X, p.Y)
	elseif i.KeyCode == Enum.KeyCode.ButtonR2 then toss()
	elseif BIND[i.KeyCode.Name] then PRESS[BIND[i.KeyCode.Name]]() end
end)
UIS.TouchTapInWorld:Connect(function(p, used) if not used then pick(p.X, p.Y) end end)   -- この座標は、画面の上のすき間（GuiInset）をもう含んでいる
local function spawned(char)
	switch(false) refresh() char:GetAttributeChangedSignal("Dance"):Connect(refresh)
	local h = char:WaitForChild("Humanoid") cam.CameraSubject = h   -- 場面の途中で生き返ると、カメラが前の体を追ったままになる
	h:GetPropertyChangedSignal("MoveDirection"):Connect(function() if h.MoveDirection.Magnitude > 0 and char:GetAttribute("Dance") then net:FireServer("dance", false) end end)
	h.Jumping:Connect(function(on) if on and char:GetAttribute("Dance") then net:FireServer("dance", false) end end)
end
me.CharacterAdded:Connect(spawned) if me.Character then task.spawn(spawned, me.Character) end

-- ───── 曲。上げた素材の番号を INMU の属性 Song に入れると鳴る。曲の0秒は MV の頭。鳴らす所は時刻から決まる。大きくずれたら飛ばし、小さなずれは、音が途切れないように、速さを1.5%まで変えて直す ─────
if root:GetAttribute("Song") then
	local s, V, again = make("Sound", { SoundId = root:GetAttribute("Song"), Looped = true }, game:GetService("SoundService")), .272 * LOUD, 0 s:Play()
	Run.Heartbeat:Connect(function()
		local _, _, b = beat(true) local mv = film and not gag local want = mv and now() - film or SONG[1] + (b < OVER and b or b - TURN) * 60 / meta.BPM   -- パイの場面では、歩くときの曲がそのまま続く
		local off = want - s.TimePosition s.Volume, s.PlaybackSpeed = V, 1 + math.clamp(math.abs(off) > .02 and off * .3 or 0, -.015, .015)
		if s.IsLoaded and math.abs(off) > .3 and os.clock() > again then s.TimePosition, again = want + .15, os.clock() + 1 end   -- 飛ばすと、鳴りだすまでに約0.15秒かかる
	end)
end

-- ───── 毎コマ ─────
local held, rigs = {}, {}
local function drop(char) for _, q in held[char] or {} do q:Destroy() end held[char], rigs[char], arms[char] = nil, nil, nil end
--- スキンを脱いで、人形を見えるようにする
local function strip(char)
	local w, h = worn[char], char:FindFirstChildOfClass("Humanoid") worn[char] = nil drop(char) w.on:Disconnect() w.c:Destroy() for o, t in w.was do o.Transparency = t end
	if h then h.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.Viewer end
end
--- スキンを着ている人の姿を、人形のいまの形か、踊りの形にする。b と leap は踊りの拍
local function parade(b, leap)
	local parts, places, D = {}, {}, nil
	for _, p in Players:GetPlayers() do
		local char, name = p.Character, p:GetAttribute("Skin") local w, own = worn[char], not p:GetAttribute("Mask") and char or nil
		if w and (w.name ~= name or w.own ~= own or w.stale) then strip(char) w = nil end
		if char and name and not w and rig(char) then
			drop(char) face(char, true) w = figure(name, own) w.was, worn[char] = {}, w
			local function ghost(o) if o:IsA("BasePart") or o:IsA("Decal") then w.was[o] = o.Transparency o.Transparency = 1 return true end end
			for _, o in char:GetDescendants() do ghost(o) end w.on = char.DescendantAdded:Connect(function(o) w.stale = ghost(o) or w.stale end)   -- 眼鏡などが遅れて届いたら、顔を写し直して着なおす
			char.Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			if p ~= me then   -- Roblox が出す名前は、人形の頭に合わせて出て、スキンの顔に重なる。消して、スキンの頭の上に出しなおす
				local top = 0 for _, q in w.one.hard do if q[2] == 3 then top = math.max(top, q[3].Y + q[1].Size.Y / 2) end end
				make("UIStroke", { Thickness = 1.5, Transparency = .3 }, make("TextLabel", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Text = p.DisplayName, TextColor3 = Color3.new(1, 1, 1), FontFace = BOLD, TextSize = 17 }, make("BillboardGui", { Adornee = w.c.Head, Size = UDim2.fromOffset(260, 24), StudsOffsetWorldSpace = V(0, top + .5, 0), MaxDistance = 100 }, w.c)))
			end
		end
		local hrp = w and char:FindFirstChild("HumanoidRootPart") local W = hrp and hrp.CFrame * HALF local B = W and pose(char, W)
		if B then
			local dance = char:GetAttribute("Dance")
			if dance then D = D or roofBones(b, 3, leap) B, W = D, hrp.CFrame * CF(0, -hrp.Size.Y / 2 - char.Humanoid.HipHeight, 0) * HALF * CF(-CENTER.X, 0, -CENTER.Z)
			else for k = 16, 19, 3 do B[k], B[k + 1], B[k + 2] = .42, .1, -.2 end if held[char] then B[19], B[20], B[21] = .1, .3, .1 end end
			if w.leg then B = hem(B, w.leg) end
			sing(w.one, dance and reader("cut", frame(b))(561) / 1e5 or 0) fit(w.one, B, W, parts, places)
			local thin = char.Head.LocalTransparencyModifier   -- 一人称では、人形と同じように見えなくなる
			if w.thin ~= thin then w.thin = thin for _, o in w.c:GetDescendants() do if o:IsA("BasePart") or o:IsA("Decal") then o.LocalTransparencyModifier = thin end end end
		end
	end
	for char in worn do if not char.Parent then strip(char) end end
	move(parts, places)
end
Run.PreSimulation:Connect(function()   -- 人形の関節は、歩きの動きが書かれたあと、体が動く前に書きかえる
	local at, leap = beat() local B = not film and roofBones(at, 3, leap)
	for _, p in Players:GetPlayers() do
		local char = p.Character local r = char and rigs[char]
		local tossed = arms[char] and arms[char].t and os.clock() - arms[char].t < .7
		local busy = char and not film and not gag and (char:GetAttribute("Dance") and "dance" or (tossed or dining(char)) and "pie")
		if busy and not r then r = rig(char) if r then rigs[char] = r end end
		local w = worn[char]
		if busy == "dance" and r then if not w then puppet(r, B, B[1].Position - CENTER) end elseif busy == "pie" and r then
			local a = arms[char] local t = a and a.t and os.clock() - a.t carry(r, t)
			local pie = held[char]
			if not pie then
				pie = hall.FilmPie:Clone():GetChildren() held[char] = pie local hand = char.RightHand
				for _, q in pie do
					local at = PALM * CF(0, .12, -.25) * q:GetAttribute("Offset")
					if w then stick(w.one, q, 12, HALF * CF(0, -.10 * S, 0) * at, workspace) else glue(q, hand, CF(0, -hand.Size.Y / 2, 0) * at) end
				end
			end
			local gone = t and t > .16 and t < .45 and 1 or 0 for _, q in pie do q.LocalTransparencyModifier = gone end
		elseif not busy and r then
			drop(char)
		end
	end
	for char in rigs do if not char.Parent then drop(char) end end
	if film and double and double.r and not reeling and beat() < FILMHALL then
		local C = bones(reader("cut", frame(beat())), 3) puppet(double.r, C, Vector3.zero)
		double.c.PrimaryPart.CFrame = CF(C[1].X, -double.r.rest + REST.AL.Y * S, C[1].Z) * HALF
	end
end)
local scene
Run:BindToRenderStep("INMU", Enum.RenderPriority.Camera.Value + 1, function(dt)
	local t = film and now() - film
	if t and t >= LAST then t = nil switch(false) veil.BackgroundTransparency = 0 fade(1, .8) end   -- MV の終わりの暗い所から、屋上へ戻る
	local g = gag and now() - gag.t if g and g > gag.last then g, t = nil, nil over() veil.BackgroundTransparency = 0 fade(1, .3) end
	if t then reels.stage(t, gag and gag.to) end reeling = t and (t < SONG[1] or t >= TAIL) if reeling then scene = nil reel(t) return end
	local b, leap = beat() local table9 = film and b >= FILMHALL
	if film then if scene ~= table9 then scene = table9 mood(table9 and "hall" or "roof") end
	else
		scene = nil local people, mine = {}, me.Character and me.Character.PrimaryPart and me.Character:GetPivot().Position or cam.Focus.Position
		for _, p in Players:GetPlayers() do if p.Character and p.Character.PrimaryPart then people[#people + 1] = p.Character:GetPivot().Position end end
		-- パイの場面のあいだは、食堂にいることにする。自分の立っている所の床も、出したままにする
		local z, to = reels.walk(dt, g and HALL * V(0, S, 0) or mine, people, g and mine or going and going.Position, b % 68) table9 = z[1] == "hall" or z[1] == "upstairs"
		local body = me.Character and me.Character:FindFirstChild("HumanoidRootPart") if body and body.Anchored and not g then body.Anchored = false end   -- MV から戻って、床が出たあと
		if z ~= zone then zone = z me.CameraMaxZoomDistance = z[3] refresh() end
		if to and not g then task.spawn(travel, to) end
		if g then b = 63.65 + (g - .8) * meta.BPM / 60 end   -- 当たる0.8秒前から
	end
	if table9 then dine(b, dt)
	elseif film or zone[2] == "roof" then
		local at, parts, places = film and reader("cut", frame(b)), {}, {} local open = (film and at or reader("cut", frame(b)))(561) / 1e5
		for i, one in crew do if film and i == 3 and double then hide(one) if double.one then star(CFrame.identity, bones(at, i)) sing(double.one, open) end else
			local B = film and bones(at, i) or roofBones(b, i, leap) fit(one, B, CFrame.identity, parts, places) sing(one, open)
			if not film then table.insert(reels.marks, { one, CFrame.identity, B, "roof" }) end
		end end
		move(parts, places)
	end
	if not film and not g then parade(b, leap) end
	if map.Visible and me.Character and me.Character.PrimaryPart then chart(me.Character:GetPivot()) end
	local mine = not film and splats[me.Character] if mine then mine.LocalTransparencyModifier = me.Character.Head.LocalTransparencyModifier end   -- 自分の目から見ているときは、自分の顔のカスタードを見せない
	for id, q in flying do
		local t = now() - q.t if t > 5 or gag then q.m:Destroy() flying[id] = nil else
			t = math.max(0, t) local v, p = q.v - Vector3.yAxis * GRAVITY * t, q.from + q.v * t - Vector3.yAxis * GRAVITY * t * t / 2 q.m:PivotTo(CFrame.lookAlong(p, v) * A(-PI / 2, t * 5, 0))
			if not q.dead then local m, where, wall = touch(q.at, p, q.rule) q.at, q.dead = p, wall if m then task.spawn(enter, id, q, m, where) end end
		end
	end
	if film or g then
		if film and double then splats[double.c].LocalTransparencyModifier = b > 63.65 and 0 or 1 end   -- パイが当たる所
		if g and not film then for m, p in splats do p.LocalTransparencyModifier = (m == gag.who and b > 63.65 or m ~= gag.who and m.Parent == diners) and 0 or 1 end end
		local cf, fov = camera(b) local size = cam.ViewportSize
		local near = focus(b, cf.Position)
		if double and double.r and near > 0 then   -- 顔の大写しは、自分の人形の頭の高さと大きさに合わせる
			local was, head = bones(reader("cut", frame(b)), 3)[3].Position, double.c.Head
			cf += (head.Position - was + (cf.Position - was) * (head.Size.Y / (.285 * S) - 1)) * near
		end
		cam.CameraType, cam.CFrame, cam.Focus, cam.FieldOfView = Enum.CameraType.Scriptable, cf, cf, math.deg(2 * math.atan(math.tan(math.rad(fov / 2)) * math.max(1, 16 / 9 / (size.X / size.Y))))
	end
end)

cam.FieldOfView = 60 focus() refresh()
if Run:IsStudio() then workspace:GetAttributeChangedSignal("At"):Connect(function() if film then film = now() - workspace:GetAttribute("At") end end) end   -- 確かめ: MV を At 秒から始める
task.delay(2.2, function() Tween:Create(title, TweenInfo.new(.6), { TextTransparency = 1 }):Play() Tween:Create(title.UIStroke, TweenInfo.new(.6), { Transparency = 1 }):Play() task.wait(.7) title:Destroy() end)
workspace:SetAttribute("Ready", os.clock())
