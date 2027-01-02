-- 体の形を、腰・背すじ・足・腕の数字から作る。計算と腕の形は INMU BENCH の dance.js と同じ。長さは m、角度は度。腕は左手ぶんで書き、右手は左右を返す
local D = PI / 180
local function eu(y, p, r) return A(0, y * D, 0) * A(p * D, 0, 0) * A(0, 0, r * D) end
local function lerp(a, b, k) return a + (b - a) * k end
local function ramp(t, a, b) return smooth((t - a) / (b - a)) end
local function ik(a, t, l1, l2, pole)
	local d, L = t - a, l1 + l2 local n = math.max(d.Magnitude, 1e-6) local dir = d / n
	if n > L - .012 then n = L - .012 * math.exp(-(n - L + .012) / .012) end n = math.max(n, math.abs(l1 - l2) + .05)
	local x = (l1 * l1 + n * n - l2 * l2) / (2 * n) local y = math.sqrt(math.max(0, l1 * l1 - x * x))
	local q = pole - dir * pole:Dot(dir) if q.Magnitude < 1e-4 then q = dir:Cross(Vector3.xAxis) end q = q.Unit
	return a + dir * x + q * y, a + dir * n, dir:Cross(q)
end
-- 肩から見た手首(3) ひじを張る向き(3) 指先の向き(3) 親指側の向き(3) 握り 親指の立て 指の開き
local ARM = {
	head = { -.030, .215, -.118, 1, -.60, .05, -1, -.02, -.14, -.12, -1, .1, .06, .15, -.25 },
	thumb = { -.05, .160, .515, .5, -.85, 0, -.08, .06, 1, 0, 1, 0, 1, 1, 0 },
	wide = { .44, .01, -.04, 0, -.45, -1.05, 1, -.1, .1, .1, 0, 1, .18, .2, .15 },
	fold = { 0, -.17, .14, .25, -.8, -.4, -.1, .75, .55, .8, .4, -.3, .85, .6, 0 },
	idle = { .05, -.44, .10, .1, 0, -.8, -.05, -1, .12, -.2, .1, 1, .42, .1, -.2 },
	low = { .05, -.33, .25, .35, -.2, -.9, .05, -.25, .95, .15, .75, .4, .55, .4, .05 },
	lap = { -.02, -.30, .27, .35, -.2, -.9, .05, -.1, .95, .15, .75, .4, .35, .7, .1 },
	fist = { .13, .10, .20, .7, -.9, -.1, -.05, 1, -.05, -.4, 0, -.9, 1, .2, 0 },      -- 顔の横でこぶし
	punch = { .05, .50, .08, 1, .1, .1, 0, 1, 0, -1, 0, .1, 1, .2, 0 },                -- こぶしを突き上げる
	sky = { .02, .50, .20, 1, .1, .1, 0, .93, .37, -1, 0, 0, .55, .1, 0 },             -- 空を指す
	aim = { -.10, .06, .53, .5, -.85, 0, -.1, .05, 1, -.2, 1, 0, .6, .1, 0 },          -- こちらを指す
	open = { .30, -.12, .32, .4, -.8, -.5, .6, .1, .8, .1, .8, -.5, .15, .2, .2 },     -- 手のひらを上へ、横に開く
	cup = { -.05, -.10, .34, .55, -.85, -.2, -.35, .12, .93, 0, 1, 0, .75, .7, 0 },    -- コップを持って前へ
	drink = { -.14, .16, .25, .8, -.7, .1, -.75, .45, .45, .1, .6, -.8, .75, .7, 0 },  -- 口へ運ぶ
	clapA = { -.10, -.10, .33, .6, -.8, -.2, -.25, .75, .6, 0, .6, -.75, .05, .1, .1 },
	clapB = { -.165, -.08, .33, .6, -.8, -.2, -.25, .75, .6, 0, .6, -.75, .05, .1, .1 },
	pray = { -.185, -.10, .26, .7, -.7, 0, -.15, .9, .4, 0, .4, -.9, .55, .5, 0 },
	guard = { -.06, -.02, .33, .6, -.8, -.1, -.35, .85, .4, -.3, 0, -.95, 1, .2, 0 },  -- 胸の前でこぶしを構える
	up = { .05, .46, .06, 1, 0, .3, 0, 1, 0, -.9, 0, .4, .1, .2, .1 },                 -- 両手を上げる
	carry = { -.02, -.20, .36, .5, -.8, -.4, -.2, .1, 1, .9, .4, 0, .3, .5, 0 },       -- 盆を持つ
	hip = { .06, -.25, .02, 1, 0, -.4, -.9, -.35, .3, 0, .6, .8, .3, .3, 0 },          -- 腰に手
	arch = { .40, -.02, .10, .2, -.7, -.7, .95, -.1, .3, 0, .3, .95, .3, .2, .1 },
}
local BASE = { f = { 0 }, H = { .3 }, p = { 0, .93, 0 }, r = { 0, 0, 0 }, c = { 0, 3, 0 }, h = { 0, 0, 0 }, L = { .1, 0, .01 }, R = { -.1, 0, -.01 }, Lt = { 14, 0 }, Rt = { 14, 0 }, k = { 8, 8 }, aL = ARM.idle, aR = ARM.idle, wL = { 0, 0, 0, 0 }, wR = { 0, 0, 0, 0 } }
local NAMES = {} for n in BASE do NAMES[#NAMES + 1] = n end table.sort(NAMES)
--- 2つの腕の形のあいだ
local function between(a, b, k) local o = {} for i = 1, 15 do o[i] = lerp(ARM[a][i], ARM[b][i], k) end return o end
--- 立ち姿 base（なければ、ただの立ち姿）に、変わる所を足す。a は両腕
local function stand(o, base)
	local s = {} base = base or BASE for _, n in NAMES do s[n] = table.clone(base[n]) end
	for n, v in o or {} do
		if type(v) == "string" then v = ARM[v] elseif type(v) == "number" then if n ~= "f" and n ~= "H" then continue end v = { v } end
		if n == "a" then s.aL, s.aR = table.clone(v), table.clone(v) elseif BASE[n] then s[n] = table.clone(v) end
	end
	return s
end
--- 数字の列 { {時刻, 数字…}, … } を、行き過ぎない3次の曲線でつなぐ関数にする
local function rail(ks)
	local n, C, M = #ks, #ks[1], {}
	for i = 1, n do M[i] = table.create(C, 0) for c = 2, C do
		local d0, d1 = i > 1 and (ks[i][c] - ks[i - 1][c]) / (ks[i][1] - ks[i - 1][1]), i < n and (ks[i + 1][c] - ks[i][c]) / (ks[i + 1][1] - ks[i][1])
		if d0 and d1 and d0 * d1 > 0 then local h0, h1 = ks[i][1] - ks[i - 1][1], ks[i + 1][1] - ks[i][1] M[i][c] = 3 * (h0 + h1) / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1) end
	end end
	return function(t)
		if n == 1 then return table.move(ks[1], 2, C, 1, {}) end
		t = clamp(t, ks[1][1], ks[n][1]) local i = 1 while i < n - 1 and ks[i + 1][1] <= t do i += 1 end
		local p, q, v = ks[i], ks[i + 1], table.create(C - 1) local h = q[1] - p[1] local u = (t - p[1]) / h local u2, u3 = u * u, u * u * u
		local a, m0, b, m1 = 2 * u3 - 3 * u2 + 1, (u3 - 2 * u2 + u) * h, 3 * u2 - 2 * u3, (u3 - u2) * h
		for c = 2, C do v[c - 1] = a * p[c] + m0 * M[i][c] + b * q[c] + m1 * M[i + 1][c] end
		return v
	end
