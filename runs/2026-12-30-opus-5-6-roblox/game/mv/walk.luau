-- ───── 歩くとき。近くの場所だけを出し、扉を開け、場所ごとの光に変える ─────
;(function()   -- 変数は1つの関数に200個までなので、ここで分ける
	-- 名前、光、カメラを離せる長さ（studs）、範囲（lot の m）。上から見て、最初に入っている所にする
	local ZONES = {
		{ "hall", "play", 11, -18.6, 5.0, -14.6, -5.2, 10.3, -1.1 }, { "roof", "roof", 40, -60, 10.4, -60, 60, 99, 60 }, { "upstairs", "roof", 12, -5.2, 5.0, -12, 2.7, 10.4, -3.6 },
		{ "living", "roof", 10, -18.2, 2.1, -14.9, -11.6, 5.0, -3.0 }, { "entry", "roof", 12, -11.6, 2.1, -11.8, 2.45, 5.0, -3.8 }, { "garage", "roof", 9, -13.6, -.5, -7.3, -7.2, 2.1, -.9 }, { "steps", "roof", 10, -14.1, -2.6, -14, -5.1, 5.0, -5.9 }, { "street", "roof", 40, -99, -2.6, -99, 99, 99, 99 },
		{ "cellar", "cellar", 10, -14.1, -5, -14, -1.9, 0, 2.25 }, { "toko", "toko", 10, -.5, -5, -4.8, 9.95, -1, 2.25 }, { "lobby", "tunnel", 12, -11.3, -5, 2.25, 10.2, -1, 6.7 }, { "cave", "cave", 12, -3, -15, -8.2, 19.9, -5, 4 },
		{ "throne", "throne", 22, 3, -15, -28.7, 19.9, 0, -8.8 }, { "chapel", "chapel", 18, 0, -15, -48.4, 19.9, 0, -28.9 }, { "dark", "dark", 20, 25.7, -15, -28.7, 53, 0, 2 }, { "room", "club", 11, 25.7, -15, -38, 35.2, 0, -28.8 }, { "gate", "toko", 12, 25.7, -15, -47.7, 34.2, 0, -38 }, { "nave", "nave", 22, 15, -15, -88, 31, 2, -48.3 },
		{ "tunnel", "tunnel", 12, -99, -20, -99, 58, -2.6, 99 },
	}
	local FAR = { shibuya = 90, bank = 62, jeru = 15, lane = 42 }   -- 扉の向こうの、離れた場所と、まん中から左右の端まで（m）
	local OUT = {} for n in FAR do OUT[n] = { n, n, 40, far = true } end   -- 毎回作ると、画面のボタンが毎コマ描き直される
	local function zoneAt(p)
		for n, wide in FAR do local q = PLACE[n]:PointToObjectSpace(p) / S if math.abs(q.X) < wide and math.abs(q.Z) < 125 and math.abs(q.Y) < 40 then return OUT[n] end end
		local q = p / S - LOT for _, z in ZONES do if q.X > z[4] and q.Y > z[5] and q.Z > z[6] and q.X < z[7] and q.Y < z[8] and q.Z < z[9] then return z end end
		return ZONES[8]
	end
	-- 地下の部屋を囲む箱
	local AREA, UP = {}, { "Street", "House", "Town", "Trees", "Roof", "Crew", "Hall", "Folk" }
	for _, n in { "Cellar", "Toko", "Cave", "Tunnel", "Throne", "Chapel", "Dark", "Room", "Nave" } do
		local lo, hi = Vector3.one * 1e6, Vector3.one * -1e6 for kind, f in UNIT[n] do if kind ~= "Fm" then for _, p in f:GetChildren() do if p:IsA("BasePart") then lo, hi = lo:Min(p.Position - p.Size / 2), hi:Max(p.Position + p.Size / 2) end end end end AREA[n] = { lo, hi }
	end
	local shown = {}
	--- p（studs）に立つ人に見える物を need に足す。境目で出たり消えたりしないように、出ている物は少し遠くまで残す
	local function want(p, need)
		local z = zoneAt(p) need.Cast = true if z.far then need[called(z[1]):sub(3)] = true return z end
		local y = p.Y / S - LOT.Y need.Tei = true
		if y > (shown.Street and -3.2 or -2.4) then for _, n in UP do need[n] = true end need.Kit = true end
		if y < (shown.Cellar and -.4 or -1.2) then for n, a in AREA do if (p - p:Max(a[1]):Min(a[2])).Magnitude < (shown[n] and 13 or 9) * S then need[n] = true end end end
		return z
	end

	-- ───── 部屋ごとの生の場面。MV のカットの関数に、くり返す時刻を渡して動かす ─────
	local kit = Instance.new("Folder") kit.Name, kit.Parent, UNIT.Kit = "MvKit", STORE, { Mv = kit }   -- お茶やカレーの道具と車は、歩くときの家と道（WkHouse・WkStreet）でも使う
	for _, u in { UNIT.House, UNIT.Street } do for _, m in u.Mv:GetChildren() do if m:GetAttribute("Prop") and not ({ door = 1, outside = 1, frontdoor = 1 })[m.Name] then m.Parent = kit end end end
	local clock, hereAt, firm = 0, V(), false   -- firm は、道をあけない人だかり（壁ぎわに並ぶ人）を置いているあいだ
	local function run(a) return function() return a + clock end end   -- そのまま進む
	local function swing(a, b, sec) return function() local u = clock / sec % 2 return lerp(a, b, u < 1 and u or 2 - u) end end   -- 行って戻る。片道 sec 秒
	local function bars(a, n) return function() return a + clock % (n / BPS) end end   -- n 拍ごとにくり返す
	local function song(k) return function(b) return SONG[k] + b / BPS end end   -- サビの踊り。流れている曲の拍に合わせる
	local function shot(from) for _, c in CUTS do if math.abs(c[1] - from) < .01 then return c[3] end end error("カットが無い " .. from) end
	local POST = {} for k = 0, 23 do local g = k % 2 * 2 - 1 POST[k + 1] = { "guard", g * 1.72, -10.8 - (k // 2) * .84, -g * 84, IDLE, .25, k * .37 } end
	local street, arrest = shot(147.29), shot(235.17)
	--- cf に立つ人が、遊ぶ人のほうへ顔を向ける角度
	local function gaze(cf) local q = (root * cf):PointToObjectSpace(hereAt) return clamp(math.atan2(q.X, q.Z) / D, -55, 55) end
	-- 場所 = { 関数, 時刻, 始めからの秒（無ければ時刻から）, 原点, MV の場所の名前 }
	local LIVE = {
		street = { shot(229.13), bars(230.45, 4), nil, WALK.street, "street" }, entry = { shot(27.67), swing(29.95, 35.0, 5.05), nil, WALK.house, "house" }, living = { shot(42.7), swing(44.5, 46.5, 2.6), nil, WALK.house * CF(-2.4 * S, 0, 0), "house" },
		cellar = { shot(174.46), run(179.4), nil, PLACE.cellar, "cellar" }, toko = { shot(152.83), run(153), 0, PLACE.toko * CF(0, 0, 1.25 * S), "toko" }, cave = { shot(183.71), run(183.8), 0, PLACE.cave, "cave" },
		throne = { shot(162.96), run(165), nil, PLACE.throne, "throne" }, chapel = { shot(94.54), swing(95.4, 97.2, 4), nil, PLACE.chapel, "chapel" }, room = { shot(167.54), run(167.6), 0, PLACE.room, "room" },
		dark = { shot(197.42), song(3), 0, PLACE.dark, "dark" }, nave = { shot(100.0), run(101.2), 0, PLACE.nave * CF(0, 0, -6 * S), "nave" }, shibuya = { shot(121.96), song(2), 4, PLACE.shibuya, "shibuya" }, bank = { shot(144.83), run(145), 0, PLACE.bank, "bank" },
		tunnel = { function(t) firm = true gang(POST, t) firm = false act("shades", stop(1.25, 6.3, -100), stand { aL = "idle", aR = { -.02, .02, .30, .8, -.7, .1, -.75, .45, .45, .1, .6, -.8, .70, .5, 0 }, c = { 0, 4, 2 * sin(t) }, h = { 6 * sin(t * .7), -2, 0 }, p = { -.03, .92, 0 } }) end, run(0), 0, PLACE.tunnel, "tunnel" },
		-- 王は、通りを行ったり来たりする
		jeru = { function(t) street(t) local u = t * .09 % 2 local on = u < 1 king(stop(0, on and lerp(2.0, -5.2, u) or lerp(-5.2, 2.0, u - 1), on and 180 or 0), walk(stand { a = "idle", h = { 0, 4, 0 } }, t * .95, .30)) end, run(148), 0, PLACE.jeru, "jeru" },
		lane = { function(t) prop("patrol2", stop(.9, -8.2, 90)) root *= CF(-.5 * S, 0, -7.4 * S) spotName = "street" arrest(t, t - 235.17) end, swing(235.95, 236.75, 1.3), 0, PLACE.lane, "lane" },
		garage = { function(t) local cf = stop(-9.72, -2.3, 12) act("purple", cf, groove(stand { aL = "hip", aR = "low", r = { 0, 4, 0 }, h = { gaze(cf) * .8, 0, 0 } }, t, .5)) end, run(0), 0, lot(0, 0, 0), "street" },
		-- 仮面の4人が、行き先の扉の番をしている
		gate = { function(t) for k, q in { { 26.75, -46.95, 0 }, { 30.15, -46.95, 0 }, { 26.75, -38.75, 180 }, { 30.15, -38.75, 180 } } do local cf = stop(q[1], q[2], q[3]) act("mask" .. k, cf, stand { aL = "fold", aR = "fold", c = { 0, 2, 1.2 * sin(t + k) }, h = { gaze(cf), 0, 0 } }) end end, run(0), 0, lot(0, -14, 0), "jeru" },
	}
	-- パイを当てると流す場面 { 始め, 終わり }（MV の秒）。当てるたびに、次へ進む
	local SCENES, turn = {
		roof = { { 57.2, 62.35 }, { 62.4, 66.7 }, { 66.75, 72.3 }, { 76, 80.55 }, { 80.65, 84 } }, entry = { { 29.9, 36.3 }, { 36.3, 42.65 }, { 27.75, 31.4 } }, living = { { 43.4, 48.5 }, { 48.5, 51.8 }, { 51.8, 57.1 } },
		garage = { { 3.3, 8.6 }, { 8.6, 13 } }, street = { { 229.2, 235.15 }, { 235.2, 237.7 }, { 221.5, 226.8 }, { 226.85, 229.1 }, { 13, 18 } }, cellar = { { 174.5, 180.2 }, { 180.3, 183.65 } }, toko = { { 152.85, 155.9 }, { 160.05, 162.9 } },
		cave = { { 190.5, 192.5 }, { 160.75, 162.9 } }, tunnel = { { 180.3, 183.65 }, { 185.1, 190.45 } }, throne = { { 163, 167.5 } }, chapel = { { 94.6, 99.95 } }, dark = { { 197.5, 201.3 }, { 192.6, 197.4 }, { 203.1, 207.35 }, { 207.45, 211.9 }, { 212, 217.5 } },
		room = { { 167.6, 171.7 }, { 171.8, 174.4 }, { 87.4, 91.2 }, { 91.4, 94.5 }, { 100.05, 102.2 } }, nave = { { 102.3, 107.35 }, { 107.4, 111.95 }, { 112.05, 116.8 } }, gate = { { 157.75, 160 } },
		shibuya = { { 122, 125.7 }, { 125.75, 130.7 }, { 130.8, 134.6 }, { 134.65, 137.7 }, { 137.75, 140.7 }, { 140.75, 143.1 }, { 116.9, 121.1 } }, bank = { { 143.2, 147.25 } }, jeru = { { 147.35, 152.8 }, { 155.95, 160 } }, lane = { { 235.2, 242.1 } },
	}, {}
	--- 場所 n の次の場面。b は流れている曲の拍で、手拍子や踊りが曲に合うように、始まりを1拍より短くずらす
	function MV.scene(n, b)
		local list = SCENES[n] turn[n] = (turn[n] or 0) % #list + 1 local from, to = table.unpack(list[turn[n]])
		inside = n == "roof" or shown.Street ~= nil and (from < 57 or from > 217) return from + (b - (from - SONG[1]) * BPS) % 1 / BPS, to
	end
	MV.marks, MV.who, MV.cast = marks, who, CAST
	--- 当たった人 m の顔に、カスタードの形 p をつける
	function MV.cream(m, p)
		local one, q = m[1], { p, 3, CF(p:GetAttribute("Center") * S) } if one.pie then one.pie:Destroy() end one.pie, one.all, p.Parent = p, nil, CAST
		if one.hard then one.hard[#one.hard + 1] = q else one.cream = q end
		p.Destroying:Connect(function() if one.pie == p then one.pie = nil end one.all = nil if one.hard then table.remove(one.hard, table.find(one.hard, q)) elseif one.cream == q then one.cream = nil end end)
	end
	local BOX = { tunnel = { 19.5, -14, -48, 26, -10.6, 6.5 }, street = { -29, -.5, -.5, 24, 9, 10 } } for _, z in ZONES do BOX[z[1]] = BOX[z[1]] or { table.unpack(z, 4) } end
	-- 人は、近づいても動かない。体にはぶつかり、カメラと自分のあいだに入った人は、すけて見える。人だかりだけは、通れるように道をあける
	local FLOOR, close4, posts = V(1, 0, 1), {}, {}
	for k = 1, 12 do local p = Instance.new("Part") p.Name, p.Shape, p.Size, p.Anchored, p.Transparency, p.CanCollide, p.CanQuery, p.CanTouch, p.CFrame = "Post", Enum.PartType.Cylinder, V(3, .44, .44) * S, true, 1, false, false, false, AWAY p.CollisionGroup, p.Parent = "Fence", workspace posts[k] = p end
	local function part(cf, solo)
		local p = cf.Position if math.abs(p.Y - hereAt.Y) > 2.4 * S then return cf, 0 end
		local line = (workspace.CurrentCamera.CFrame.Position - hereAt) * FLOOR local d = (p - hereAt) * FLOOR if (solo or firm) and d.Magnitude < 2 * S then close4[#close4 + 1] = p end
		local k = math.clamp(d:Dot(line) / math.max(line:Dot(line), .01), 0, 1) d -= line * k local r = d.Magnitude
		if solo or firm then return cf, r < .5 * S and k > .02 and .75 or 0 end
		return r < 1.35 * S and cf + (r > .01 and d / r or Vector3.xAxis) * (.75 * S - r * .75 / 1.35) or cf, 0
	end
	local push, was = 0, V()   -- 人に当たったまま進めない時間。たまったら、少しのあいだ、すりぬけさせる（通路をふさぐ人の向こうへも行けるように）
	--- いる場所と、4m より近い場所の場面を動かす。大勢の人の数には限りがあるので、近い所から先に置く
	local on = {}
	local function live(p, b)
		local q, near4 = p / S - LOT, {}
		if zoneAt(p).far then near4 = { { 0, zoneAt(p)[1] } } else for n, x in BOX do if LIVE[n] then local d = (q - V(math.clamp(q.X, x[1], x[4]), math.clamp(q.Y, x[2], x[5]), math.clamp(q.Z, x[3], x[6]))).Magnitude if d < 4 then near4[#near4 + 1] = { d, n } end end end end
		table.sort(near4, function(x, y) if x[1] == y[1] then return x[2] < y[2] end return x[1] > y[1] end) table.clear(on)
		for k = #near4, math.max(1, #near4 - 2), -1 do local e = LIVE[near4[k][2]] local t = e[2](b) on[#on + 1] = { e[1], e[5], e[4], t, e[3] or t, near4[k][2] } end
		hereAt, clear = p, part table.clear(close4) table.clear(marks) compose(on) clear = nil
		for k, q in posts do   -- 人の所に急に出てしまったときは、はじき飛ばさないように、離れるまで当たりを付けない
			local at = close4[k] q.CFrame = at and CF(at.X, p.Y, at.Z) * A(0, 0, PI / 2) or AWAY local on2 = at ~= nil and push < .5 and ((at - p) * FLOOR).Magnitude > .42 * S if q.CanCollide ~= on2 then q.CanCollide = on2 end
		end
	end

	-- 光。日の向きは、明るさが0のあいだに変える
	local now, goalMood, left = {}, nil, 0
	local function each2(f) for class, props in goalMood do local o = class == "Lighting" and Lighting or Lighting:FindFirstChildOfClass(class) now[class] = now[class] or {} for k, v in props do f(o, now[class], k, v) end end end
	local function light(dt)
		if left <= 0 then return end left -= dt local k = left <= 0 and 1 or 1 - math.exp(-dt * 7)
		each2(function(o, at, name, v)
			local a = at[name] if a == nil then a = o[name] end
			if name == "Threshold" and goalMood ~= MOOD.roof then v = math.max(v, 2) end   -- 画質が低いと、影が消えて部屋が明るくなる。顔まで光がにじまないように
			if name == "ClockTime" or name == "GeographicLatitude" then if goalMood.Lighting.Brightness == 0 and k < 1 then return end at[name] = v
			elseif type(v) == "number" then at[name] = a + (v - a) * k else at[name] = a:Lerp(v, k) end
			o[name] = at[name]
		end)
	end

	-- 扉
	local doors = {} for _, m in UNIT.Tei.Wk:GetDescendants() do if m.Name == "Door" and m:IsA("Model") then
		local d = { hinge = m:GetAttribute("Hinge"), turn = math.rad(m:GetAttribute("Turn")), open = 0, was = 0, list = {}, wide = m:GetAttribute("Wide"), clear = false } d.at = (d.hinge * CF(m:GetAttribute("Wide") / 2, S, 0)).Position
		for _, p in m:GetDescendants() do if p:IsA("BasePart") then d.list[#d.list + 1] = { p, p:GetAttribute("Home") } end end doors[#doors + 1] = d
	end end
	local function doorsTurn(dt, people)
		local ps, cs, eye = {}, {}, workspace.CurrentCamera.CFrame.Position
		for _, d in doors do
			local near = false for _, p in people do local v = p - d.at if math.abs(v.Y) < 2.2 * S and (v * V(1, 0, 1)).Magnitude < 2.3 * S then near = true break end end
			d.open += ((near and 1 or 0) - d.open) * math.min(1, dt * 7) if math.abs((near and 1 or 0) - d.open) < .002 then d.open = near and 1 or 0 end
			local at = d.hinge * A(0, d.turn * d.open, 0) if d.open ~= d.was then d.was = d.open for _, q in d.list do ps[#ps + 1], cs[#cs + 1] = q[1], at * q[2] end end
			-- 開いた扉が、カメラのすぐ前や、カメラと自分のあいだに来たら、消して見通せるようにする
			local a, b = at:PointToObjectSpace(eye) / S, at:PointToObjectSpace(hereAt) / S local k = math.clamp(a.Z / (a.Z - b.Z + 1e-6), 0, 1) local x = lerp(a.X, b.X, k) local w = d.wide / S
			local block = d.open > .02 and math.abs(a.Y - 1.2) < 2.6 and (a.Z * b.Z < 0 and x > -.08 and x < w + .08 or math.abs(a.Z) < .3 and a.X > -.3 and a.X < w + .3)
			if block ~= d.clear then d.clear = block for _, q in d.list do q[1].LocalTransparencyModifier = block and 1 or 0 end end
		end
		if #ps > 0 then move(ps, cs) end
	end

	-- 緑の部屋の落とし戸。ふたの上に少し立っていると開いて、洞穴へ落ちる
	local trap, gap, stood = UNIT.Tei.Wk.Trap, 0, 0
	local function fall(dt, p)
		local q = PLACE.toko:PointToObjectSpace(p) / S local on = math.abs(q.X) < .93 and q.Z > -.86 and q.Z < .16 and q.Y > -.5 and q.Y < 1.6
		stood = on and stood + dt or math.max(0, stood - dt * .6) if on and stood > .35 then stood = 1.2 end local open = stood >= .5
		trap.CanCollide = not open gap += ((open and 1 or 0) - gap) * math.min(1, dt * (open and 14 or 5))
		local ps, cs = {}, {} for g, n in { [1] = "toko.flapR", [-1] = "toko.flapL" } do local at = PLACE.toko * CF(g * .94 * S, 0, 0) * A(0, 0, g * 1.45 * gap) * CF(-g * .94 * S, 0, 0) for _, l in ipairs(props[n]) do ps[#ps + 1], cs[#cs + 1] = l[1], at * l[2] end end move(ps, cs)
	end

	-- 渋谷の高架を走る電車。だれの画面でも同じ所を走るように、サーバーの時刻から置く
	local cars, at0 = {}, {} for _, p in UNIT.Shibuya.Wk.Deco.Train:GetChildren() do cars[#cars + 1], at0[#at0 + 1] = p, p.CFrame end
	local function train()
		local x, cs = workspace:GetServerTimeNow() % 26 * 14 - 100, {} for k, c in at0 do cs[k] = x < 132 and c + V(x * S, 0, 0) or AWAY end move(cars, cs)
	end

	-- 行き先の扉
	local pads = {} for _, u in UNIT do if u.Wk then for _, p in u.Wk:GetDescendants() do if p.Name == "Warp" then pads[#pads + 1] = p end end end end
	-- 画質が低いと影が消えて、下の階の明かりが食堂の床を通りぬける。食堂と屋上にいるあいだは消しておく
	local below = {} for _, u in { UNIT.Tei.Wk, UNIT.House.Wk } do for _, l in u:GetDescendants() do if l:IsA("Light") and l.Parent.Position.Y < HALL.Position.Y then below[#below + 1] = l end end end
	local zone, tick, first = nil, 9, true
	--- 毎コマ呼ぶ。p は自分の位置、people はほかの人もふくめた位置、to はこれから行く所。b は流れている曲の拍。いまいる場所の表と、触れた扉の行き先を返す
	function MV.walk(dt, p, people, to, b)
		tick += dt if tick > .12 or first then
			tick = 0 local need = {} if to then want(to, need) end local z = want(p, need) show(need, "Wk") shown = need
			if zone ~= z and (not zone or zone[1] ~= z[1]) then local jump = first or z.far or zone.far zone = z if goalMood ~= MOOD[z[2]] then goalMood, left = MOOD[z[2]], jump and 1e-3 or 1.1 end for _, l in below do l.Enabled = z[1] ~= "hall" and z[1] ~= "roof" end end first = false
		end
		local me = game:GetService("Players").LocalPlayer local h = me and me.Character and me.Character:FindFirstChildOfClass("Humanoid")
		local stuck = h and close4[1] and h.MoveDirection.Magnitude > .1 and ((p - was) * FLOOR).Magnitude < 4 * dt was = p
		push = stuck and push + dt or math.max(0, push - dt) if stuck and push > .45 then push = 1.5 end
		clock += dt live(p, b) light(dt) doorsTurn(dt, people) if shown.Toko then fall(dt, p) end if shown.Shibuya then train() end
		for _, w in pads do local q = w.CFrame:PointToObjectSpace(p) if math.abs(q.X) < w.Size.X / 2 + .6 and math.abs(q.Y) < w.Size.Y / 2 + 1 and math.abs(q.Z) < w.Size.Z / 2 + 1.2 then return zone, w:GetAttribute("To") end end
		return zone
	end
	--- MV から戻るとき。光も出す物も、次のコマで全部やり直す
	function MV.back() zone, goalMood, first, now, inside = nil, nil, true, {}, nil MV.clear() end
end)()
