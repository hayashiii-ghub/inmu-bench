
-- ───── 秒から1コマを作る ─────
table.sort(CUTS, function(a, b) return a[1] < b[1] end)
local MV, lastMood = { lit = LIT }, nil
--- 場面を組んで、いっぺんに動かす。list は { 場面の関数, 場所の名前, 原点, 秒, その場面の始めからの秒, 歩くときの場所の名前 }。同じ人が2つの場面にいたら、あとの方に出る
local function compose(list)
	table.clear(parts) table.clear(places) was, seen = seen, {} wasUsed, used = used, {}
	for _, e in crowd do e.last, e.used = e.used, 0 end
	flash, mist, soak = 0, 0, 0
	for _, q in list do spotName, root, whose = q[2], q[3], q[6] q[1](q[4], q[5]) end
	for n in was do if not seen[n] then put1(who[n], AWAY) end end
	for n in wasUsed do if not used[n] then local l = props[n] for _, q in ipairs(l) do parts[#parts + 1], places[#places + 1] = q[1], l.stay and PLACE[n:match("^%w+")] * q[2] or AWAY end end end
	for _, e in crowd do for i = e.used + 1, e.last do local q = e.list[i] parts[#parts + 1], places[#places + 1] = q[1], AWAY if q.cream then q.cream[1]:Destroy() end end end
	move(parts, places)
end
local inside   -- パイの場面で、歩いている家と道の中を、そのまま使うか
function MV.frame(t)
	local c = CUTS[1] for _, q in CUTS do if t >= q[1] then c = q end end
	compose { { c[3], c[2], inside and WALK[c[2]] or PLACE[c[2]] or CF(), t, t - c[1] } }
	local m = c[4] or c[2] if m ~= lastMood and MOOD[m] then mood(m) lastMood = m end
end
local cam, dof, tone = workspace.CurrentCamera, Lighting:FindFirstChildOfClass("DepthOfFieldEffect"), Lighting:FindFirstChildOfClass("ColorCorrectionEffect")
--- 画角・ピント・明るさを合わせて、カメラの位置を返す。動画は16:9なので、画面が細いときは、横の広さが同じになるように縦の画角を広げる
function MV.lens()
	local size = cam.ViewportSize
	cam.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(fov / 2)) * math.max(1, 16 / 9 / (size.X / size.Y))))
	dof.FocusDistance, dof.InFocusRadius, dof.FarIntensity, dof.NearIntensity = lens[1], lens[3] or lens[1] * .5, lens[2], 0
	tone.Brightness = flash - mist return eye, lens.still
end
function MV.show(t) MV.frame(t) return MV.lens() end
--- 主役を f（自分の人形）にさせる。size は、人形の頭が役の頭の何倍か。冠を、その大きさにする
function MV.star(f, size)
	star = f local me = who.crown local k = (size or 1) / (me.size or 1) me.size = size or 1
	for _, q in me.hard do q[1].Size *= k q[3] = q[3].Rotation + q[3].Position * k end
end
-- 出し入れする物。要る所だけを出し、残りは ReplicatedStorage にしまって、スマホが描く量を減らす
-- Mv… と街・屋上など＝いつも使う部品、Fm…＝MV のときだけの部品（歩くために穴をあけた壁の、元の形）、Wk…＝歩くときだけの部品
local UNIT, STORE = {}, RS.InmuMv
for _, from in { INMU, STORE } do for _, f in from:GetChildren() do if f:IsA("Folder") and f.Name ~= "Spawn" then
	local kind, n = f.Name:match("^(%u%l)(%u.*)$") n = n or f.Name UNIT[n] = UNIT[n] or {} UNIT[n][kind or "Mv"] = f
end end end
--- need は、名前 → 出すかどうか。mode は "Fm"（MV）か "Wk"（歩くとき）。通りと家の中は、歩くときは別に組んである（WALK）
local function show(need, mode)
	for n, u in UNIT do for kind, f in u do
		local on = need[n] and (kind == mode or kind == "Mv" and not (mode == "Wk" and WALK[n:lower()])) local to = on and INMU or STORE if f.Parent ~= to then f.Parent = to end
	end end
end
--- MV の t 秒から3秒先（場面を to 秒で終えるなら、そこ）までに使う物だけを出しておく。屋上・街・食堂は、1回目のサビだけで使う
function MV.stage(t, to)
	if inside then return end
	local need = { Cast = true } if t > SONG[1] - 3 and t < 87.3 then for _, n in { "Roof", "Town", "Trees", "Crew", "Hall", "Folk" } do need[n] = true end end
	for k, q in CUTS do if q[1] < math.min(t + 3, to or 1e9) and (k == #CUTS or CUTS[k + 1][1] > t) then need[called(q[2]):sub(3)] = true end end
	need.Kit = need.House or need.Street show(need, "Fm")
end
--- 使っていない物を、全部しまう
function MV.clear()
	table.clear(parts) table.clear(places) for _, me in who do put1(me, AWAY) end for _, e in crowd do e.used, e.last = 0, 0 for _, q in e.list do parts[#parts + 1], places[#places + 1] = q[1], AWAY end end
	for n, l in props do for _, q in ipairs(l) do parts[#parts + 1], places[#places + 1] = q[1], l.stay and PLACE[n:match("^%w+")] * q[2] or AWAY end end move(parts, places) seen, used, lastMood = {}, {}, nil
end