end
--- 動きの列 { {時刻, 変わる所}, … } から、時刻 → 形 の関数を作る。書かない所は前の形を引き継ぐ
local function keys(ks, base)
	local rows, last = {}, base
	for i, k in ks do last = stand(k, last) rows[i] = { k[1] } for _, n in NAMES do for _, x in last[n] do table.insert(rows[i], x) end end end
	local f = rail(rows)
	return function(t) local v, s, c = f(t), {}, 0 for _, n in NAMES do s[n] = table.move(v, c + 1, c + #BASE[n], 1, {}) c += #BASE[n] end return s end
end
--- 形 s から、骨15本と手の形6つを出す（studs。立つ所が原点で、+z を向く）
local function rig2(s)
	local qF = A(0, s.f[1] * D, 0)
	local function at(v, y) local q = qF * V(v[1], 0, v[3]) return V(q.X, y or v[2], q.Z) end
	local qP = qF * eu(s.r[1], s.r[2], s.r[3]) local qC = qP * eu(s.c[1], s.c[2], s.c[3])
	local P, foot = at(s.p), { at(s.L, math.max(0, s.L[2]) + .09), at(s.R, math.max(0, s.R[2]) + .09) }
	for j, g in { 1, -1 } do   -- 床の足が届かないときは、腰を下げる
		if (j == 1 and s.L or s.R)[2] < .02 then local o = qP * V(g * .095, 0, 0) local d = foot[j] - P - o local r = .854 ^ 2 - d.X ^ 2 - d.Z ^ 2 if r > 0 then P = V(P.X, math.min(P.Y, foot[j].Y + math.sqrt(r) - o.Y), P.Z) end end
	end
	local C = P + qP * V(0, .2, 0) + qC * V(0, .273, 0)
	local qH = (qF * eu(s.h[1], s.h[2], s.h[3])):Lerp(qC * eu(s.h[1], s.h[2], s.h[3]), s.H[1])
	local HC = C + qC * V(0, .045, -.012) + qC:Lerp(qH, .5) * V(0, .085, .012) + qH * V(0, .115, .012)
	local B = { CF(P * S) * qP, CF(C * S) * qC, CF(HC * S) * qH }
	local function bone(a, b, side) local y = (a - b).Unit local x = (side - y * side:Dot(y)).Unit return CFrame.fromMatrix(a * S, x, y, x:Cross(y)) end
	for j, g in { 1, -1 } do
		local v, w = j == 1 and s.aL or s.aR, j == 1 and s.wL or s.wR
		local t = V(v[1] * g, v[2], v[3]) if w[4] > 0 then t = t:Lerp(qC:Inverse() * (V(w[1], w[2], w[3]) - C) - V(g * .19, 0, 0), w[4]) end
		local lift, out = smooth(t.Y / .45), smooth((t.Z - .15) / .4)
		local So = C + qC * V(g * (.245 - lift * .022 - out * .01), .021 + lift * .062 + out * .022, out * .035)
		local hand = t + V(g * .19, 0, 0) local To = C + qC * (hand + V(g * .055 * smooth(g * hand.X / .24), 0, 0))
		-- 頭のうしろで組む手は、箱の頭の奥行きぶん、うしろへ下げる
		local q = qH:Inverse() * (To - HC) local behind = smooth(-q.Z / .06) * (1 - smooth((math.abs(q.X) - .2) / .1)) * (1 - smooth((math.abs(q.Y) - .12) / .08)) To += qH * V(0, 0, -.095 * behind)
		local E, W, n = ik(So, To, .29, .27, qC * V(v[4] * g, v[5], v[6]))
		local F, U = (qC * V(v[7] * g, v[8], v[9])).Unit, qC * V(v[10] * g, v[11], v[12]) U = (U - F * U:Dot(F)).Unit
		local J = P + qP * V(g * .095, 0, 0) local sp, tt = s.k[j] * D, j == 1 and s.Lt or s.Rt
		local K, Ak, m = ik(J, foot[j], .425, .435, qP * V(g * sin(sp), 0, cos(sp)))
		local flat, up = qF * A(0, g * tt[1] * D, 0) * A(-tt[2] * D, 0, 0), (K - Ak).Unit local fw = qP * V(g * .12, 0, 1) fw = (fw - up * fw:Dot(up)).Unit
		local air = CFrame.fromMatrix(Vector3.zero, up:Cross(fw), up, fw) * A((14 - tt[2] * .4) * D, 0, 0)
		local o = j == 1 and 3 or 9
		B[o + 1], B[o + 2], B[o + 3] = bone(So, E, n), bone(E, W, n), CFrame.fromMatrix(W * S, U:Cross(F), -F, U)
		B[o + 4], B[o + 5], B[o + 6] = bone(J, K, -m), bone(K, Ak, -m), CF(Ak * S) * flat:Lerp(air, smooth((Ak.Y - .21) / .22))
		B[13 + j * 3], B[14 + j * 3], B[15 + j * 3] = v[13], v[14], v[15]
	end
	return B
end
--- 歩き。ph は歩いた回り数（2歩で1）、step は1歩の長さ。腕も振る（arms=false なら振らない）
local function walk(s, ph, step, arms)
	for j, n in { "L", "R" } do
		local u = (ph + (j - 1) * .5) % 1 local g = j == 1 and 1 or -1
		local z, y = 0, 0 if u < .5 then z = step * (.5 - u * 2) else local k = u * 2 - 1 z, y = step * (smooth(k) - .5), sin(k * PI) * .10 end
		s[n] = { g * .07, y, z } s[n .. "t"] = { 6, u < .5 and (u < .1 and 14 or 0) or -10 }
		if arms ~= false then local a = j == 1 and s.aL or s.aR a[3] += -z / step * .34 a[2] += math.abs(z / step) * .06 end
	end
	s.p[2] = .918 + .016 * math.abs(sin(ph * 2 * PI)) s.p[1] += .015 * cos(ph * 2 * PI) s.r[1] += 5 * cos(ph * 2 * PI) s.c[1] -= 8 * cos(ph * 2 * PI)
	return s
end
--- くり返す動きは、1周を先に n 等分して作っておき、大勢で使いまわす
local function loop(n, f) local L = {} return function(u) local k = floor((u % 1) * n) local B = L[k] if not B then B = rig2(f(k / n)) L[k] = B end return B end end
