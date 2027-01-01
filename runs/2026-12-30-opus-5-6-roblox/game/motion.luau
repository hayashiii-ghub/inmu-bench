-- 動きの数字を戻し、拍 b の形にする。向きと位置は INMU BENCH の骨格のコードが出した値そのもの
local meta, hallMeta = Http:JSONDecode(data.meta.Value), Http:JSONDecode(data.hallmeta.Value)
local LAP, DANCE, FILMHALL = 68, 60, hallMeta.from   -- 曲の1周、踊りの長さ、動画が食堂へ切り替わる所（拍）
local HALL = CF(V(0, -5.8, .5) * S)   -- 屋上のすぐ下の階
local isCut = {} for _, f in meta.cuts do isCut[f] = true end
local function frame(b) return b * 60 / meta.BPM * meta.FPS end
local tracks = {}
local function track(name)
	if tracks[name] then return tracks[name] end
	local m, text, i = name == "hall" and hallMeta or meta, "", 0
	while data:FindFirstChild(name .. i) do text ..= data[name .. i].Value i += 1 end
	local raw = Enc:DecompressBuffer(Enc:Base64Decode(buffer.fromstring((text:gsub("%s", "")))), Enum.CompressionAlgorithm.Zstd)
	local n, F = m.C * m.N, m.N
	local out = buffer.create(n * 2)
	for c = 0, m.C - 1 do
		local p, d = 0, 0
		for f = 0, F - 1 do
			local o = c * F + f
			d = (d + buffer.readu8(raw, o) + buffer.readu8(raw, n + o) * 256) % 65536
			p = (p + d) % 65536
			buffer.writeu16(out, (f * m.C + c) * 2, p)
		end
	end
	tracks[name] = { b = out, C = m.C, N = m.N }
	return tracks[name]
end
--- コマ f（小数）の値を読む関数
local function reader(name, f)
	local t = track(name) local f0 = clamp(floor(f), 0, t.N - 1) local f1, k = math.min(f0 + 1, t.N - 1), clamp(f - f0, 0, 1)
	if name == "cut" and isCut[f1] then k = 0 end
	local b, o0, o1 = t.b, f0 * t.C * 2, f1 * t.C * 2
	return function(c) local a = buffer.readi16(b, o0 + c * 2) return a + (buffer.readi16(b, o1 + c * 2) - a) * k end
end
local function seven(at, o) return CF(at(o) / 4000 * S, at(o + 1) / 4000 * S, at(o + 2) / 4000 * S, at(o + 3), at(o + 4), at(o + 5), at(o + 6)) end
--- i 人目の骨15本と、手の形6つ
local function bones(at, i)
	local base, B = (i - 1) * 111, table.create(21)
	for k = 0, 14 do B[k + 1] = seven(at, base + k * 7) end
	for k = 0, 5 do B[16 + k] = at(base + 105 + k) / 1000 end
	return B
end
local function mix(X, Y, t)
	if t <= 0 then return X elseif t >= 1 then return Y end
	local Z = table.create(21) for k = 1, 15 do Z[k] = X[k]:Lerp(Y[k], t) end for k = 16, 21 do Z[k] = X[k] + (Y[k] - X[k]) * t end
	return Z
end
--- 屋上の踊り。踊りは60拍で終わるので、最後の8拍をもう一度踊って、曲の頭へなめらかにつなぐ。leap は、踊りの途中へ飛んでからの拍。飛ぶのは68拍目からなので、前の形はいつも踊りの終わり
local function roofBones(b, i, leap)
	local again = b >= DANCE local at = reader("free", frame(again and b - 8 or b)) local s = math.min(leap or b, again and b - DANCE or b)
	local B = bones(at, i)
	return s < .8 and mix(bones(reader("free", meta.N - 1), i), B, smooth(s / .8)) or B
