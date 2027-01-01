-- 遊ぶ人の人形（R15）を、5人と同じ骨で踊らせる。人形は −z を向くので、骨の向きは上下軸まわりに半回転させて写す
local PART = { LowerTorso = { 1 }, UpperTorso = { 2, 1 }, Head = { 3, 2 }, LeftUpperArm = { 4, 2 }, LeftLowerArm = { 5, 4 }, LeftHand = { 6, 5 }, LeftUpperLeg = { 7, 1 }, LeftLowerLeg = { 8, 7 }, LeftFoot = { 9, 8 },
	RightUpperArm = { 10, 2 }, RightLowerArm = { 11, 10 }, RightHand = { 12, 11 }, RightUpperLeg = { 13, 1 }, RightLowerLeg = { 14, 13 }, RightFoot = { 15, 14 } }
local HALF, ORDER = A(0, PI, 0), {} for name, q in PART do ORDER[q[1]] = name end
--- 関節を集める。関節の種類は人形によって2通りある
local function rig(char)
	local r = { j = {} }
	for _, o in char:GetDescendants() do
		local child, c0, c1
		if o:IsA("Motor6D") then child, c0, c1 = o.Part1, o.C0, o.C1
		elseif o:IsA("AnimationConstraint") and o.Attachment0 and o.Attachment1 then child, c0, c1 = o.Attachment1.Parent, o.Attachment0.CFrame, o.Attachment1.CFrame end
		if child and PART[child.Name] and child.Parent == char then r.j[child.Name] = { o = o, c0 = c0, c1 = c1, size = child.Size } end
	end
	for name in PART do if not r.j[name] then return nil end end   -- R15 でない人形は踊れない
	local j = r.j local waist, u, l, f = j.LowerTorso, j.LeftUpperLeg, j.LeftLowerLeg, j.LeftFoot
	r.scale = (math.abs(l.c0.Y - u.c1.Y) + math.abs(f.c0.Y - l.c1.Y)) / ((REST.JL.Y - REST.AL.Y) * S)
	r.rest = waist.c0.Y - waist.c1.Y + u.c0.Y - u.c1.Y + l.c0.Y - l.c1.Y + f.c0.Y
	r.floor = r.rest - f.c1.Y - f.size.Y / 2
	return r
end
--- 腕 a（4 か 10）を曲げて、手首を to へ届かせる。ひじの出る側は、いまの形のまま
local function bend(r, P, Q, a, to)
	local s, e, w = P[2] + Q[2] * r.j[ORDER[a]].c0.Position, P[a] + Q[a] * r.j[ORDER[a + 1]].c0.Position, P[a + 1] + Q[a + 1] * r.j[ORDER[a + 2]].c0.Position
	local l, m, d = (e - s).Magnitude, (w - e).Magnitude, to - s local far = clamp(d.Magnitude, math.abs(l - m) + .01, l + m - .01) d = d.Unit
	local c, out = (l * l + far * far - m * m) / (2 * l * far), (e - s) - d * (e - s):Dot(d) local knee = s + d * l * c + out.Unit * l * math.sqrt(math.max(0, 1 - c * c))
	Q[a], Q[a + 1] = CFrame.fromRotationBetweenVectors(e - s, knee - s) * Q[a], CFrame.fromRotationBetweenVectors(w - e, s + d * far - knee) * Q[a + 1]