end
--- 部品と骨を、毎回探さなくて済むように並べておく
local function gather(folder, n)
	local list = {}
	for i = 1, n do
		local f, me = folder[tostring(i)], { soft = {}, hard = {}, mouth = {}, face = {} }
		for _, p in f:GetChildren() do if p.Name ~= "Hit" then
			local side = p.Name:sub(-1) == "L" and 0 or 1
			if p:GetAttribute("Bone") then me.hard[#me.hard + 1] = { p, table.find(BONE, p:GetAttribute("Bone")), p:GetAttribute("Offset"), p.Name:match("^(%a+)[LR]$"), side }
			else
				local c, bones = p:GetAttribute("Center") * S, {}
				for _, b in p:GetChildren() do if b:IsA("Bone") then bones[#bones + 1] = { b, table.find(BONE, b.Name), (CF(c):Inverse() * CF(REST[b.Name] * S)):Inverse() } end end
				me.soft[#me.soft + 1] = { p, c - REST.P * S, bones }
			end
			local m = p:GetAttribute("Mouth") if m then me.mouth[m] = p end
			local m = p:GetAttribute("Face") if m then me.face[m] = p:FindFirstChildOfClass("Decal") end
		end end
		list[i] = me
	end
	return list
end
local FINGER = { Near = true, Tip = true, Thumb = true }
--- 1人の部品の行き先を parts と places に足す
local function fit(me, B, root, parts, places)
	for _, q in me.soft do
		local cf = CF(B[1].Position + q[2]) local inv = cf:Inverse() parts[#parts + 1], places[#places + 1] = q[1], root * cf
		for _, r in q[3] do r[1].Transform = r[3] * inv * B[r[2]] end
	end
	for _, q in me.hard do
		local offset, hand = q[3], q[4]
		if FINGER[hand] then
			local g, curl, thumb = q[5] == 0 and 1 or -1, clamp(B[16 + q[5] * 3], 0, 1), clamp(B[17 + q[5] * 3], 0, 1)
			if hand == "Thumb" then offset = CF(-g * .006 * S, -.028 * S, .034 * S) * A(-(.45 + 1.05 * thumb), 0, 0) * CF(0, -.036 * S, 0)
			else
				offset = CF(0, -.092 * S, 0) * A(0, 0, -g * curl * 1.55) * CF(0, -.026 * S, 0)
				if hand == "Tip" then offset *= CF(0, -.026 * S, 0) * A(0, 0, -g * curl * 1.5) * CF(0, -.022 * S, 0) end
			end
		end
		parts[#parts + 1], places[#places + 1] = q[1], root * B[q[2]] * offset
	end
end
local function move(parts, places) workspace:BulkMoveTo(parts, places, Enum.BulkMoveMode.FireCFrameChanged) end
local function sing(me, open) local want = open > .010 and "wide" or open > .0035 and "half" or "shut" for k, p in me.mouth do p.Decal.Transparency = k == want and 0 or 1 end end
--- 顔を want にする。want は、口（shut・half・wide）か、表情（laugh・shout・grit など）。無ければ、ふだんの顔
local function express(me, want)
	local look = me.face[want or ""] and want or "calm" if me.face.calm then for k, d in me.face do d.Transparency = k == look and 0 or .99 end end
	for k, p in me.mouth do p.Decal.Transparency = look == "calm" and k == (want or "shut") and 0 or 1 end
end

--- 動画と同じカメラ。位置と縦の画角を返す
local function camera(b)
	if b >= FILMHALL then local at = reader("hall", frame(b) + hallMeta.zero - hallMeta.first) return HALL * CF(0, 1.205 * S, at(1013) / 4000 * S) * A(math.rad(at(1014) / 100), 0, 0), 34.64 end
	local at = reader("cut", frame(b)) return CF(V(at(555), at(556), at(557)) / 4000 * S) * A(0, math.rad(at(558) / 100), 0) * A(math.rad(at(559) / 100), 0, 0), at(560) / 100
end
--- ピント。大写しは、写す人の頭に合わせて、うしろを大きくぼかす。センターの大写しの度合いを返す
local AIM = { 3, 3, 2, 4, 3, 3, 3, 3, 3, 3, 3, 3 }
local function focus(b, eye)
	local lens = Lighting:FindFirstChildOfClass("DepthOfFieldEffect")
	if not eye then lens.FocusDistance, lens.InFocusRadius, lens.FarIntensity = 16, 26, .22 return 0 end
	if b >= FILMHALL then lens.FocusDistance, lens.InFocusRadius, lens.FarIntensity = 13, 12, .12 return 0 end
	local f, k = floor(frame(b)), 1
	for i, c in meta.cuts do if f >= c then k = i + 1 end end
	local at, o = reader("cut", frame(b)), (AIM[k] - 1) * 111 + 14
	local d = (V(at(o), at(o + 1), at(o + 2)) / 4000 * S - eye).Magnitude
	local near = 1 - smooth((d - 7) / 5)
	lens.FocusDistance, lens.InFocusRadius, lens.FarIntensity = d, d * (.9 - .45 * near) + 4 * (1 - near), .22 + .35 * near
	return AIM[k] == 3 and near or 0
end