end
--- 骨 B の形にする。shift は、腰の横の動き。seat なら、床ではなく腰の位置を合わせる。grip は、手の行き先 { [4] = 左, [10] = 右 } を決める関数
local function puppet(r, B, shift, seat, grip)
	local Q, P = {}, {}
	local function follow(from, to) for k = from, to do local name = ORDER[k] local j, up = r.j[name], PART[name][2] P[k] = (up and P[up] + Q[up] * j.c0.Position or j.c0.Position) - Q[k] * j.c1.Position end end
	for k = 1, 15 do Q[k] = HALF * B[k].Rotation * HALF end follow(1, 15)
	-- 人形は頭が大きく腕が短いので、同じ向きに曲げると手や前腕が頭に入る。入るぶんだけ、肩から腕ごと外へ回す
	for a = 4, 10, 6 do
		for k = a + 1, a + 2 do
			local shoulder = P[2] + Q[2] * r.j[ORDER[a]].c0.Position
			local to, head, room = P[k] - shoulder, P[3] - shoulder, (r.j.Head.size.X * 1.6 + r.j[ORDER[k]].size.X) / 2   -- 1.6 は髪の厚みのぶん
			local want = math.acos(clamp((to:Dot(to) + head:Dot(head) - room * room) / (2 * to.Magnitude * head.Magnitude), -1, 1)) - head:Angle(to)
			if want > 0 then local turn = CFrame.fromAxisAngle(head:Cross(to).Unit, want) for i = a, a + 2 do Q[i] = turn * Q[i] end follow(a, a + 2) end
		end
	end
	local lift = Vector3.zero
	if not seat then
		-- 体つきが違っても床から離れないよう、床に近いほうの足首か手に合わせて、腰の高さを決める。手が低いのは、最後の片手で逆立ちする所だけ
		local function low(k) local q, z = Q[k], r.j[ORDER[k]].size return P[k].Y - (math.abs(q.XVector.Y) * z.X + math.abs(q.YVector.Y) * z.Y + math.abs(q.ZVector.Y) * z.Z) / 2 end
		local need, sum, ends = 0, 0, {}
		for _, k in { 9, 15 } do local h = B[k].Y - REST.AL.Y * S ends[k] = { h, r.rest + h * r.scale - (P[k - 1] + Q[k - 1] * r.j[ORDER[k]].c0.Position).Y } end
		for _, k in { 6, 12 } do local h = B[k].Y - .07 * S ends[k] = { h, r.floor + h * r.scale - low(k) } end
		local near = math.min(ends[9][1], ends[15][1], ends[6][1], ends[12][1])
		for _, e in ends do local w = math.exp((near - e[1]) / (.05 * S)) need, sum = need + w * e[2], sum + w end
		need /= sum for _, k in { 2, 3, 5, 6, 11, 12 } do need = math.max(need, r.floor - low(k)) end
		lift = V(-shift.X * r.scale, need, -shift.Z * r.scale)
	end
	if grip then for a, to in grip(P, Q, lift) do bend(r, P, Q, a, to) follow(a, a + 2) end end
	for name, q in PART do local j, up = r.j[name], q[2] j.o.Transform = j.c0.Rotation:Inverse() * (up and Q[up]:Inverse() or CF(lift)) * Q[q[1]] * j.c1.Rotation end
	return P, Q, lift
end
--- 足の裏の、いちばん低い所
local function sole(B) local y = 1e9 for _, k in { 9, 15 } do y = math.min(y, (B[k] * V(0, -.09 * S, .2 * S)).Y, (B[k] * V(0, -.09 * S, -.07 * S)).Y) end return y end
--- 足の振りを k 倍に小さくして、長いすそから出ないようにする。足の裏の高さは変えない
local function hem(B, k)
	B = table.clone(B) local was, turn = sole(B), B[1].Rotation
	for _, i in { 7, 13 } do for j = i, i + 2 do B[j] = (j == i and CF(B[j].Position) or CF(B[j - 1] * ((REST[BONE[j]] - REST[BONE[j - 1]]) * S))) * turn:Lerp(B[j].Rotation, k) end end
	local up = V(0, was - sole(B), 0) for j = 1, 15 do B[j] += up end return B
end
--- 人形のいまの形を、5人と同じ骨の並びに移す（W に立つ人から見た studs）。足の裏は、低いほうの高さを人形とそろえる。puppet の逆
local function pose(char, W)
	local B, low = table.create(21, 0), 1e9
	for k = 1, 15 do
		local p, j = char:FindFirstChild(ORDER[k]), PART[ORDER[k]][2] if not p then return end
		local at, z = W:ToObjectSpace(p.CFrame), p.Size / 2 local q = at.Rotation * HALF
		B[k] = k == 1 and CF(at.Position) * q or k == 2 and CF(B[1] * V(0, .2 * S, 0)) * q * CF(0, .273 * S, 0)
			or k == 3 and CF((CF(B[2] * V(0, .045 * S, -.012 * S)) * B[2].Rotation:Lerp(q, .5) * CF(0, .085 * S, .012 * S)).Position) * q * CF(0, .115 * S, .012 * S)
			or CF(B[j] * ((REST[BONE[k]] - REST[BONE[j]]) * S)) * q
		if k == 9 or k == 15 then low = math.min(low, at.Y - math.abs(at.XVector.Y) * z.X - math.abs(at.YVector.Y) * z.Y - math.abs(at.ZVector.Y) * z.Z) end
	end
	local up = V(0, low - sole(B), 0) for k = 1, 15 do B[k] += up end return B
end
--- パイを持つ腕と、投げる腕。t は投げてからの秒（投げていなければ nil）
local function carry(r, t)
	local up, fore = .55, 1.25   -- 上腕と前腕を前へ曲げる角度
	if t and t < .5 then
		local a, b = smooth(t / .1), smooth((t - .1) / .1) local c = smooth((t - .28) / .22)
		up, fore = up + (2.5 - up) * a, fore + (1.1 - fore) * a up, fore = up + (1.25 - up) * b, fore + (.1 - fore) * b up, fore = up + (.55 - up) * c, fore + (1.25 - fore) * c
	end
	for name, turn in { RightUpperArm = A(up, 0, 0), RightLowerArm = A(fore, 0, 0), RightHand = CFrame.identity } do local j = r.j[name] j.o.Transform = j.c0.Rotation:Inverse() * turn * j.c1.Rotation end
end
local PALM = A(.55 + 1.25, 0, 0):Inverse()   -- 持っているとき、皿が水平になる向き
