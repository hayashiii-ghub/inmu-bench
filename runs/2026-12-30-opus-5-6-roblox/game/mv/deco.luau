-- 歩くときだけの飾りと、階段の見えない坂。Wk… の中の Deco に入れるので、MV には写らない。何度でも作り直せる
local INMU = workspace.INMU
--- 飾りの入れ物を作り直す。place が無ければ、歩ける家の座標（lot）で置く
local function deco(unit, place)
	local f = INMU:FindFirstChild("Wk" .. unit) if not f then f = Instance.new("Folder") f.Name, f.Parent = "Wk" .. unit, INMU end
	local old = f:FindFirstChild("Deco") if old then old:Destroy() end
	home = Instance.new("Model") home.Name, home.Parent = "Deco", f here = typeof(place) == "CFrame" and place or place and PLACE[place] or lot(0, 0, 0)
end

-- ───── 飾りの部品。at は床の上の置き場所（m）で、+z が表 ─────
-- 遊ぶ人の体が届く大きい物だけ当たりを付ける（SOLID）。小物や届かない物は当たりなしにして、カメラが跳ねないようにする
local JP, SOLID, SHINE = Font.fromName("NotoSansJP", Enum.FontWeight.Bold), { CanTouch = false }, { Reflectance = .10, CastShadow = false, CanCollide = false, CanQuery = false, CanTouch = false }
local BULK = { Transparency = 1, CastShadow = false, CanTouch = false }   -- 細かい部品でできた大きい物に入れる、見えない当たり（すけた部品は、カメラをさえぎらない）
local GOODS = { "d8483e", "f0c040", "3f7fc0", "4f9a58", "f2f0ea", "e88a3a", "8a5fb0" }
local function loc(x, z, yaw, y) return CF(x, y or 0, z) * A(0, math.rad(yaw or 0), 0) end
--- at から見た (x, y, z) にまん中が来る箱と、a から b への丸い棒
local function bit(at, x, y, z, w, h, d, mat, color, extra) return box(V(w, h, d), at * CF(x, y, z), mat, hex(color), extra or FLAT) end
local function bar(at, a, b, r, mat, color, extra) return pole(at * a, at * b, r, mat, color, extra or FLAT) end
--- 字の看板。at は板のまん中。縦長なら縦書き。both なら裏にも書く。字は100ドットまでしか大きくならないので、板の細かさのほうを合わせる
local function sign(at, w, h, text, back, ink, both, extra)
	local p, n, tall = box(V(w, h, .1), at, M.SmoothPlastic, hex(back), extra or FLAT), utf8.len(text), h > w * 1.2
	if tall then local q = {} for _, c in utf8.codes(text) do q[#q + 1] = c == 0x30FC and "｜" or utf8.char(c) end text = table.concat(q, "\n") end
	for _, face in both and { Enum.NormalId.Back, Enum.NormalId.Front } or { Enum.NormalId.Back } do
		local t = label(p, face, text, ink, JP) t.Size, t.Position, t.Parent.LightInfluence = UDim2.fromScale(.9, .92), UDim2.fromScale(.05, .04), .5
		t.Parent.PixelsPerStud = math.min(40, 96 / S / (tall and math.min(w, h / n) or math.min(h, w / n / (text:find("[\128-\255]") and 1 or .55))))
	end
	return p
end
--- 額に入れた絵。shapes は { 横, 縦, はば, 高さ, 色 }（絵の大きさを1とする）
local function framed(at, w, h, back, shapes, rim)
	bit(at, 0, 0, .01, w + .12, h + .12, .05, M.Wood, rim or "4a3222") bit(at, 0, 0, .03, w, h, .03, M.SmoothPlastic, back)
	for k, q in shapes do bit(at, q[1] * w, q[2] * h, .046 + k * .002, q[3] * w, q[4] * h, .01, M.SmoothPlastic, q[5]) end
end
--- 1階の店。far なら、遠くからしか見えない店なので、品物をまとめて描く
local function shop(at, w, name, tone, ink, cloth, far)
	bit(at, 0, 1.4, .05, w, 2.8, .08, M.SmoothPlastic, "f1e6d0") bit(at, 0, 2.45, .3, w - .5, .07, .14, M.Neon, "fff2d6")
	if far then for k = 0, 2 do bit(at, (k - 1) * w * .29, 1.0, .2, w * .24, .9, .2, M.SmoothPlastic, GOODS[rng:NextInteger(1, #GOODS)]) end
	else
		bit(at, 0, .34, .34, w - .6, .68, .4, M.WoodPlanks, "7a5a3e") local n = floor(w / 1.1)
		for i = 0, 1 do bit(at, 0, .98 + i * .62, .24, w - .6, .05, .3, M.Wood, "9a7850") for k = 0, n - 1 do local h = rng:NextNumber(.22, .44) bit(at, ((k + .5) / n - .5) * (w - .7), 1.0 + i * .62 + h / 2, .26, rng:NextNumber(.36, .62), h, .22, M.SmoothPlastic, GOODS[rng:NextInteger(1, #GOODS)]) end end
		bit(at, 0, 1.3, .84, w - .4, 2.5, .04, M.Glass, "c4dce2", { Transparency = .74, Reflectance = .1, CastShadow = false }) for _, x in { -.5, .5 } do bit(at, x, 1.15, .87, .05, 2.3, .05, M.Metal, "d4d7da") end
	end
	for _, g in { 1, -1 } do bit(at, g * (w / 2 - .13), 1.4, .45, .26, 2.8, .9, M.Concrete, "8f8a82") end
	sign(at * CF(0, 3.1, .95), w, .8, name, tone, ink)
	if cloth then for k = 0, 5 do box(V(w / 6, .05, 1.0), at * CF((k + .5) * w / 6 - w / 2, 2.52, 1.42) * A(.38, 0, 0), M.Fabric, hex(k % 2 == 0 and cloth or "f4f1ea"), QUIET) end end
end
--- 四角いビル
local function block(at, w, d, h, wall, glass)
	bit(at, 0, h / 2, 0, w, h, d, M.Concrete, wall, SOLID) for k = 1, floor(h / 3.4) - 1 do bit(at, 0, (k + .45) * 3.4, 0, w + .06, 1.9, d + .06, M.SmoothPlastic, vary(glass, .015), SHINE) end
	local n = floor(w / 2.8) for k = 1, n - 1 do bit(at, (k / n - .5) * w, h / 2 + 1.7, 0, .24, h - 3.4, d + .22, M.Concrete, wall) end n = floor(d / 2.8) for k = 1, n - 1 do bit(at, 0, h / 2 + 1.7, (k / n - .5) * d, w + .22, h - 3.4, .24, M.Concrete, wall) end
	for _, g in { 1, -1 } do for _, k in { 1, -1 } do bit(at, g * w / 2, h / 2 + 1.7, k * d / 2, .5, h - 3.4, .5, M.Concrete, wall) end end
	bit(at, 0, 1.6, 0, w + .1, 3.2, d + .1, M.SmoothPlastic, "2c3036") bit(at, 0, 3.5, 0, w + .5, .3, d + .5, M.Metal, "d3d3cf") bit(at, 0, h + .3, 0, w + .3, .7, d + .3, M.Concrete, vary(wall, .03)) bit(at, -w * .1, h + 1.6, 0, w * .4, 2, d * .4, M.Concrete, "8d9095")
end
--- 家。切妻の屋根
local function casa(at, w, d, h, wall, roof)
	bit(at, 0, h / 2, 0, w, h, d, M.Plaster, wall, SOLID) for _, g in { 1, -1 } do wedge(V(w + .8, 1.6, d / 2 + .5), at * CF(0, h + .8, g * (d / 4 + .25)) * A(0, g > 0 and 0 or PI, 0), M.Slate, roof, QUIET) end
	for _, q in { { -.26, .7 }, { .26, .7 }, { .26, .27 } } do bit(at, q[1] * w, q[2] * h, d / 2 + .01, w * .28 + .18, 1.4, .08, M.SmoothPlastic, "e6e6e2") bit(at, q[1] * w, q[2] * h, d / 2 + .04, w * .28, 1.2, .08, M.Glass, "35434f", SHINE) end
	bit(at, -.26 * w, 1.05, d / 2 + .04, 1, 2.1, .08, M.Wood, "5a3a26") bit(at, 0, h * .48, d / 2 + .35, w * .94, .1, .8, M.Metal, "8a8f94")
end
--- 街灯。flag は、柱に付ける縦の旗の字
local function post(at, flag, color)
	bar(at, V(0, 0, 0), V(0, 5.2, 0), .07, M.Metal, "4a4f55", SOLID) bar(at, V(0, 0, 0), V(0, .5, 0), .14, M.Metal, "3c4046") bar(at, V(0, 5.15, 0), V(0, 5.3, .9), .04, M.Metal, "4a4f55") bit(at, 0, 5.32, 1.1, .3, .1, .7, M.Metal, "c9cdd1") bit(at, 0, 5.26, 1.1, .22, .03, .6, M.Neon, "fff3d6")
	if flag then sign(at * CF(.46, 3.7, 0), .7, 1.9, flag, color or "c8102e", "ffffff", true) end
end
--- 自動販売機、ベンチ、植え込み、自転車
local function vend(at, color)
	bit(at, 0, .92, -.36, 1, 1.84, .7, M.SmoothPlastic, color, SOLID) bit(at, -.06, 1.3, 0, .8, .86, .03, M.Neon, "e8f0f4") for j = 0, 1 do bit(at, -.06, .98 + j * .4, .03, .8, .03, .06, M.Metal, "aab0b5") for k = 0, 4 do bit(at, -.38 + k * .16, 1.1 + j * .4, .035, .09, .2, .06, M.SmoothPlastic, GOODS[(j * 3 + k) % #GOODS + 1]) end end
	bit(at, 0, .36, 0, .72, .24, .04, M.SmoothPlastic, "17191c") bit(at, .42, 1.1, .01, .1, .5, .03, M.Metal, "c9cdd1") bit(at, 0, 1.79, 0, 1, .1, .03, M.SmoothPlastic, "ffffff")
end
local function bench(at, w, color)
	bit(at, 0, .44, 0, w, .06, .46, M.WoodPlanks, color or "9a6b42", SOLID) bit(at, 0, .76, -.24, w, .3, .05, M.WoodPlanks, color or "9a6b42") for _, g in { 1, -1 } do bit(at, g * (w / 2 - .15), .45, -.25, .06, .9, .06, M.Metal, "3a3d42") bit(at, g * (w / 2 - .15), .21, .16, .06, .42, .06, M.Metal, "3a3d42") end
end
local function planter(at, w, d, tone)
	bit(at, 0, .25, 0, w, .5, d, M.Concrete, tone or "b9b2a6", SOLID) bit(at, 0, .5, 0, w - .16, .04, d - .16, M.Ground, "4a3a2c") local n = math.max(1, math.round(w / .8)) for k = 0, n - 1 do bush(at * V((k + .5) / n * w - w / 2, .76, 0), math.min(1, d * 1.2)) end
end
local function bike(at, color)
	for _, z in { .52, -.52 } do bar(at, V(-.02, .33, z), V(.02, .33, z), .33, M.SmoothPlastic, "161618") bar(at, V(-.024, .33, z), V(.024, .33, z), .28, M.Metal, "b9bec3", { Transparency = .45, CastShadow = false, CanCollide = false }) end
	for _, q in { { V(0, .36, -.05), V(0, .82, -.2) }, { V(0, .36, -.05), V(0, .78, .36) }, { V(0, .74, -.18), V(0, .78, .36) }, { V(0, .36, -.05), V(0, .33, -.52) }, { V(0, .72, -.18), V(0, .33, -.52) }, { V(0, .98, .32), V(0, .33, .52) } } do bar(at, q[1], q[2], .02, M.Metal, color) end
	bit(at, 0, .86, -.22, .14, .06, .26, M.Fabric, "1c1c1e") bar(at, V(-.26, 1.0, .3), V(.26, 1.0, .3), .018, M.Metal, "c9cdd1") bit(at, 0, .86, .5, .34, .24, .26, M.DiamondPlate, "8a8f94")
end
--- 車とバス。+z が前
local function wheels(at, x, z, r) for _, g in { 1, -1 } do for _, k in { 1, -1 } do bar(at, V(g * (x - .24), r, k * z), V(g * x, r, k * z), r, M.SmoothPlastic, "0c0c0e") bar(at, V(g * (x - .02), r, k * z), V(g * (x + .015), r, k * z), r * .58, M.Metal, "c4c8cc") end end end
local function ride(at, color, lampText)
	bit(at, 0, .62, 0, 1.72, .58, 4.2, M.SmoothPlastic, color, { Reflectance = .06 }) bit(at, 0, 1.14, -.2, 1.5, .48, 1.9, M.Glass, "1c2228", { Reflectance = .15 }) bit(at, 0, 1.4, -.2, 1.42, .06, 1.8, M.SmoothPlastic, color, { Reflectance = .06 })
	wedge(V(1.48, .48, .62), at * CF(0, 1.14, 1.06), M.Glass, "222a32", { Reflectance = .15 }) wedge(V(1.48, .48, .5), at * CF(0, 1.14, -1.4) * A(0, PI, 0), M.Glass, "1c2228", { Reflectance = .15 }) wheels(at, .89, 1.3, .33)
	for _, g in { 1, -1 } do bit(at, g * .6, .72, 2.1, .38, .16, .04, M.Glass, "fdf6dc") bit(at, g * .6, .74, -2.1, .38, .14, .04, M.SmoothPlastic, "b01820") bit(at, 0, .42, g * 2.12, 1.66, .2, .1, M.SmoothPlastic, "26282c") bit(at, 0, .58, g * 2.12, .5, .15, .04, M.SmoothPlastic, "f4f4ee") end
	if lampText then sign(at * CF(0, 1.54, -.1), .62, .2, lampText, "f7f3e4", "1a1a1a", true) end
end
local function bus(at, color, to)
	bit(at, 0, 1.68, 0, 2.4, 2.5, 8.6, M.SmoothPlastic, "f3f2ec", SOLID) bit(at, 0, 2.1, -.2, 2.44, .95, 7.7, M.Glass, "20282e", SHINE) bit(at, 0, 1.15, 0, 2.43, .32, 8.63, M.SmoothPlastic, color) bit(at, 0, 2.0, 4.31, 2.2, 1.15, .05, M.Glass, "20282e", SHINE) sign(at * CF(0, 2.76, 4.32), 1.9, .3, to, "101214", "ffb020") wheels(at, 1.22, 2.8, .46)
	for _, g in { 1, -1 } do bit(at, g * .9, .8, 4.31, .4, .2, .05, M.Glass, "fdf6dc") end for k = -3, 3 do bit(at, 0, 2.1, k * 1.1 - .2, 2.46, .95, .08, M.SmoothPlastic, "f3f2ec") end
end
--- 石のライオン
local function lion(at)
	local e = { CanCollide = false, CanQuery = false } bit(at, 0, .5, 0, 1, 1, 2, M.Limestone, "b8b0a0", SOLID) bit(at, 0, 1.03, 0, 1.12, .08, 2.12, M.Limestone, "d6cfc0") bit(at, 0, 1.36, -.2, .56, .56, 1.3, M.Limestone, "cfc7b6", e) bit(at, 0, 1.7, .42, .6, .9, .5, M.Limestone, "cfc7b6", e)
	ball(at * V(0, 2.2, .5), .46, M.Limestone, "c0b7a4", e) bit(at, 0, 2.22, .82, .42, .44, .4, M.Limestone, "d8d0bf", e) bit(at, 0, 2.12, 1.05, .26, .22, .16, M.Limestone, "d8d0bf", e) for _, g in { 1, -1 } do bit(at, g * .2, 1.2, .72, .18, .3, .5, M.Limestone, "cfc7b6", e) bit(at, g * .3, 1.24, -.55, .24, .38, .7, M.Limestone, "cfc7b6", e) end
end

--- 棚。n 段に、本や箱をならべる
local function shelf(at, w, h, n, wood, old)
	bit(at, 0, h / 2, .02, w, h, .04, M.Wood, wood) for _, g in { 1, -1 } do bit(at, g * (w / 2 - .02), h / 2, .19, .04, h, .34, M.Wood, wood, SOLID) end for k = 0, n do bit(at, 0, math.max(.02, k * h / n - .02), .19, w, .04, .34, M.Wood, wood, SOLID) end
	for k = 0, n - 1 do local x = -w / 2 + .1 while x < w / 2 - .26 do local t, y = rng:NextNumber(.12, .3), (h / n - .08) * rng:NextNumber(.45, .95) bit(at, x + t / 2, k * h / n + y / 2, .2, t, y, .24, M.SmoothPlastic, vary(old and hex(GOODS[rng:NextInteger(1, #GOODS)]):Lerp(hex "4a3824", .62):ToHex() or GOODS[rng:NextInteger(1, #GOODS)], .08)) x += t + (rng:NextNumber() < .3 and .16 or .01) end end
end
--- 鉢植え、ろうそく立て、スピーカー、垂れ幕、よろい、消火器
local function plant(at, h, pot) bar(at, V(0, 0, 0), V(0, h * .28, 0), h * .13, M.SmoothPlastic, pot or "ece8e0", SOLID) for k = 0, 8 do local a = at * CF(0, h * .26, 0) * A(0, k * 2.4, 0) * A(.12 + k % 3 * .2, 0, 0) wedge(V(.08 + k % 3 * .03, h * (.72 - k % 3 * .1), .04), a * CF(0, h * (.36 - k % 3 * .05), 0), M.Grass, vary("4a7a3c", .04), FLAT) end end
local function candle(at, h, n) bar(at, V(0, 0, 0), V(0, .05, 0), .16, M.Metal, "8a6a2a") bar(at, V(0, 0, 0), V(0, h, 0), .022, M.Metal, "b08a3a") n = n or 1 if n > 1 then bit(at, 0, h, 0, .22 * (n - 1) + .04, .03, .03, M.Metal, "b08a3a") end for k = 0, n - 1 do local x = (k - (n - 1) / 2) * .22 bar(at, V(x, h, 0), V(x, h + .2, 0), .026, M.SmoothPlastic, "f4efe0") ball(at * V(x, h + .25, 0), .032, M.Neon, "e8762a", FLAT) end end
local function speaker(at, w, h, n) bit(at, 0, h / 2, 0, w, h, w * .8, M.SmoothPlastic, "141518", SOLID) for k = 0, n - 1 do local y = (k + .5) / n * h local r = math.min(w * .4, h / n * .4) bar(at, V(0, y, w * .4), V(0, y, w * .4 + .02), r, M.SmoothPlastic, "2c2e34") bar(at, V(0, y, w * .4), V(0, y, w * .4 + .035), r * .42, M.Metal, "7d828a") end end
local function banner(at, w, h, color, trim)
	bit(at, 0, 0, .05, w, h, .03, M.Fabric, color, QUIET) bar(at, V(-w / 2 - .1, h / 2, .05), V(w / 2 + .1, h / 2, .05), .03, M.Metal, trim) for _, y in { h / 2 - .14, .12 - h / 2 } do bit(at, 0, y, .07, w, .07, .012, M.Fabric, trim) end
	bit(at, 0, .02, .07, w * .5, w * .1, .012, M.Fabric, trim) for k = -1, 1 do box(V(w * .16, w * .16, .012), at * CF(k * w * .17, w * .14 + (k == 0 and .03 or 0), .07) * A(0, 0, PI / 4), M.Fabric, hex(trim), FLAT) end
end
local function knight(at)
	local e, c = { Reflectance = .14, CanCollide = false, CanQuery = false }, "aab0b8" bit(at, 0, .1, 0, .9, .2, .8, M.Slate, "4a4640", SOLID) bit(at, 0, 1.2, 0, .9, 2.4, .5, M.Metal, c, BULK) for _, g in { 1, -1 } do bit(at, g * .13, .62, 0, .2, .84, .24, M.Metal, c, e) bit(at, g * .13, .24, .07, .21, .1, .36, M.Metal, c, e) bit(at, g * .38, 1.32, .04, .16, .62, .2, M.Metal, c, e) ball(at * V(g * .36, 1.64, 0), .16, M.Metal, c, e) end
	bit(at, 0, 1.38, 0, .56, .7, .34, M.Metal, c, e) bit(at, 0, 1.02, 0, .5, .1, .36, M.Metal, "8a6a2a", e) bit(at, 0, 1.94, 0, .3, .36, .32, M.Metal, c, e) bit(at, 0, 1.96, .165, .22, .035, .01, M.SmoothPlastic, "0c0c0e") bit(at, 0, 2.2, -.04, .06, .2, .36, M.Fabric, "a01820") bar(at, V(.52, .2, .16), V(.52, 2.5, .16), .025, M.Wood, "5a3f28") bit(at, .52, 2.42, .28, .03, .4, .26, M.Metal, c, e)
end
local function ext(at) bar(at, V(0, .04, .1), V(0, .48, .1), .085, M.SmoothPlastic, "d0142c") bar(at, V(0, .48, .1), V(0, .58, .1), .03, M.Metal, "26282c") sign(at * CF(0, 1.35, .02), .3, .62, "消火器", "d0142c", "ffffff") end

-- ───── 階段 ─────
-- 段を1つずつ乗りこえると体がはねるので、見えない坂をかぶせて、その上を歩かせる。段の部品（Step）は、サーバーで、遊ぶ人とだけ当たらなくする
-- 坂は、段のまん中を通る線より、1段の高さの1/4だけ上。これより低いと足が段にめりこみ、高いと浮いて見える
-- 床から1段上がる角、進む向き、段の奥行き・高さ・数（上の階の床も1段と数える）、はば
deco "Tei"
local steps = {} for _, o in INMU:GetDescendants() do if o.Name == "Step" then o.Name = "Part" end end   -- 前に付けた印が残ると、段でなくなった床まで通りぬける
for n, q in { { V(1.35, 5.2, -5.14), V(-1, 0, 0), .262, .29, 20, 2.52 }, { V(-4.65, 2.28, -10.35), V(1, 0, 0), .3, .32444, 9, 2.6 }, { V(-10.25, 0, -10.8), V(0, 0, 1), .3, .285, 8, 2.5 }, { V(-12.75, -4.6, -6.9), V(0, 0, -1), .3, .30667, 15, 2.3 },
	{ V(19.2, -14, 4.4), V(-1, 0, 0), .3, .303226, 31, 4.2 }, { V(12.6, -14, -21.6), V(0, 0, -1), .44, .17, 5, 13.8 }, { V(3.67, 0, -.18), V(0, 0, -1), .36, .19, 12, 2.1 } } do
	local at, go, r, h, k, w = table.unpack(q) local a, b = at - go * r * .75, at + go * r * (k - .75) + V(0, h * k, 0) local on = CFrame.lookAt((a + b) / 2, b)
	box(V(w, .2, (b - a).Magnitude), on * CF(0, -.1, 0), M.SmoothPlastic, WHITE, { Name = "Ramp", Transparency = 1, CastShadow = false, CanQuery = false })
	local side = V(math.abs(go.Z), 0, math.abs(go.X)) * w / 2 local lo, hi = a:Min(b) - side - V(.1, .6, .1), a:Max(b) + side + V(.1, .1, .1)
	for _, o in workspace:GetPartBoundsInBox(here * CF((lo + hi) / 2 * S), (hi - lo) * S) do if o.CanCollide and o.Transparency < 1 and o:IsDescendantOf(INMU) and math.abs(o.CFrame.UpVector.Y) > .99 then
		-- 手前の角が i 段目にあって、上の面の高さも i 段目の物だけ（壁や、上の階の床のふちを混ぜない）
		local z, c = o.Size / S, here:PointToObjectSpace(o.Position) / S local deep = go.X ~= 0 and z.X or z.Z local i = math.round((c - at):Dot(go) / r - deep / 2 / r) + 1
		if (deep <= r + .06 or r > .4 and i < k) and i >= 1 and i <= k and math.abs(c.Y + z.Y / 2 - at.Y - h * i) < .06 then o.Name = "Step" steps[n] = (steps[n] or 0) + 1 end
	end end
end

-- ───── 車庫・道の下の広間・扉の部屋（階段と同じ Tei に入れる）─────
do
	-- 車庫。右の壁は、車の横をせまくしないように、うすい物だけを掛ける
	local w = loc(-7.27, -3.5, -90) bit(w, 0, 1.35, .01, 2.4, .95, .02, M.Wood, "c9a878") bit(w, 0, .92, .06, 2.4, .03, .12, M.Wood, "8a623c") for k = 0, 6 do bar(w, V(-1 + k * .33, .935, .06), V(-1 + k * .33, 1.06, .06), .042, M.Metal, GOODS[k % #GOODS + 1]) end
	for _, q in { { -1.02, 1.5, .05, .44, "8a8f94" }, { -.88, 1.52, .05, .38, "8a8f94" }, { -.74, 1.54, .05, .32, "8a8f94" }, { -.5, 1.47, .04, .38, "8a5f3a" }, { -.5, 1.66, .22, .08, "3a3d42" }, { -.02, 1.6, .5, .12, "c4c8cc" }, { -.32, 1.6, .12, .16, "8a5f3a" }, { .4, 1.56, .025, .2, "c4c8cc" }, { .4, 1.7, .05, .12, "c8202c" }, { .54, 1.56, .025, .2, "c4c8cc" }, { .54, 1.7, .05, .12, "f2c230" }, { .68, 1.56, .025, .2, "c4c8cc" }, { .68, 1.7, .05, .12, "3f7fc0" } } do bit(w, q[1], q[2], .035, q[3], q[4], .03, M.Metal, q[5]) end
	bar(w, V(.98, 1.6, .02), V(.98, 1.6, .07), .12, M.SmoothPlastic, "f2c230") bar(w, V(.98, 1.6, .02), V(.98, 1.6, .075), .06, M.Wood, "c9a878") for k = 0, 1 do bar(w, V(-2.3 - k * .72, 1.3, 0), V(-2.3 - k * .72, 1.3, .14), .33, M.SmoothPlastic, "17181a") bar(w, V(-2.3 - k * .72, 1.3, 0), V(-2.3 - k * .72, 1.3, .15), .2, M.Metal, "b9bec3") end
	for _, y in { .62, .3 } do bit(w, 0, y, .05, 2.5, .06, .05, M.Metal, "c9ced2") end for k = -4, 4 do bit(w, k * .28, .46, .05, .035, .3, .03, M.Metal, "c9ced2") end
	bike(loc(-13.27, -3.4), "3f7fc0") local c = loc(-9.7, -6.98) bit(c, 0, .45, 0, .8, .9, .44, M.Metal, "b01c24", SOLID) for k = 0, 3 do bit(c, 0, .18 + k * .2, .225, .7, .025, .02, M.Metal, "e0e3e6") end bit(c, .1, 1, 0, .42, .2, .22, M.SmoothPlastic, "2a2d32") for _, x in { -12.75, -9.95 } do slab(x - .04, 0, -6.7, x + .04, .012, -1, M.SmoothPlastic, "e2b93b", FLAT) end
	-- 階段の踊り場と、車庫への通路。せまくしないように、壁に掛ける物だけ
	for _, q in { { -12.75, "2階・車庫 →" }, { -10.25, "← 地下室　車庫 →" }, { -7.0, "← 2階・地下室" } } do sign(loc(q[1], -13.74, 0, 1.4), 1.9, .4, q[2], "1d2126", "f0eee6") end
	sign(loc(-9.3, -7.2, 0, 1.62), .72, .3, "階段 →", "1d2126", "f0eee6") sign(loc(-11.65, -2.9, -90, -1.82), 1.3, .38, "地下室", "1d2126", "f0eee6") sign(loc(-9.87, -2.9, 90, -1.9), 1.7, .38, "↑ 車庫・2階", "1d2126", "f0eee6")
	for _, q in { { -9.07, 2.28, -8.7, 0, -11.1 }, { -11.43, 2.28, -8.7, 0, -11.1 }, { -13.83, 0, -11.1, -4.6, -6.6 }, { -11.67, 0, -11.1, -4.6, -6.6 } } do pole(V(q[1], q[2] + .82, q[3]), V(q[1], q[4] + .82, q[5]), .026, M.Wood, "6a4426", FLAT) end
	for _, q in { { -5.42, -7.5, -5.42, -13.7 }, { -5.42, -13.66, -11.5, -13.66 } } do pole(V(q[1], 1.92, q[2]), V(q[3], 1.92, q[4]), .055, M.Metal, "8b5a3c", FLAT) end ext(loc(-5.29, -8.1, -90)) shelf(loc(-5.27, -10.3, -90), 2.2, 1.6, 4, "5f656c", true)
	local five = { { 0, .28, 1, .44, "f7c98a" }, { .3, .12, .15, .27, "fff0c0" }, { -.38, -.14, .2, .4, "8a5566" }, { -.12, -.2, .2, .28, "7a4a5a" }, { .16, -.18, .2, .32, "8a5566" }, { .42, -.12, .15, .44, "7a4a5a" }, { 0, -.42, 1, .16, "3a2a3a" } }
	for k, c in { "1c3a2c", "7a2438", "2a4fc8", "1a1a1e", "eceae4" } do local x = (k - 3) * .13 five[#five + 1] = { x, -.2, .05, .3, c } five[#five + 1] = { x, .02, .045, .1, "e8b890" } end framed(loc(-10.25, -13.78, 0, 3.5), 2.4, 1.3, "f2a65a", five, "3a2418")
	framed(loc(-13.88, -12.45, 90, 1.25), 1.1, .8, "2f3f6a", { { 0, -.3, .74, .07, "f4f1ea" }, { 0, -.18, .6, .18, "c8925a" }, { 0, -.02, .5, .16, "f2d27a" }, { 0, .11, .3, .12, "fff6dc" }, { 0, .21, .08, .1, "d8303c" } }, "a8842e")
	-- 道の下の広間
	local function h(x, z, yaw, y) return loc(x, z, yaw, -4.6 + (y or 0)) end
	vend(h(-9.7, 5.78, 180), "c8202c") vend(h(-8.6, 5.78, 180), "2a5fa8") bench(h(-5.9, 6.1, 180), 2.2) sign(h(-5.9, 6.46, 180, 1.75), 1.9, .9, "INMU KING", "15171c", "f5c518") sign(h(-3.8, 6.46, 180, 1.55), .75, 1.5, "DANCE", "c8102e", "ffffff") sign(h(-7.5, 6.46, 180, 1.55), .75, 1.5, "PIE", "f2c230", "7a2a10")
	for k = 0, 5 do local a = h(1.3 + k * .54, 6.24, 180) bit(a, 0, .95, 0, .52, 1.9, .46, M.Metal, k % 2 == 0 and "6f8a92" or "7d98a0", SOLID) for j = 0, 2 do bit(a, 0, 1.56 + j * .07, .235, .3, .025, .01, M.SmoothPlastic, "2c3438") end bit(a, .18, .95, .24, .03, .14, .03, M.Metal, "d8dce0") end
	sign(h(-5.92, 2.36, 0, 2.86), 1.7, .4, "地下室", "1d2126", "f0eee6") sign(h(4.7, 2.36, 0, 2.86), 2.2, .4, "緑の部屋", "1d2126", "9ff0c0") sign(h(9.9, 4.4, -90, 2.86), 2.6, .42, "↓ 長い廊下", "1d2126", "f0eee6", true) ext(h(-2.2, 2.38)) ext(h(8.6, 2.38)) plant(h(-10.6, 2.9), 1.5, "8a8f94")
	-- 扉の部屋
	local g = loc(29.9, -42.85, 0, -14) for k, q in { { 4.8, 3.4, "c9a24a" }, { 4.56, 3.16, "7a2430" }, { 4.1, 2.7, "c9a24a" }, { 4, 2.6, "7a2430" } } do bit(g, 0, .004 + k * .005, 0, q[1], .01, q[2], M.Fabric, q[3]) end for k, q in { { 1.5, "d8b86a" }, { 1.3, "2f3f6a" }, { .7, "d8b86a" } } do box(V(q[1], .01, q[1]), g * CF(0, .026 + k * .004, 0) * A(0, PI / 4, 0), M.Fabric, hex(q[2]), FLAT) end
	for _, q in { { 28, -46.4, "2a5fc8" }, { 31.6, -46.4, "2f9a4c" }, { 28, -39.3, "d8a83c" }, { 31.6, -39.3, "5a3aa8" } } do local a = loc(q[1], q[2], 0, -14) bit(a, 0, .008, 0, 1.6, .014, 1, M.Fabric, q[3]) bit(a, 0, .012, 0, 1.4, .014, .8, M.Fabric, vary(q[3], .12)) end
	for _, q in { { 26.7, 1 }, { 29.8, 1 }, { 32.9, 1 }, { 26.7, -1 }, { 29.8, -1 }, { 32.9, -1 } } do local a = q[2] > 0 and loc(q[1], -47.46, 0, -12.1) or loc(q[1], -38.24, 180, -12.1) bit(a, 0, 0, .03, .12, .3, .05, M.Metal, "a8842e") bar(a, V(0, .02, .14), V(0, .3, .14), .085, M.Glass, "ffedc4", { Transparency = .2, CastShadow = false, CanCollide = false }) ball(a * V(0, .14, .14), .05, M.Neon, "ffcf7a", FLAT) bit(a, 0, .0, .1, .04, .03, .16, M.Metal, "a8842e") end
	bench(loc(33.55, -42.85, -90, -14), 2.4, "6a3f28") framed(loc(25.83, -41.1, 90, -12.35), 2.8, 1.5, "2f6f9e", { { -.3, .14, .22, .3, "7fae5a" }, { -.24, -.2, .12, .36, "8fb85e" }, { .02, .2, .14, .2, "a8b45a" }, { .03, -.12, .16, .36, "c8a85a" }, { .24, .16, .34, .34, "7fae5a" }, { .3, -.04, .12, .16, "8fb85e" }, { .38, -.27, .14, .14, "c8925a" }, { .43, .12, .025, .12, "d8483e" } }, "3a2418")
end

-- ───── 長い廊下 ─────
do
	deco("Tunnel", "tunnel")
	-- 部屋の名前の札と、敷居のしま
	for _, q in { { -1, 5.85, "洞穴", 1.8 }, { -1, -2, "王の間", 1.2 }, { -1, -23, "礼拝堂", 1.4 }, { 1, 2.7, "ステージ", 2 }, { 1, -23.4, "灰色の部屋", 1.4 }, { 1, -37, "扉の部屋", 2 } } do
		sign(CF(q[1] * 1.55, 2.68, q[2]), 1, .3, q[3], "14181b", "eef5f0", true) pole(V(q[1] * 1.55, 2.83, q[2]), V(q[1] * 1.55, 3.3, q[2]), .015, M.Metal, "6a7074", FLAT)
		local n = floor(q[4] / .2) for k = 0, n - 1 do slab(q[1] * 1.98 - .1, 0, q[2] + (k / n - .5) * q[4], q[1] * 1.98 + .1, .012, q[2] + ((k + 1) / n - .5) * q[4], M.SmoothPlastic, k % 2 == 0 and "e2b93b" or "1c1d1f", FLAT) end
	end
	sign(CF(0, 2.96, -39.86), 1.9, .42, "大聖堂", "14181b", "f4e2b0") ext(loc(-2.08, 1.3, 90)) ext(loc(2.08, -27.5, -90)) ext(loc(-2.08, -33, 90))
	for _, q in { { 2.08, -5.4, -90 }, { -2.08, -28.6, 90 }, { 2.08, -31.2, -90 } } do local a = loc(q[1], q[2], q[3]) bit(a, 0, 1.45, .08, .7, 1.05, .16, M.Metal, "8f9a94") bit(a, 0, 1.45, .165, .62, .96, .01, M.Metal, "a4aea8") bit(a, .24, 1.45, .18, .04, .14, .02, M.Metal, "2c3034") sign(a * CF(-.05, 1.62, .18), .34, .22, "電気", "f2c230", "1a1a1a") for _, x in { -.2, .2 } do bar(a, V(x, 1.97, .08), V(x, 3.2, .08), .025, M.Metal, "7d8783") end end
	for _, z in { -6.5, -26, -32.5 } do slab(-.18, 0, z - 1.4, .18, .008, z + 1.4, M.DiamondPlate, "4a524e", FLAT) end for _, q in { { -2.07, -6.6, 90, "足もと注意" }, { 2.07, -30, -90, "走らない" } } do sign(loc(q[1], q[2], q[3], 1.7), 1, .3, q[4], "f2c230", "1a1a1a") end
	-- 階段の下の広間に、地下の案内図
	local a = loc(-.6, 14.42, 180, 1.65) framed(a, 2.4, 1.3, "eef2ec", { { 0, -.02, .8, .05, "7d8783" }, { -.3, .14, .12, .2, "8a6a4a" }, { -.12, .14, .12, .2, "d8a83c" }, { .16, .14, .14, .2, "b58a6a" }, { -.2, -.2, .16, .22, "3a3f6a" }, { .14, -.18, .1, .16, "8a8f94" }, { .3, -.18, .1, .16, "4a90c8" }, { .42, 0, .1, .2, "c9bfa4" }, { -.42, -.02, .035, .06, "d0142c" } }, "2c3034") sign(a * CF(0, .86, .02), 1.6, .3, "地下2階 案内図", "14181b", "eef5f0") bench(loc(-.6, 14.05, 180), 1.8, "5a5f62")
end

-- ───── 洞穴 ─────
do
	deco("Cave", "cave")
	-- 光る水晶と、きのこ
	for n, q in { { .6, -4.1, "8a6cff" }, { -4.5, 1.0, "49d0e8" }, { 1.2, 3.9, "ff6cb8" }, { -3.4, -3.0, "49d0e8" }, { 4.2, -2.0, "8a6cff" } } do
		for k = 0, 4 do local a, y = k * 1.26 + n, .5 + (k * 37 % 5) * .15 local c = CF(q[1] + sin(a) * .2, .05, q[2] + cos(a) * .2) * A(0, a, 0) * A(.1 + k % 3 * .17, 0, 0) local e = { Transparency = .12, Reflectance = .1, CastShadow = false, CanCollide = false, CanQuery = false }
			box(V(.17, y, .15), c * CF(0, y / 2, 0), M.Neon, hex(q[3]):Lerp(Color3.new(), .35), e) for _, g in { 1, -1 } do wedge(V(.17, .14, .075), c * CF(0, y + .07, g * .0375) * A(0, g > 0 and 0 or PI, 0), M.Neon, hex(q[3]):Lerp(Color3.new(), .2), e) end end
		glow(V(q[1] * .92, .7, q[2] * .92), 3.6, .9, q[3], { Shadows = false })
	end
	for n, q in { { -2.2, 3.1 }, { 3.4, 2.3 }, { -1.4, -3.6 } } do for k = 0, 2 do local a = loc(q[1] + sin(k * 2.2) * .26, q[2] + cos(k * 2.2) * .22, 0, .04) local y = .2 + k * .09 bar(a, V(0, 0, 0), V(0, y, 0), .035, M.SmoothPlastic, "e8dcc0") bar(a, V(0, y, 0), V(0, y + .05, 0), .13 + k * .02, M.SmoothPlastic, n == 2 and "d8703a" or "c83a3a") bar(a, V(0, y + .05, 0), V(0, y + .1, 0), .08 + k * .01, M.SmoothPlastic, n == 2 and "d8703a" or "c83a3a") end end
	-- 宝箱とカンテラ
	local c = loc(2.6, -3.0, -35, .06) bit(c, 0, .22, 0, .9, .44, .56, M.WoodPlanks, "6a4426", SOLID) box(V(.9, .06, .56), c * CF(0, .68, -.3) * A(-1.1, 0, 0), M.WoodPlanks, hex "7a5030", FLAT) for _, x in { -.38, 0, .38 } do bit(c, x, .22, 0, .07, .46, .59, M.Metal, "c99a34") end bit(c, 0, .44, 0, .8, .06, .46, M.SmoothPlastic, "f0c040") for k = 0, 8 do ball(c * V(sin(k * 2.4) * .3, .49 + k % 3 * .03, cos(k * 2.4) * .15), .06, M.Metal, k % 4 == 0 and "d8303a" or "ffd24a", { Reflectance = .2, CastShadow = false, CanCollide = false }) end
	local l = loc(3.7, -1.3, 0, .06) bar(l, V(0, 0, 0), V(0, .05, 0), .1, M.Metal, "2a2420") bar(l, V(0, .05, 0), V(0, .24, 0), .075, M.Glass, "ffd08a", { Transparency = .3, CastShadow = false, CanCollide = false }) ball(l * V(0, .14, 0), .045, M.Neon, "ffb040", FLAT) bar(l, V(0, .24, 0), V(0, .3, 0), .09, M.Metal, "2a2420") glow(V(3.6, .5, -1.3), 3, .7, "ffb060", { Shadows = false })
end

-- ───── 地下室 ─────
do
	deco("Cellar", "cellar")
	shelf(loc(3.97, 1.1, -90), 2.6, 2.1, 4, "4a3222", true) shelf(loc(-3.97, 2.5, 90), 2, 1.9, 4, "4a3222", true) for k, q in { { 1.8, "7a5a2c" }, { 1.66, "5a1c28" }, { 1.2, "7a5a2c" }, { 1.12, "5a1c28" } } do pole(V(0, 0, .1), V(0, .008 + k * .004, .1), q[1], M.Fabric, q[2], FLAT) end
	for _, q in { { -3.5, 4.4, .8 }, { -2.68, 4.45, .7 } } do local a = loc(q[1], q[2], 8) bit(a, 0, q[3] / 2, 0, q[3], q[3], q[3], M.WoodPlanks, "8a6a44", SOLID) for _, y in { .04, q[3] - .04 } do bit(a, 0, y, 0, q[3] + .03, .08, q[3] + .03, M.Wood, "6a4e30") end end bit(loc(-3.45, 4.35, 20), 0, .95, 0, .5, .3, .4, M.Cardboard, "b08a5a") for _, z in { 3.2, 4.0 } do pole(V(3.5, 0, z), V(3.5, .9, z), .33, M.WoodPlanks, "7a5636", SOLID) for _, y in { .16, .7 } do pole(V(3.5, y, z), V(3.5, y + .06, z), .345, M.Metal, "4a4d50", FLAT) end end
	framed(CF(3.78, .56, -1.0) * A(0, -PI / 2, 0) * A(-.14, 0, 0), .9, .8, "2a3a2c", { { 0, .05, .34, .5, "e0b890" }, { 0, .3, .4, .16, "2a1c14" }, { 0, -.36, .6, .28, "7a1c28" } }, "a8842e") framed(CF(3.7, .42, -1.55) * A(0, -1.4, 0) * A(-.2, 0, 0), .7, .6, "8aa8b8", { { 0, -.3, 1, .4, "4a6a3c" }, { .2, .2, .2, .22, "f4e2a0" } }, "4a3222")
	pole(V(0, 2.5, 2), V(0, 3.4, 2), .012, M.Metal, "1c1c1e", FLAT) pole(V(0, 2.42, 2), V(0, 2.56, 2), .05, M.Metal, "2a2420", FLAT) ball(V(0, 2.34, 2), .09, M.Neon, "ffd9a0", FLAT) glow(V(0, 2.2, 2), 5, .7, "ffc890", { Shadows = false }) bit(loc(3.96, -.9, -90), 0, 1.75, .04, .5, .5, .06, M.Wood, "4a3222") bar(loc(3.96, -.9, -90), V(0, 1.75, .05), V(0, 1.75, .08), .2, M.SmoothPlastic, "ece4cc")
end

-- ───── 緑の部屋 ─────
do
	deco("Toko", "toko")
	-- 黒いソファ（toko.luau）に、座る所と背もたれの当たり
	bit(CF(), -.1, .21, -1.46, 3.3, .42, 1.1, M.Fabric, "101114", BULK) bit(CF(), -.1, .41, -1.95, 3.3, .82, .3, M.Fabric, "101114", BULK)
	-- 水そう。左の壁ぎわ
	local a = loc(-4.98, 2.0, 90) bit(a, 0, .4, .28, 1.9, .8, .52, M.Wood, "2c2622", SOLID) for _, x in { -.47, .47 } do bit(a, x, .4, .545, .88, .7, .01, M.Wood, "3a322c") end bit(a, 0, 1.18, .08, 1.76, .7, .03, M.Neon, "1f86b8") bit(a, 0, .84, .28, 1.76, .08, .46, M.Sand, "e2cf9a") bit(a, 0, 1.17, .28, 1.8, .74, .48, M.Glass, "9fe4f8", { Transparency = .72, Reflectance = .1, CastShadow = false }) bit(a, 0, 1.57, .28, 1.86, .07, .54, M.SmoothPlastic, "17181a")
	for k = 0, 6 do bit(a, -.75 + k * .24, 1.0 + k % 3 * .06, .16 + k % 2 * .16, .04, .26 + k % 3 * .12, .03, M.Grass, "3a9a4c") end for k, q in { { -.55, 1.3, .3, "ff7a2a" }, { -.2, 1.12, .34, "ffd23a" }, { .15, 1.34, .26, "ff7a2a" }, { .5, 1.18, .32, "3a7aff" }, { .66, 1.36, .3, "ff4a5a" } } do bit(a, q[1], q[2], q[3], .14, .08, .03, M.SmoothPlastic, q[4]) box(V(.06, .06, .02), a * CF(q[1] - .09, q[2], q[3]) * A(0, 0, PI / 4), M.SmoothPlastic, hex(q[4]), FLAT) end glow(V(-4.2, 1.4, 2.0), 3.6, .7, "6fd0ff", { Shadows = false })
	-- 光る字
	local n = sign(loc(-4.94, -.5, 90, 2.2), 2.6, .56, "INMU KING", "0f1a16", "ff4fa8") n.Transparency, n.SurfaceGui.LightInfluence, n.SurfaceGui.Brightness = 1, 0, 2 for _, y in { 1.8, 2.6 } do bar(loc(-4.96, -.5, 90), V(-1.4, y, .03), V(1.4, y, .03), .016, M.Neon, "ff7ac0") end for _, x in { -1.4, 1.4 } do bar(loc(-4.96, -.5, 90), V(x, 1.8, .03), V(x, 2.6, .03), .016, M.Neon, "ff7ac0") end glow(V(-4.5, 2.2, -.5), 2.6, .7, "ff5fae", { Shadows = false })
	-- 右の壁。レコードと、5人の絵
	local r = loc(4.98, 1.6, -90) bit(r, 0, .36, .26, 2.6, .72, .5, M.Wood, "b98a5a", SOLID) for k = -1, 1 do bit(r, k * .85, .36, .515, .8, .62, .01, M.Wood, "c99a6a") end bit(r, -.3, .78, .26, .56, .1, .42, M.SmoothPlastic, "1c1c1e") bar(r, V(-.36, .83, .26), V(-.36, .845, .26), .17, M.SmoothPlastic, "0c0c0e") bar(r, V(-.36, .83, .26), V(-.36, .85, .26), .06, M.SmoothPlastic, "d0142c") bit(r, -.1, .86, .26, .02, .02, .3, M.Metal, "d8dce0") for _, x in { -.98, .98 } do local q = r * CF(x, .72, .22) bit(q, 0, .3, 0, .34, .6, .3, M.Wood, "3a2a20") bar(q, V(0, .2, .15), V(0, .2, .165), .11, M.SmoothPlastic, "17181a") bar(q, V(0, .44, .15), V(0, .44, .165), .055, M.SmoothPlastic, "17181a") end for k = 0, 7 do bit(r, .28 + k * .05, .9, .24, .035, .34, .34, M.Cardboard, GOODS[k % #GOODS + 1]) end
	for k, c in { "1f4a34", "7a2438", "2a4fc8", "26262a", "f0f0ec" } do framed(r * CF((k - 3) * .62, 1.95, 0), .46, .66, "e9edf0", { { 0, .22, .3, .2, "e8c0a0" }, { 0, .33, .34, .08, "1c1614" }, { 0, -.02, .5, .3, c }, { 0, -.32, .34, .32, k == 5 and "e4e4e0" or k == 3 and c or "1a1a1c" } }, "2c2622") end
	shelf(loc(3.7, -2.28), 1.7, 1.9, 4, "ece6da") plant(loc(4.55, -1.9, 0), 1.7) plant(loc(-4.5, 3.9), 1.4) for k, q in { { 3.6, 1.9, "d8d2c4" }, { 3.4, 1.7, "3a7a62" }, { 3.1, 1.4, "d8d2c4" }, { 3, 1.3, "3a7a62" } } do bit(loc(0, 2.4), 0, .004 + k * .004, 0, q[1], .008, q[2], M.Fabric, q[3]) end
	local l = loc(-4.4, -1.8) bar(l, V(0, 0, 0), V(0, .04, 0), .18, M.Metal, "2c2e32") bar(l, V(0, 0, 0), V(0, 1.5, 0), .018, M.Metal, "2c2e32") bar(l, V(0, 1.4, 0), V(0, 1.75, 0), .2, M.Neon, "fff0d0", { Transparency = .1, CastShadow = false, CanCollide = false })
end

-- ───── ステージ ─────
do
	deco("Dark", "dark")
	slab(-13.4, 3.2, -14, -13.1, 7.2, 16, M.Concrete, "17181c", FLAT)
	-- 両わきの骨組みと、上にわたした照明、積んだスピーカー
	local function truss(a, b) local on = CFrame.lookAt(a, b, math.abs((b - a).Unit.Y) > .9 and Vector3.zAxis or Vector3.yAxis) local n, d = floor((b - a).Magnitude / .9), (b - a).Magnitude for _, q in { { .2, .2 }, { .2, -.2 }, { -.2, .2 }, { -.2, -.2 } } do pole(on * V(q[1], q[2], 0), on * V(q[1], q[2], -d), .03, M.Metal, "8a8f96", FLAT) end for k = 0, n - 1 do local g = k % 2 == 0 and 1 or -1 for _, q in { { .2, 0, 0, 1 }, { 0, .2, 1, 0 } } do pole(on * V(q[1] + q[3] * .2 * g, q[2] + q[4] * .2 * g, -k * d / n), on * V(q[1] - q[3] * .2 * g, q[2] - q[4] * .2 * g, -(k + 1) * d / n), .015, M.Metal, "8a8f96", FLAT) end end end
	for _, g in { 1, -1 } do truss(V(g * 8.2, 0, 1), V(g * 8.2, 6.2, 1)) truss(V(g * 8.2, 0, -6), V(g * 8.2, 6.2, -6)) for k = 0, 2 do speaker(CF(g * 6.7, k * 1.15, -4.6) * A(0, -g * .3, 0), 1.5, 1.12, k == 2 and 2 or 1) end end truss(V(-8.4, 6, 1), V(8.4, 6, 1))
	for k = -3, 3 do local c = ({ "ff4a6a", "ffb03a", "4affb0", "4ab0ff", "b04aff", "ff4ad0", "fff0c0" })[k + 4] local a = CFrame.lookAt(V(k * 2.1, 5.55, 1), V(k * .9, 0, -2.6)) box(V(.26, .26, .4), a, M.Metal, hex "1c1d20", FLAT) box(V(.2, .2, .02), a * CF(0, 0, -.2), M.Neon, hex(c), FLAT) if k % 2 ~= 0 then local s = shaft(6.4, .2, 1.7, c, .13) s.CFrame = here * CF(a.Position * S) * a.Rotation * CF(0, 0, -.22 * S) end end
	for _, g in { 1, -1 } do for k = 0, 4 do slab(g > 0 and 12.9 or -12.98, .4, -11 + k * 4.4, g > 0 and 12.98 or -12.9, 3.1, -10.9 + k * 4.4, M.Neon, k % 2 == 0 and "6a3aff" or "ff3a9a", FLAT) end glow(V(g * 11.6, 2, 0), 9, .8, g > 0 and "6a4aff" or "ff4aa0", { Shadows = false }) end
	-- 客席
	for j = 0, 2 do for _, g in { 1, -1 } do local a = CF(g * 4.6, j * .16, 11.4 + j * 1.35) bit(a, 0, .08 - j * .08, .1, 7.4, .16 + j * .16, 1.35, M.Concrete, "2a2c31", SOLID) bit(a, 0, .56, 0, 7, .12, .5, M.Fabric, "7a1424", SOLID) bit(a, 0, .95, .28, 7, .7, .1, M.Fabric, "8a1a2c", SOLID) for k = 0, 10 do bit(a, -3.5 + k * .7, .74, .02, .05, .3, .5, M.SmoothPlastic, "1a1a1c") end end end glow(V(0, 3, 12.5), 8, .5, "ffb890", { Shadows = false })
end

-- ───── 王の間 ─────
do
	deco("Throne", "throne")
	slab(-5, .72, -10.9, 5, .82, -9.9, M.Marble, "c8bcab", SOLID)   -- 玉座のうしろ。床と丸い壁のすき間から落ちないように
	for _, q in { { -1.4, 1.5 }, { 3.8, 1.5 } } do banner(loc(6.86, q[1], -90, 3), q[2], 3.6, "7c1620", "d8a83c") end for _, x in { -5, -2.7, 2.7, 5 } do banner(loc(x, 8.76, 180, 3.4), 1.4, 4, math.abs(x) > 3 and "1f3a6a" or "7c1620", "d8a83c") end
	local d = loc(0, 8.78, 180, 3.7) bar(d, V(0, 0, 0), V(0, 0, .08), 1.15, M.Metal, "c99a34", { Reflectance = .15, CastShadow = false }) bar(d, V(0, 0, 0), V(0, 0, .1), .98, M.Marble, "7c1620") bar(d, V(0, 0, 0), V(0, 0, .12), .8, M.Metal, "d8a83c", { Reflectance = .15, CastShadow = false }) sign(d * CF(0, 0, .09), 1.1, 1.1, "王", "d8a83c", "5a1018") for k = 0, 11 do local a = k / 12 * 2 * PI ball(d * V(sin(a) * .9, cos(a) * .9, .12), .05, M.Metal, "f4d27a", FLAT) end
	knight(loc(-1.6, 8.25, 180)) knight(loc(1.6, 8.25, 180)) for _, x in { -6.35, 4.6 } do local a = loc(x, 8.2, 180) bit(a, 0, .5, 0, .56, 1, .56, M.Marble, "d9cfbd", SOLID) ball(a * V(0, 1.3, 0), .3, M.Marble, "3a5a86", FLAT) bar(a, V(0, 1.55, 0), V(0, 1.75, 0), .13, M.Marble, "3a5a86") for k = 0, 4 do ball(a * V(sin(k * 1.3) * .16, 1.86 + k % 2 * .1, cos(k * 1.3) * .16), .12, M.Grass, k % 2 == 0 and "d8485a" or "f4e0d0", FLAT) end end
	-- 火の台
	for _, g in { 1, -1 } do local a = loc(g * 5.6, 5.1) bar(a, V(0, 0, 0), V(0, .08, 0), .34, M.Metal, "8a6a2a") bar(a, V(0, 0, 0), V(0, 1.15, 0), .06, M.Metal, "b08a3a", SOLID) bar(a, V(0, 1.15, 0), V(0, 1.34, 0), .42, M.Metal, "c99a34", { Reflectance = .12 }) bar(a, V(0, 1.3, 0), V(0, 1.36, 0), .36, M.CrackedLava, "7a2408") local f = box(V(.5, .1, .5), a * CF(0, 1.36, 0), M.SmoothPlastic, WHITE, { Transparency = 1, CanCollide = false, CanQuery = false, CastShadow = false }) lamp("Fire", f, { Size = 3.2, Heat = 5, Color = hex "ff8a2a", SecondaryColor = hex "ffd04a" }) glow(V(g * 5.6, 2, 5.1), 6, .7, "ffa04a", { Shadows = false }) end
end

-- ───── 礼拝堂 ─────
do
	deco("Chapel", "chapel")
	-- うしろの壁の、大きなオルガン
	local o = loc(-2.4, 8.5, 180) bit(o, 0, .62, .6, 4.8, 1.24, 1.1, M.Wood, "4a2e1c", SOLID) bit(o, 0, 2.6, .4, 5.4, 5.2, .8, M.Wood, "4a2e1c", BULK) bit(o, 0, 1.3, .5, 5, .14, 1.1, M.Wood, "5a3a24") for k = -2, 2 do bit(o, k * .92, .62, 1.16, .8, .95, .02, M.Wood, "5f3d26") end bit(o, 0, .98, 1.3, 1.9, .07, .34, M.Wood, "3a2416") bit(o, 0, 1.03, 1.33, 1.7, .04, .24, M.SmoothPlastic, "f4f1e8") for k = 0, 13 do if k % 7 ~= 2 and k % 7 ~= 6 then bit(o, -.78 + k * .12, 1.06, 1.27, .05, .03, .13, M.SmoothPlastic, "141416") end end bit(o, 0, .5, 1.95, 1.2, .07, .36, M.Wood, "5a3a24", SOLID) for _, x in { -.5, .5 } do bit(o, x, .24, 1.95, .07, .48, .3, M.Wood, "4a2e1c") end
	for k = -8, 8 do local y = 2.3 + 2.3 * cos(k / 8 * 1.9) ^ 2 + (math.abs(k) > 6 and .9 or 0) bar(o, V(k * .27, 1.36, .45), V(k * .27, 1.36 + y, .45), .11, M.Metal, "d8b45a", { Reflectance = .16, CanCollide = false }) bit(o, k * .27, 1.72, .56, .1, .09, .02, M.SmoothPlastic, "2a1c10") end for _, x in { -2.5, 2.5 } do bit(o, x, 3.1, .45, .22, 3.6, .6, M.Wood, "4a2e1c") bit(o, x, 4.95, .45, .36, .14, .74, M.Wood, "6a4630") end bit(o, 0, 2.4, .57, 4.8, .1, .04, M.Wood, "5a3a24")
	for k = 0, 2 do local a = loc(-5.9, 2.4 + k * 1.3, 180) bit(a, 0, .44, 0, 3.2, .07, .42, M.Wood, "4a2c1a", SOLID) bit(a, 0, .78, -.24, 3.2, .62, .06, M.Wood, "4a2c1a", SOLID) for _, g in { 1, -1 } do bit(a, g * 1.6, .52, -.02, .08, 1.04, .56, M.Wood, "3a2214", SOLID) end end
	-- 戸口からまん中への敷物と、ろうそく
	for k, q in { { 1.7, 10, "c9a24a" }, { 1.5, 9.8, "7a1c28" } } do box(V(q[1], .01, q[2]), CFrame.lookAt(V(5.2, .003 + k * .006, 4.3), V(1.3, .003 + k * .006, 1.05)), M.Fabric, hex(q[3]), FLAT) end for _, q in { { -2.6, 2.4 }, { 3.2, -1.2 }, { -2.8, -2.6 }, { .4, -4.4 }, { 7.6, 5.0 }, { 4.6, 7.6 } } do candle(loc(q[1], q[2], q[1] * 20), 1.25, 3) end glow(V(-2.6, 1.8, 3.4), 5, .6, "ffb060", { Shadows = false }) glow(V(6.2, 1.8, 6), 5, .6, "ffb060", { Shadows = false })
	local v = V(8.2, 0, -4.4) for _, x in { -.55, .55 } do for k = 0, 5 do ball(v + V(x + sin(k * 1.1) * .13, 1.45 + k % 3 * .09, cos(k * 1.1) * .13), .1, M.Grass, ({ "f4f0ea", "e887a4", "f0c040" })[k % 3 + 1], FLAT) end pole(v + V(x, 1.1, 0), v + V(x, 1.38, 0), .08, M.Marble, "d8d0c0", FLAT) end
end

-- ───── 灰色の部屋 ─────
do
	deco("Room", "room")
	for _, g in { 1, -1 } do slab(g > 0 and 4.52 or -4.58, 2.78, -4.2, g > 0 and 4.58 or -4.52, 2.84, 4.6, M.Neon, "ff3a9a", FLAT) slab(-4.6, 2.78, g > 0 and 4.52 or -4.18, 4.6, 2.84, g > 0 and 4.58 or -4.12, M.Neon, "3ad0ff", FLAT) for _, z in { -4.14, 4.54 } do slab(g * 4.55 - .03, 0, z - .03, g * 4.55 + .03, 2.8, z + .03, M.Neon, z > 0 and "ff3a9a" or "3ad0ff", FLAT) end end
	-- DJ の台とスピーカー
	local d = loc(3.3, 3.4, -135) bit(d, 0, .5, 0, 1.8, 1, .62, M.SmoothPlastic, "15161a", SOLID) sign(d * CF(0, .52, .32), 1.6, .66, "INMU KING", "2a0a3a", "ff5fd0").SurfaceGui.LightInfluence = 0 for _, x in { -.55, .55 } do bit(d, x, 1.04, 0, .5, .07, .46, M.Metal, "3a3d44") bar(d, V(x, 1.07, 0), V(x, 1.09, 0), .18, M.SmoothPlastic, "0c0c0e") bar(d, V(x, 1.07, 0), V(x, 1.095, 0), .06, M.Neon, x > 0 and "ff3a9a" or "3ad0ff") end bit(d, 0, 1.05, 0, .42, .1, .46, M.SmoothPlastic, "26282e") for k = 0, 5 do bit(d, -.14 + k % 3 * .14, 1.11, -.1 + k // 3 * .18, .05, .03, .05, M.Neon, k % 2 == 0 and "4affb0" or "ffb03a") end
	speaker(loc(-4.0, 3.9, 135), .8, 1.7, 2) speaker(loc(1.7, 4.1, 180), .7, 1.5, 2) sign(loc(-1.6, 4.55, 180, 1.55), .9, 1.7, "DANCE", "15161a", "3ad0ff").SurfaceGui.LightInfluence = 0 sign(loc(-4.55, -.6, 90, 1.6), 1.6, .8, "INMU KING", "15161a", "ff5fd0").SurfaceGui.LightInfluence = 0 glow(V(3.4, 1.7, 3.2), 3.4, .7, "c04aff", { Shadows = false })
end

-- ───── 大聖堂 ─────
do
	deco("Nave", "nave")
	for k, q in { { 1.15, "c9a24a" }, { 1, "7a1c28" } } do slab(-q[1], 0, -21.8, q[1], .004 + k * .005, 11.2, M.Fabric, q[2], FLAT) end
	for _, g in { 1, -1 } do for k = 0, 6 do local a = V(g * 2.18, 1.0, .9 - k * 3.2) for j = 0, 3 do ball(a + V(0, sin(j * 1.6) * .09, cos(j * 1.6) * .1), .09, M.Grass, j % 2 == 0 and "f6f2ec" or "eeb0c0", FLAT) end end for _, z in { 5.2, 9.4 } do candle(loc(g * 2.5, z), 1.35, 3) end candle(loc(g * 1.7, -21.2), 1.35, 3) banner(loc(g * 3.0, 4.4, 0, 5.2), .95, 3, g > 0 and "1f3a6a" or "7c1620", "d8a83c") banner(loc(g * 3.0, -3.6, 0, 5.2), .95, 3, g > 0 and "7c1620" or "1f3a6a", "d8a83c") glow(V(g * 2.5, 2.1, 7), 5, .5, "ffb060", { Shadows = false }) end
	-- うしろの壁の丸い窓と、戸口のふち
	local w = CF(0, 7.4, 11.98) * A(0, PI, 0) bar(w, V(0, 0, 0), V(0, 0, .12), 2.3, M.Limestone, "b9ad97") bar(w, V(0, 0, .1), V(0, 0, .15), 2.0, M.Slate, "26221e") for k = 0, 11 do local a = w * A(0, 0, k * PI / 6) box(V(.62, .74, .04), a * CF(0, 1.52, .16), M.Neon, hex(({ "c8323c", "2f5fc8", "e0a83a", "3a9a5a" })[k % 4 + 1]):Lerp(Color3.new(), .25), FLAT) box(V(.3, .56, .04), a * CF(0, .82, .16), M.Neon, hex(({ "e0a83a", "7a4ac8" })[k % 2 + 1]):Lerp(Color3.new(), .25), FLAT) end bar(w, V(0, 0, .1), V(0, 0, .19), .42, M.Neon, "c9a24a")
	for _, g in { 1, -1 } do bit(CF(g * 1.17, 0, 11.92) * A(0, PI, 0), 0, 1.36, 0, .3, 2.72, .2, M.Limestone, "d8cfbd") end bit(CF(0, 0, 11.92) * A(0, PI, 0), 0, 2.86, 0, 2.9, .32, .24, M.Limestone, "d8cfbd") banner(CF(-4.6, 5, 11.96) * A(0, PI, 0), 1.3, 4.2, "7c1620", "d8a83c") banner(CF(4.6, 5, 11.96) * A(0, PI, 0), 1.3, 4.2, "1f3a6a", "d8a83c")
	-- 祭壇の布と花
	slab(-1.12, 1.3, -24.08, 1.12, 1.335, -22.92, M.Fabric, "f6f3ec", FLAT) slab(-.6, .45, -22.99, .6, 1.33, -22.93, M.Fabric, "7a1c28", FLAT) slab(-.6, .45, -22.94, .6, .52, -22.92, M.Fabric, "d8a83c", FLAT) for _, x in { -.75, .75 } do candle(CF(x, 1.33, -23.5), .3, 1) for k = 0, 6 do ball(V(x * .55 + sin(k * .9) * .14, 1.5 + k % 3 * .08, -23.5 + cos(k * .9) * .12), .09, M.Grass, ({ "f6f2ec", "eeb0c0", "d8485a" })[k % 3 + 1], FLAT) end end
end

-- ───── 家の中（玄関と居間）─────
do
	deco("House", WALK.house)
	pole(V(-2.02, 0, .5), V(-2.02, .52, .5), .14, M.Metal, "2a2d32", FLAT) for k, c in { "1d3f7a", "c8202c", "26262a" } do local a = CF(-2.02 + (k - 2) * .07, .04, .5) * A((k - 2) * .1, 0, (k - 2) * -.12) bar(a, V(0, 0, 0), V(0, .72, 0), .03, M.Fabric, c) bar(a, V(0, .72, 0), V(0, .88, 0), .014, M.Wood, "8a5f3a") end
	framed(CF(1.995, 1.6, 7.5) * A(0, -PI / 2, 0), 1.9, 1.15, "bfd8e6", { { 0, -.3, 1, .4, "6f9a5a" }, { -.25, -.02, .36, .3, "8a9aa8" }, { -.25, .11, .16, .07, "f4f6f8" }, { .22, -.04, .26, .24, "9aa8b4" }, { .32, .3, .1, .16, "f8e2a0" }, { .05, -.28, .12, .16, "d8c8a8" }, { .05, -.18, .15, .07, "b04a3a" } }, "6a4426") local c = CF(1.995, 2.0, 5.5) * A(0, -PI / 2, 0) bar(c, V(0, 0, 0), V(0, 0, .05), .2, M.Wood, "6a4426") bar(c, V(0, 0, .04), V(0, 0, .06), .17, M.SmoothPlastic, "f7f5ee") bit(c, 0, .05, .065, .014, .11, .006, M.SmoothPlastic, "1a1a1a") bit(c, .035, 0, .065, .08, .014, .006, M.SmoothPlastic, "1a1a1a")
	bit(CF(0, 0, 5.1), 0, .01, 0, 1.5, .02, .8, M.Fabric, "2f4a3c") bit(CF(0, 0, 5.1), 0, .014, 0, 1.34, .02, .64, M.Fabric, "4a6a56")
	-- 居間
	local t = CF(-3.5, 0, 14.04) bit(t, 0, .22, .24, 2.6, .4, .44, M.Wood, "3a2a20", SOLID) for _, x in { -.65, .65 } do bit(t, x, .22, .465, 1.24, .32, .01, M.Wood, "4a372a") end bit(t, 0, 1.3, .05, 2.1, 1.2, .06, M.SmoothPlastic, "0b0c0e") local v = sign(t * CF(0, 1.3, .06), 2, 1.1, "INMU KING", "101a3a", "f5c518") v.SurfaceGui.LightInfluence = 0 bit(t, 0, .6, .2, .5, .34, .06, M.SmoothPlastic, "0b0c0e") for _, x in { -1.1, 1.1 } do bit(t, x, .72, .24, .24, .6, .24, M.Wood, "26201c") bar(t, V(x, .8, .36), V(x, .8, .37), .08, M.SmoothPlastic, "0b0c0e") end
	for k, q in { { 3.4, 3.2, "cfc6b4" }, { 3.2, 3.0, "5a6a78" }, { 2.8, 2.6, "cfc6b4" }, { 2.7, 2.5, "5a6a78" } } do bit(CF(-3.6, 0, 16.9), 0, .003 + k * .004, 0, q[1] * .8, .008, q[2] * .8, M.Fabric, q[3]) end plant(CF(-1.55, 0, 14.4), 1.5, "d8d4ca") plant(CF(3.0, 0, 17.9), 1.7, "2c2e32")
	for k, q in { { "e9e4d8", "d8483e" }, { "26262a", "f0c040" } } do framed(CF(3.295, 1.55, 15.9 + k * .85) * A(0, -PI / 2, 0), .6, .8, q[1], { { 0, .05, .5, .4, q[2] }, { 0, -.28, .7, .08, q[2] } }, "17181a") end
end

-- ───── 食堂 ─────
do
	deco("Hall", CF(V(0, -5.8, .5) * S))
	-- 輪のシャンデリア
	for _, x in { -2.7, 2.7 } do local a = CF(x, 3.5, 4.2) bar(a, V(0, .3, 0), V(0, 1.1, 0), .018, M.Metal, "2a2420") bar(a, V(0, .28, 0), V(0, .36, 0), .07, M.Metal, "2a2420") for k = 0, 9 do local q, r = k / 10 * 2 * PI, (k + 1) / 10 * 2 * PI pole(a * V(sin(q) * .72, 0, cos(q) * .72), a * V(sin(r) * .72, 0, cos(r) * .72), .028, M.Metal, "2a2420", FLAT) if k % 2 == 0 then pole(a * V(sin(q) * .72, 0, cos(q) * .72), a * V(0, .32, 0), .012, M.Metal, "2a2420", FLAT) bar(a, V(sin(q) * .72, 0, cos(q) * .72), V(sin(q) * .72, .2, cos(q) * .72), .035, M.SmoothPlastic, "f0e8d0") ball(a * V(sin(q) * .72, .26, cos(q) * .72), .04, M.Neon, "e8862e", FLAT) end end glow(a * V(0, -.1, 0), 5, .45, "ffc890", { Shadows = false }) end
	-- 赤い壁の絵。くだもの、山、海、花、城
	local P = { { "3a2c22", { { 0, -.32, 1, .3, "7a5636" }, { -.16, -.06, .2, .28, "c8302c" }, { .06, -.08, .2, .26, "e8872a" }, { .24, -.1, .16, .2, "7a9a3a" } } }, { "a8c4d4", { { 0, -.32, 1, .36, "5a7a4a" }, { -.2, -.02, .4, .34, "7d8a98" }, { .2, .02, .3, .4, "8c98a4" }, { .2, .2, .12, .08, "f4f6f8" } } }, { "e4c89a", { { 0, -.25, 1, .5, "3a6a8a" }, { .1, -.02, .3, .08, "6a4426" }, { .1, .14, .02, .28, "6a4426" }, { .17, .14, .12, .2, "f4f1ea" } } }, { "2c3a34", { { 0, -.3, .2, .3, "d8d0c0" }, { -.12, .06, .18, .24, "e887a4" }, { .1, .1, .18, .24, "f4f0ea" }, { 0, .24, .16, .2, "d8485a" } } }, { "c8a8b8", { { 0, -.32, 1, .36, "6a7a5a" }, { -.2, .02, .12, .4, "a89a88" }, { .2, .02, .12, .4, "a89a88" }, { 0, -.06, .4, .24, "b8aa98" } } } }
	for k, q in { { -1.1, 8.57, 180 }, { 1.1, 8.57, 180 }, { -6.56, 3.9, 90 }, { -6.56, 7.1, 90 }, { 6.56, 7.1, -90 }, { -6.56, -3.3, 90 }, { 6.56, -3.3, -90 } } do local p = P[k % #P + 1] framed(loc(q[1], q[2], q[3], 1.63), 1.16, .82, p[1], p[2], "a8842e") end
	knight(loc(-5.75, 8.05, 180)) knight(loc(5.75, 8.05, 180)) for k, q in { { 3.8, 2.6, "c9a24a" }, { 3.6, 2.4, "7a2430" }, { 3.1, 1.9, "c9a24a" }, { 3, 1.8, "7a2430" } } do bit(CF(0, 0, 5), 0, .003 + k * .004, 0, q[1], .008, q[2], M.Fabric, q[3]) end
	for _, g in { 1, -1 } do banner(loc(g * 2.2, 8.58, 180, 3.75), .8, 1.1, g > 0 and "1f3a6a" or "7c1620", "d8a83c") end
end

-- ───── 屋上 ─────
do
	deco("Roof", CF())
	-- 電球の列。始まりのカメラがまん中（x 0、z 9.6）に来るので、左右に分ける
	for _, g in { 1, -1 } do
		for _, x in { 2.6, 7.2 } do pole(V(g * x, .4, 8.95), V(g * x, 3, 8.95), .03, M.Metal, "6a7076", FLAT) end local was = V(g * 2.6, 2.95, 8.95)
		for k = 1, 8 do local q = V(g * (2.6 + k * .575), 2.95 - .5 * (1 - (k / 4 - 1) ^ 2), 8.95) pole(was, q, .009, M.SmoothPlastic, "1c1c1e", FLAT) if k < 8 then ball(q - V(0, .1, 0), .055, M.Neon, ({ "ffd070", "ff8a7a", "8ad0ff", "a8f0a0" })[k % 4 + 1], FLAT) end was = q end
	end
	-- 室外機、水のタンク、物干し、花だん、ベンチ
	for k = 0, 2 do local a = loc(-6.98, 4.6 + k * 1.25, 90) bit(a, 0, .1, 0, .9, .1, .4, M.Metal, "6a7076") bit(a, 0, .66, 0, .96, 1.02, .38, M.Metal, "dcdfdc", SOLID) bar(a, V(-.12, .68, .19), V(-.12, .68, .205), .36, M.Metal, "3a3f44") bar(a, V(-.12, .68, .19), V(-.12, .68, .215), .1, M.Metal, "9aa0a4") for j = -2, 2 do bit(a, -.12, .68 + j * .13, .21, .7, .014, .01, M.Metal, "b4b9bc") end bit(a, .36, .68, .195, .14, .8, .01, M.Metal, "c4c8c6") end
	local t = loc(6.35, 7.95) for _, q in { { .42, .42 }, { .42, -.42 }, { -.42, .42 }, { -.42, -.42 } } do bar(t, V(q[1], 0, q[2]), V(q[1], .7, q[2]), .04, M.Metal, "6a7076") end bit(t, 0, .72, 0, 1.2, .06, 1.2, M.Metal, "6a7076", SOLID) bar(t, V(0, .75, 0), V(0, 1.95, 0), .56, M.SmoothPlastic, "c9d4d8", SOLID) for _, y in { .95, 1.35, 1.75 } do bar(t, V(0, y, 0), V(0, y + .05, 0), .575, M.SmoothPlastic, "b4c0c6") end bar(t, V(0, 1.95, 0), V(0, 2.05, 0), .3, M.SmoothPlastic, "9aa8ae") bar(t, V(.5, .1, .3), V(.5, 1.0, .3), .03, M.Metal, "8a9094")
	local l = loc(-3.9, 8.3) for _, x in { -1.4, 1.4 } do bar(l, V(x, 0, 0), V(x, 1.75, 0), .03, M.Metal, "c4c8cc") bit(l, x, .05, 0, .3, .1, .4, M.Concrete, "9a9c98") end bar(l, V(-1.55, 1.7, 0), V(1.55, 1.7, 0), .02, M.Metal, "d8dce0") for k, c in { "2a4fc8", "f0f0ec", "7a2438", "1f4a34" } do local x = -1.05 + (k - 1) * .68 bit(l, x, 1.36, .0, .42, .58, .04, M.Fabric, c, QUIET) for _, g in { 1, -1 } do box(V(.16, .3, .04), l * CF(x + g * .26, 1.5, 0) * A(0, 0, g * .5), M.Fabric, hex(c), QUIET) end end
	planter(loc(-6.95, 1.6, 90), 2.6, .62) bench(loc(1.2, 8.35, 180), 2) planter(loc(3.6, 8.5), 1.8, .62)
end

-- ───── 渋谷 ─────
do
	deco("Shibuya", "shibuya")
	-- 高架とぶつかる木は、MV のときだけ出す
	local fm = INMU:FindFirstChild("FmShibuya") or Instance.new("Folder") fm.Name, fm.Parent = "FmShibuya", INMU
	for _, p in INMU.MvShibuya:GetChildren() do if p:IsA("BasePart") and (p:IsA("MeshPart") or p.Material == M.Wood or p.Material == M.Grass) then local q = here:PointToObjectSpace(p.Position) / S if q.X > -9 and q.X < 10.5 and q.Z > -54 and q.Z < -44 and q.Y < 9 then p.Parent = fm end end end
	-- 奥の高架と、電車（走らせるのは mv/walk.luau）
	slab(-75, 5.9, -50.6, 75, 6.9, -46.2, M.Concrete, "a5a49e", QUIET) for _, z in { -46.36, -50.6 } do slab(-75, 6.9, z, 75, 7.85, z + .16, M.Concrete, "c6c3ba", FLAT) end for _, z in { -47, -50.3 } do slab(-75, 5.4, z, 75, 5.9, z + .5, M.Metal, "5f7d6d", FLAT) end
	for x = -69, 69, 11.5 do
		slab(x - .7, 0, -49.7, x + .7, 5.4, -47.1, M.Concrete, "b5b2a9", FLAT) slab(x - 1.1, 4.7, -50.4, x + 1.1, 5.4, -46.4, M.Concrete, "b5b2a9", FLAT)
		pole(V(x + 5, 6.9, -50.5), V(x + 5, 12.6, -50.5), .09, M.Metal, "5a6065", FLAT) slab(x + 4.94, 12.2, -50.5, x + 5.06, 12.32, -47.6, M.Metal, "5a6065", FLAT)
	end
	slab(-75, 11.95, -48.42, 75, 11.99, -48.38, M.Metal, "2e3033", FLAT) sign(loc(-4.5, -46.1, 0, 7.38), 9, .9, "INMU KING", "15171c", "f5c518") sign(loc(-13, -46.1, 0, 7.38), 5, .9, "渋谷", "f4f4f0", "2c7a4b")
	group "Train"
	for k = 0, 3 do
		local x = k * -13.4 slab(x - 13, 7.35, -49.75, x, 10.2, -47.05, M.Metal, "d3d7da") slab(x - 12.8, 10.2, -49.4, x - .2, 10.45, -47.4, M.Metal, "9ba1a6") slab(x - 12.6, 8.75, -47.05, x - .4, 9.65, -47, M.Glass, "1d242a") slab(x - 13, 8.15, -47.05, x, 8.45, -47, M.SmoothPlastic, "6aa84f")
		for d = 0, 3 do slab(x - 11.7 + d * 3.1, 7.5, -47.02, x - 10.4 + d * 3.1, 9.95, -46.96, M.Metal, "bcc2c6") slab(x - 11.5 + d * 3.1, 8.6, -46.97, x - 10.6 + d * 3.1, 9.6, -46.94, M.Glass, "1d242a") end slab(x - 8, 10.45, -49, x - 5, 10.75, -47.8, M.Metal, "8b9196") slab(x - 12, 6.95, -49.3, x - 1, 7.35, -47.5, M.Metal, "34383c")
	end
	slab(0, 8.5, -49.4, .05, 9.8, -47.4, M.Glass, "14191e") for _, z in { -49.2, -47.9 } do slab(0, 7.7, z, .06, 7.95, z + .3, M.Neon, "fff6dc") end close()
	-- からいていた左右とうしろをふさぐビル。左には、丸い塔
	for _, q in { { 41, 25, -100, 18, 12, 24, "c4c0b6", "46505a" }, { -55, 8, 92, 12, 10, 19, "bfb9ae", "4a535c" }, { -58, -16, 80, 12, 10, 22, "c9c7c2", "3d4650" }, { -45, 44, 130, 16, 12, 21, "b9bdc0", "434d57" }, { 60, 12, -90, 22, 10, 26, "bcb7ad", "414b55" }, { 24, 62, 200, 14, 10, 19, "cbc6bc", "48525c" }, { -7, 66, 176, 12, 10, 21, "bcc0c3", "3e4852" } } do block(loc(q[1], q[2], q[3]), table.unpack(q, 4)) end
	local x, z, r = -49, -4, 8 pole(V(x, 0, z), V(x, 30, z), r, M.SmoothPlastic, "cdd3d7", { Reflectance = .14 }) pole(V(x, 30, z), V(x, 31.6, z), r + .5, M.Metal, "e6e8ea", FLAT) pole(V(x, 31.6, z), V(x, 33.5, z), r - 2.4, M.Concrete, "a3a8ac", FLAT)
	for k = 1, 8 do pole(V(x, k * 3.4 + .1, z), V(x, k * 3.4 + .34, z), r + .1, M.Metal, "9aa2a8", FLAT) end pole(V(x, 0, z), V(x, 3.3, z), r + .15, M.SmoothPlastic, "2b2f35", FLAT) pole(V(x, 3.3, z), V(x, 3.7, z), r + .8, M.Metal, "dfe2e4", FLAT)
	sign(loc(x, z, 84) * CF(0, 18.5, r + .6), 4, 14, "KING", "f4f4f2", "d0142c") sign(loc(x, z, 84) * CF(0, 2.2, r + .3), 6, 1.2, "WELCOME", "d0142c", "ffffff")
	-- 店。足もとの面と、中に並べる { 横, はば, 名前, 板の色, 字の色, 日よけの色 }
	local R, L, N, C = loc(33.5, 1, -90) * CF(0, 0, 6.06), loc(-25, -35, 22), loc(17.5, -36), "ffffff"
	for _, q in { { -7.4, 4.7, "カメラ", "c8202c", C }, { -2.5, 4.7, "CAFE", "2f5d46", "f4e9cf", "2f5d46" }, { 2.4, 4.7, "ラーメン", "f2c230", "8c1010", "c8202c" }, { 7.3, 4.7, "古着", "2a2c33", "f2c9a0" } } do shop(R * CF(q[1], 0, 0), table.unpack(q, 2)) end
	for _, q in { { L * CF(-5.6, 0, 7.06), 5.4, "くすり", "1f8a4c", C, "1f8a4c" }, { L * CF(0, 0, 7.06), 5.4, "本", "1d3f7a", C }, { L * CF(5.6, 0, 7.06), 5.4, "ゲーム", "5a2a8c", "ffe14d", "5a2a8c" }, { L * A(0, PI / 2, 0) * CF(-3.4, 0, 8.56), 6, "靴", "e4e0d6", "2a2a2a", "c8702c" }, { L * A(0, PI / 2, 0) * CF(3.4, 0, 8.56), 6, "眼鏡", "20466e", C },
		{ loc(-46, 22, 95) * CF(-6, 0, 6.06), 5.8, "パン", "b5713a", "fff3d8", "b5713a" }, { loc(-46, 22, 95) * CF(0, 0, 6.06), 5.8, "花", "e887a4", C, "4f9a58" }, { loc(-46, 22, 95) * CF(6, 0, 6.06), 5.8, "楽器", "26262a", "f0c040" }, { loc(-22, 50, 160) * CF(-6, 0, 6.06), 5.8, "うどん", "1d3f7a", C, "1d3f7a" }, { loc(-22, 50, 160) * CF(0, 0, 6.06), 5.8, "文具", "e0572e", C }, { loc(-22, 50, 160) * CF(6, 0, 6.06), 5.8, "雑貨", "f0e6d2", "5a4632", "8a5fb0" },
		{ loc(38, 48, 215) * CF(-4, 0, 6.06), 7.6, "カラオケ", "d8203a", "fff04d" }, { loc(38, 48, 215) * CF(4, 0, 6.06), 7.6, "餃子", "c8202c", "fff3d8", "c8202c" }, { loc(41, 25, -100) * CF(-6, 0, 6.06), 5.8, "帽子", "3a5a4a", "f4e9cf", "3a5a4a" }, { loc(41, 25, -100) * CF(0, 0, 6.06), 5.8, "おもちゃ", "f2c230", "d0142c", "3f7fc0" }, { loc(41, 25, -100) * CF(6, 0, 6.06), 5.8, "和菓子", "f2ede0", "7a2a3a", "a8c08a" },
		{ loc(-10.5, -57, 6) * CF(-2.2, 0, 6.06), 4.2, "カレー", "e88a1a", "5a1a0a" }, { loc(-10.5, -57, 6) * CF(2.2, 0, 6.06), 4.2, "そば", "3a3028", "f4e9cf" } } do shop(q[1], q[2], q[3], q[4], q[5], q[6], true) end
	for _, q in { { -62, "洋服", "f4f4f2", "1a1a1a", "1a1a1a" }, { -40, "レコード", "d0142c", C }, { -18, "クレープ", "f6b8c8", "8a2a4a", "f07a9a" }, { 4, "時計", "1c2a44", "e8d08a" }, { 26, "寿司", "f4efe2", "b01820", "1d3f7a" } } do shop(N * A(0, math.rad(q[1]), 0) * CF(0, 0, 11.74), 4.2, q[2], q[3], q[4], q[5], true) end
	-- 縦の看板と、通りにつき出した看板
	for _, q in { { L * CF(-7.6, 11.5, 7.4), 1.5, 9, "カラオケ", "d8203a", C }, { L * CF(1.3, 8.6, 7.4), 1.5, 7.6, "ラーメン", "f2c230", "a01010" }, { L * CF(3.1, 8.6, 7.4), 1.5, 7.6, "古着屋", "26262a", "f2c9a0" }, { L * CF(7.4, 8.6, 7.4), 1.4, 7, "くすり", "1f8a4c", C }, { L * A(0, PI / 2, 0) * CF(5.6, 9, 8.9), 1.5, 8, "眼鏡", "20466e", C },
		{ R * CF(-3.9, 8.5, .3), 1.5, 8, "カメラ", "c8202c", C }, { R * CF(9.0, 9.5, .3), 1.5, 9, "喫茶店", "3a2a1e", "f4e2b8" }, { N * A(0, .05, 0) * CF(0, 9.5, 12.0), 1.7, 9, "レコード", "d0142c", C }, { N * A(0, .62, 0) * CF(0, 9.5, 12.0), 1.7, 8, "寿司", "1d3f7a", C }, { loc(-46, 22, 95) * CF(-1.5, 9, 6.4), 1.5, 7, "楽器", "26262a", "f0c040" },
		{ loc(-22, 50, 160) * CF(7.4, 10, 6.4), 1.5, 8, "うどん", "1d3f7a", C }, { loc(38, 48, 215) * CF(-6.4, 10, 6.4), 1.5, 9, "カラオケ", "d8203a", "fff04d" }, { loc(41, 25, -100) * CF(-7.6, 10.5, 6.4), 1.6, 9, "おもちゃ", "f2c230", "d0142c" }, { loc(41, 25, -100) * CF(2, 13, 6.4), 11, 6, "SALE", "d0142c", C }, { loc(-45, 44, 130) * CF(0, 12, 6.4), 9, 5, "OPEN", "1d3f7a", "ffe14d" } } do sign(table.unpack(q)) end
	for _, q in { { R * CF(-9.75, 7.6, .85), "カメラ", "c8202c", C }, { R * CF(9.75, 7.6, .85), "古着屋", "26262a", "f2c9a0" }, { L * CF(8.3, 13.5, 8), "本", "1d3f7a", C }, { loc(-46, 22, 95) * CF(-8.8, 8, 6.9), "パン", "b5713a", "fff3d8" }, { loc(38, 48, 215) * CF(7.8, 8, 6.9), "餃子", "c8202c", "fff3d8" } } do sign(q[1] * A(0, PI / 2, 0), 1.4, 5.4, q[2], q[3], q[4], true) end
	-- 駅
	local e = loc(7, 45, 180) bit(e, 0, 4.6, -6, 36, 9.2, 6, M.Concrete, "d5d0c4", SOLID) bit(e, 0, 6.8, -1.5, 17, 4.8, 3, M.Concrete, "d5d0c4", SOLID) bit(e, 0, 9.4, -4.4, 37, .5, 9.8, M.Metal, "9aa0a4") bit(e, 0, 2.2, -2.96, 17, 4.4, .06, M.SmoothPlastic, "f0e7d4")
	for _, g in { 1, -1 } do
		bit(e, g * 13.25, 4.6, -1.5, 9.5, 9.2, 3, M.Concrete, "d5d0c4", SOLID) bit(e, g * 13.25, 6.6, .03, 8.2, 1.9, .06, M.Glass, "35434f", SHINE) for k = -2, 2 do bit(e, g * 13.25 + k * 1.64, 6.6, .06, .12, 1.9, .06, M.Metal, "e8e8e4") end bit(e, g * 4.2, 4.36, -1.4, 6, .06, .3, M.Neon, "fff2d6") for _, k in { 3.4, 9.4 } do bar(e, V(g * k, 0, 2.1), V(g * k, 4.3, 2.1), .11, M.Metal, "c4c8cb", SOLID) end
	end
	for k = -4, 4 do bit(e, k * 1.8, .55, -1.5, .3, 1.1, 1.7, M.Metal, "c9ced2") bit(e, k * 1.8, 1.12, -1.2, .2, .04, .5, M.Neon, k % 2 == 0 and "3ad07a" or "ff5a4a") end
	bit(e, 0, 4.45, 1, 21, .24, 2.8, M.Metal, "eceeef", QUIET) sign(e * CF(0, 11.2, .1), 12, 2.6, "渋谷駅", "f3f1ea", "1c1c1e") for k = -2, 2 do bit(e, k * 2.6, 9.9, -.1, .14, .6, .14, M.Metal, "3a3d42") end bit(e, 0, 7, .03, 14, 1.6, .06, M.Glass, "35434f", SHINE) sign(e * CF(0, 3.55, -2.88), 9, .8, "きっぷうりば", "1f6b3f", C) bar(e, V(7.2, 7.1, 0), V(7.2, 7.1, .14), 1, M.SmoothPlastic, "f7f7f3") bar(e, V(7.2, 7.1, 0), V(7.2, 7.1, .1), 1.1, M.Metal, "3a3d42") bit(e, 7.2, 7.4, .17, .08, .7, .03, M.SmoothPlastic, "1a1a1a") bit(e, 7.45, 7.1, .17, .55, .08, .03, M.SmoothPlastic, "1a1a1a")
	shop(e * CF(-13.2, 0, .02), 7.6, "おみやげ", "d8483e", "fff3d8", "d8483e", true) shop(e * CF(13.2, 0, .02), 7.6, "駅そば", "3a3028", "f4e9cf", "1d3f7a", true)
	-- 歩道と、黄色い点字ブロック、停止線
	slab(-13, 0, 29.5, 26, .08, 45, M.Pavement, "c8c1b3", SOLID) slab(-13, .08, 30.2, 26, .095, 30.5, M.SmoothPlastic, "e2b93b", FLAT) slab(6.8, .08, 30.5, 7.1, .095, 43, M.SmoothPlastic, "e2b93b", FLAT) slab(-13, 0, 29.3, 26, .11, 29.5, M.Concrete, "dddad2", SOLID)
	slab(22.2, 0, -13, 27.5, .08, 13, M.Pavement, "c3bcae", SOLID) slab(22, 0, -13, 22.2, .11, 13, M.Concrete, "dddad2", SOLID) slab(23.6, .08, -13, 23.9, .095, 13, M.SmoothPlastic, "e2b93b", FLAT) slab(-40, 0, -11, -33, .1, 31, M.Pavement, "c3bcae", SOLID)
	for _, q in { { -20, 1, 24, -4.4, 26 }, { 18, -17, -58, -4.4, 20 }, { 13, 21, 74, -4.4, 22 }, { -12, -23, 66, 4.4, 18 } } do bit(loc(q[1], q[2], q[3]), q[4], .006, 0, .42, .012, q[5], M.Concrete, "e2e2de") end for k = 0, 3 do slab(-40 + k * 3.4, 0, -13.1, -38 + k * 3.4, .012, -12.9, M.Concrete, "e2e2de", FLAT) end
	for _, q in { { 22.8, -11, -90 }, { 22.8, 1, -90 }, { 22.8, 12.2, -90 }, { -11.5, 30.9, 180 }, { 12.5, 30.9, 180 }, { 25, 30.9, 180 }, { -33.6, -9, 90 }, { -33.6, 4, 90 }, { -33.6, 17, 90 } } do post(loc(q[1], q[2], q[3]), "渋谷", q[2] > 30 and "2c7a4b" or "c8102e") end
	for _, q in { { -9.5, 3.4 }, { -3.2, 3.4 }, { 4.4, 3.4 }, { 9.8, 3.4 } } do bit(loc(22.35, q[1], 90), 0, .78, 0, q[2], .07, .07, M.Metal, "e8e8e4", SOLID) bit(loc(22.35, q[1], 90), 0, .45, 0, q[2], .07, .07, M.Metal, "e8e8e4", SOLID) for _, g in { 1, 0, -1 } do bit(loc(22.35, q[1], 90), g * (q[2] / 2 - .05), .42, 0, .09, .84, .09, M.Metal, "e8e8e4", SOLID) end end
	planter(loc(26.4, -11.6, 90), 2.2, .8) planter(loc(26.4, 12, 90), 1.6, .8) bike(loc(24.9, 5.4, 100), "c8202c") bike(loc(25.0, 6.1, 96), "3f7fc0") bike(loc(24.9, 6.8, 104), "e6e6e2") bench(loc(24.9, -4.6, -90), 1.8) for k = 0, 1 do bit(loc(24.9, -6.6 - k * .5, -90), 0, .4, 0, .44, .8, .44, M.Metal, k == 0 and "3a6ea8" or "4f9a58", SOLID) end
	for _, q in { { -9.7, "渋谷駅前" }, { 9.7, "交差点" } } do sign(loc(q[1], q[1] < 0 and -19.8 or -20.8, 0, 4.9), 2, .56, q[2], "1c4f9c", C) end
	-- 駅前。犬の像、地下鉄の入口（工事中）、タクシーとバス
	local d = loc(-7.4, 32.4, 180) local iron = { Reflectance = .06, CanCollide = false, CanQuery = false } bit(d, 0, .6, 0, 1.4, 1.04, 2, M.Marble, "8d8a84", SOLID) bit(d, 0, 1.15, 0, 1.5, .08, 2.1, M.Marble, "a8a59e") box(V(.52, 1.05, .56), d * CF(0, 1.78, .2) * A(-.24, 0, 0), M.Metal, hex "6a5a44", iron) ball(d * V(0, 1.5, -.2), .37, M.Metal, "6a5a44", iron)
	box(V(.46, .44, .46), d * CF(0, 2.44, .38), M.Metal, hex "6f5f48", iron) box(V(.24, .22, .28), d * CF(0, 2.36, .72), M.Metal, hex "6f5f48", iron) ball(d * V(0, 2.44, .86), .05, M.Metal, "2a241c", iron) for _, g in { 1, -1 } do wedge(V(.14, .22, .1), d * CF(g * .15, 2.75, .34), M.Metal, "6a5a44", iron) bar(d, V(g * .17, 1.2, .56), V(g * .16, 1.95, .44), .085, M.Metal, "6a5a44", iron) bit(d, g * .17, 1.24, .66, .17, .11, .24, M.Metal, "6a5a44", iron) bit(d, g * .3, 1.28, .05, .18, .2, .5, M.Metal, "6a5a44", iron) end sign(d * CF(0, .62, 1.02), .9, .4, "待ち合わせ", "3a3630", "e8d9a8")
	for _, q in { { -4.4, 33.2 }, { 1.6, 33.2 } } do bench(loc(q[1], q[2], 180), 2) end planter(loc(-11.2, 33.4, 90), 3, 1) planter(loc(4.4, 34.4), 2.6, 1)
	local g = loc(18, 32.2, 180) for _, k in { 1, -1 } do bit(g, k * 1.6, 1.2, -1.6, .16, 2.4, 4, M.Concrete, "cfd3d6", SOLID) end bit(g, 0, 1.2, -3.6, 3.3, 2.4, .16, M.Concrete, "cfd3d6", SOLID) bit(g, 0, 2.5, -1.4, 3.8, .16, 5, M.Metal, "2f62a0", SOLID) bit(g, 0, 1.2, -.9, 3.1, 2.4, .06, M.SmoothPlastic, "0c0d0f", SOLID) sign(g * CF(0, 2.05, 1.02), 3.4, .64, "地下鉄", "1d4f91", C)
	for k = 0, 2 do bit(g, 0, .12 + k * .16, -.5 - k * .12, 3, .1, .1, M.Metal, "6a6e72") end bit(g, 0, .75, .3, 2.6, .4, .06, M.SmoothPlastic, "f2c230", SOLID) sign(g * CF(0, .75, .36), 2.4, .36, "工事中", "f2c230", "1a1a1a") for _, k in { 1, -1 } do bit(g, k * 1.1, .38, .3, .06, .76, .3, M.Metal, "3a3d42") end
	ride(loc(-17.5, 30, 180), "f2c12e", "TAXI") ride(loc(-17.5, 35.4, 180), "20242c", "TAXI") ride(loc(-37, -14.5, 90), "b8c2c8") ride(loc(-43, -14.5, 90), "8c1c24") bus(loc(30.9, 20, 180), "c8402f", "渋谷駅") bus(loc(-31, 38, 150), "2c7a4b", "王道銀行")
	vend(loc(24.6, 44.6, 180), "c8202c") vend(loc(23.4, 44.6, 180), "2a5fa8")
end

-- ───── 王道銀行 ─────
do
	deco("Bank", "bank") local C = "ffffff"
	-- 左に、石造りの正面
	local f = loc(-17, 3, 90) bit(f, 0, 5.4, -9, 22, 10.8, 14, M.Limestone, "d6ccb8", SOLID) for k = 0, 2 do bit(f, 0, .09 + k * .18, -.5 - k * .2, 20.6, .18, 3.4 - k * .4, M.Limestone, vary("e3dccd", .012), SOLID) end
	for k = 0, 5 do local x = -8.5 + k * 3.4 bit(f, x, .68, -.75, 1.15, .28, 1.15, M.Limestone, "e9e2d3", SOLID) bar(f, V(x, .82, -.75), V(x, 7, -.75), .44, M.Limestone, "e9e2d3", SOLID) bit(f, x, 7.1, -.75, 1.12, .3, 1.12, M.Limestone, "efe9db") for a = 0, 3 do bit(f * CF(x, 3.9, -.75) * A(0, a * PI / 4, 0), 0, 0, 0, .06, 6, .92, M.Limestone, "d8d0bf") end end
	bit(f, 0, 7.9, -1, 20.2, 1.3, 2.3, M.Limestone, "ded4c1") bit(f, 0, 8.66, -.95, 21, .24, 2.7, M.Limestone, "efe9db") for _, g in { 1, -1 } do wedge(V(2.3, 2.5, 10.3), f * CF(g * 5.15, 10.02, -.95) * A(0, g * PI / 2, 0), M.Limestone, "ded4c1", QUIET) box(V(2.6, .2, 10.7), f * CF(g * 5.15, 10.14, -.95) * A(0, g * PI / 2, 0) * A(.238, 0, 0), M.Limestone, hex "efe9db", FLAT) end
	sign(f * CF(0, 7.9, .16), 8.6, 1.1, "王道銀行", "ded4c1", "5a3d14") bar(f, V(0, 9.8, .18), V(0, 9.8, .3), .8, M.Metal, "d8a83c") sign(f * CF(0, 9.8, .28), .95, .95, "王", "d8a83c", "5a3d14")
	for k = 0, 4 do local x = -6.8 + k * 3.4 bit(f, x, 3.35, -1.98, k == 2 and 2.7 or 2, k == 2 and 5 or 4.2, .06, M.Limestone, "efe9db") if k == 2 then for _, g in { 1, -1 } do bit(f, x + g * .58, 2.7, -1.94, 1.1, 4.2, .08, M.Metal, "7a5626", { Reflectance = .1, CastShadow = false }) for j = 0, 2 do bit(f, x + g * .58, 1.4 + j * 1.3, -1.89, .8, 1, .04, M.Metal, "8f6a34") end ball(f * V(x + g * .12, 2.6, -1.84), .07, M.Metal, "e8c86a", FLAT) end else bit(f, x, 3.35, -1.94, 1.7, 3.9, .06, M.Glass, "28323c", SHINE) for j = -1, 1 do bit(f, x, 3.35 + j * 1, -1.9, 1.7, .05, .04, M.Metal, "8a7a58") end bit(f, x, 3.35, -1.9, .05, 3.9, .04, M.Metal, "8a7a58") end end
	for _, g in { 1, -1 } do lion(f * CF(g * 3.3, 0, 2.3)) bar(f, V(g * 10.2, 0, 1.6), V(g * 10.2, 3, 1.6), .08, M.Metal, "2c2f33", SOLID) ball(f * V(g * 10.2, 3.2, 1.6), .26, M.Neon, "fff0cc", FLAT) end
	-- 右とうしろの街。うしろには道
	for _, q in { { 26, -8, -90, 12, 12, 14, "cbb9a2", "4a4038" }, { 26, 6, -90, 14, 12, 19, "c4c8ca", "3e4852" }, { 38, -21, -90, 14, 10, 17, "bdb8ae", "46505a" }, { -30, -23, 60, 16, 12, 18, "c6c2b8", "414b55" }, { -30, 35, 180, 16, 12, 20, "c9c5bb", "46505a" }, { -13, 35, 180, 15, 12, 27, "b8bcbf", "3c4650" }, { 3, 35, 180, 14, 12, 16, "cdb79c", "4a4038" }, { 18, 35, 180, 14, 12, 23, "c2beb4", "434d57" }, { 34, 35, 180, 15, 12, 15, "bfc3c6", "3e4852" }, { -62, 22, 90, 34, 10, 22, "c2beb4", "434d57" }, { 62, 22, -90, 34, 10, 24, "b8bcbf", "3c4650" } } do block(loc(q[1], q[2], q[3]), table.unpack(q, 4)) end
	for _, q in { { -3, 5.6, "CAFE", "2f5d46", "f4e9cf", "2f5d46" }, { 3, 5.6, "花", "e887a4", C, "4f9a58" } } do shop(loc(26, -8, -90) * CF(q[1], 0, 6.06), table.unpack(q, 2)) end for _, q in { { -4.6, 4.4, "本", "1d3f7a", C }, { 0, 4.4, "パン", "b5713a", "fff3d8", "b5713a" }, { 4.6, 4.4, "時計", "1c2a44", "e8d08a" } } do shop(loc(26, 6, -90) * CF(q[1], 0, 6.06), table.unpack(q, 2)) end
	for _, q in { { -13, -5, 4.6, "郵便", "d0142c", C }, { -13, 0, 4.6, "花", "e887a4", C, "4f9a58" }, { -13, 5, 4.6, "靴", "e4e0d6", "2a2a2a", "c8702c" }, { 3, -3.4, 6.4, "そば", "3a3028", "f4e9cf", "1d3f7a" }, { 3, 3.4, 6.4, "ケーキ", "f6b8c8", "8a2a4a", "f07a9a" }, { 18, -3.4, 6.4, "くすり", "1f8a4c", C, "1f8a4c" }, { 18, 3.4, 6.4, "文具", "e0572e", C } } do shop(loc(q[1], 35, 180) * CF(q[2], 0, 6.06), q[3], q[4], q[5], q[6], q[7], true) end
	for _, q in { { loc(26, 6, -90) * CF(-5.6, 9, 6.4), 1.5, 8, "本", "1d3f7a", C }, { loc(-13, 35, 180) * CF(-6, 11, 6.4), 1.5, 9, "王道通り", "f2c230", "5a1a0a" }, { loc(18, 35, 180) * CF(5.6, 9, 6.4), 1.5, 7, "くすり", "1f8a4c", C }, { loc(3, 35, 180) * CF(0, 11, 6.4), 7, 3, "INMU KING", "15171c", "f5c518" } } do sign(table.unpack(q)) end
	slab(-57, 0, 17.6, 57, .014, 25.4, M.Asphalt, "3e4044", FLAT) for _, z in { 17.4, 25.4 } do slab(-57, 0, z, 57, .12, z + .2, M.Concrete, "dddad2", QUIET) end slab(-57, 0, 25.6, 57, .1, 29, M.Pavement, "c3bcae", QUIET) for k = -13, 13 do if math.abs(k * 4 - 1) > 5 then slab(k * 4 - 1, .014, 21.42, k * 4 + 1, .02, 21.58, M.Concrete, "e2e2de", FLAT) end end for k = 0, 7 do slab(-1.5, .014, 17.9 + k * .95, 4.5, .022, 18.4 + k * .95, M.Concrete, "e2e2de", FLAT) end
	ride(loc(-9, 19.4, 90), "f2c12e", "TAXI") ride(loc(11, 23.4, -90), "b8c2c8") ride(loc(-27, 23.4, -90), "8c1c24") bus(loc(24, 19.4, 90), "2c7a4b", "渋谷駅") for _, x in { -12, 9, 20 } do tree(x, 27, 6.5, 2.4, .1) end
	for _, q in { { -9.5, 16.6, 180 }, { 7, 16.6, 180 }, { 17.4, 14.4, 200 }, { 17.6, -6.8, -90 }, { -13.8, -7, 90 } } do post(loc(q[1], q[2], q[3]), "王道", "d79a1c") end
	-- 広場。噴水、パラソルの席、ベンチ、花だん、旗
	for _, q in { { 0, .55, 2.7, "cfc8ba" }, { .55, 1.7, .28, "cfc8ba" }, { 1.7, 1.9, 1.15, "d8d1c3" }, { 1.9, 2.55, .15, "cfc8ba" }, { 2.55, 2.68, .55, "d8d1c3" } } do pole(V(12, q[1], 4), V(12, q[2], 4), q[3], M.Limestone, q[4], SOLID) end for _, q in { { .5, .57, 2.45 }, { 1.86, 1.92, 1.02 } } do pole(V(12, q[1], 4), V(12, q[2], 4), q[3], M.Glass, "6fb3cf", { Reflectance = .3, CastShadow = false, CanCollide = false }) end
	do local p = box(V(.3, .05, .3), CF(12, 2.7, 4), M.Glass, hex "6fb3cf", FLAT) local w = Instance.new("ParticleEmitter") w.Rate, w.Lifetime, w.Speed, w.SpreadAngle, w.Acceleration, w.LightInfluence = 70, NumberRange.new(1, 1.2), NumberRange.new(9, 12), Vector2.new(16, 16), V(0, -26, 0), 1 w.Texture, w.Color, w.Size, w.Transparency = "rbxasset://textures/particles/smoke_main.dds", ColorSequence.new(hex "e4f4fb"), NumberSequence.new(.5, .9), NumberSequence.new({ NumberSequenceKeypoint.new(0, .35), NumberSequenceKeypoint.new(1, 1) }) w.Parent = p end
	for _, q in { { 16.3, -5.4, "d8483e" }, { 16.3, -2.2, "f4f1ea" }, { 13.4, -4.0, "3f7fc0" } } do local a = loc(q[1], q[2]) bar(a, V(0, 0, 0), V(0, 2.5, 0), .035, M.Metal, "e8e8e4") bar(a, V(0, 2.3, 0), V(0, 2.38, 0), 1.25, M.Fabric, q[3], QUIET) bar(a, V(0, 2.38, 0), V(0, 2.5, 0), .75, M.Fabric, q[3]) bar(a, V(0, .7, 0), V(0, .74, 0), .42, M.Wood, "a97c50", SOLID) bar(a, V(0, 0, 0), V(0, .04, 0), .3, M.Metal, "3a3d42") for k = 0, 2 do local b = a * A(0, k * 2.1 + .6, 0) bit(b, 0, .44, .85, .4, .05, .4, M.WoodPlanks, "8a5f3a") bit(b, 0, .7, 1.04, .4, .45, .04, M.WoodPlanks, "8a5f3a") bit(b, 0, .22, .85, .3, .44, .3, M.Metal, "3a3d42", { Transparency = .4, CastShadow = false, CanCollide = false }) end end
	bench(loc(8.2, 4, 90), 2) bench(loc(12, 8.4), 2) bench(loc(-11.5, 11, 135), 2) bench(loc(-11.5, -5.4, 45), 2) planter(loc(-8.6, 14.2), 4, 1.1, "cfc8ba") planter(loc(9.4, 14.2), 4, 1.1, "cfc8ba") bike(loc(17.4, 9.4, 80), "c8202c") bike(loc(17.4, 10.1, 84), "e6e6e2") bit(loc(17.3, 11.8, -90), 0, .4, 0, .44, .8, .44, M.Metal, "4f9a58", SOLID)
	for k, c in { "f2c230", "f4f4f0", "1d3f7a" } do local x = -14 + k * 1.5 pole(V(x, 0, -7), V(x, 7.6, -7), .05, M.Metal, "d8dade", SOLID) for j = 0, 3 do box(V(.42, 1, .03), CF(x + .26 + j * .41, 7, -7 + sin(j * 1.5) * .08) * A(0, cos(j * 1.5) * .3, 0), M.Fabric, hex(c), FLAT) end end
	local t = loc(5.4, 11.6, 200) bar(t, V(0, 0, 0), V(0, 3.2, 0), .07, M.Metal, "2c2f33", SOLID) bar(t, V(0, 3.5, -.1), V(0, 3.5, .1), .42, M.Metal, "2c2f33") for _, g in { 1, -1 } do bar(t, V(0, 3.5, g * .08), V(0, 3.5, g * .12), .37, M.SmoothPlastic, "f7f7f3") bit(t, 0, 3.62, g * .13, .035, .26, .02, M.SmoothPlastic, "1a1a1a") bit(t, g * .08, 3.5, g * .13, .2, .035, .02, M.SmoothPlastic, "1a1a1a") end
end

-- ───── 裏道 ─────
do
	deco("Lane", "lane")
	-- うしろの突き当たり。横の道をはさんで、塀と家並み
	slab(-34, 0, 14, 34, 1.5, 14.2, M.Concrete, "a9aaa6", QUIET) slab(-34, 1.5, 13.94, 34, 1.6, 14.26, M.Concrete, "c0c0bb", FLAT) for k = -13, 13 do slab(k * 2.5 - .03, 0, 13.97, k * 2.5 + .03, 1.5, 14, M.Concrete, "8b8c88", FLAT) end slab(-34, 0, 13.1, 34, .05, 13.3, M.Concrete, "d6d6d0", FLAT) slab(-34, 0, 9.1, 34, .012, 9.25, M.Concrete, "dededa", FLAT)
	for _, q in { { -24, 21, 182, 9, 8, 5.6, "cfc6b4", "4a4f58" }, { -13, 20.5, 178, 8, 8, 5.8, "b9c0c4", "3a3f46" }, { -3, 21, 180, 8.6, 8, 5.5, "ddd6c8", "6a4a3c" }, { 7, 20.5, 183, 8, 8, 6, "c4b8a4", "3f444c" }, { 17.5, 21, 178, 9, 8, 5.6, "d2d4d2", "4a4f58" }, { 28, 20.5, 180, 8, 8, 5.8, "c9bfae", "5a4238" } } do casa(loc(q[1], q[2], q[3]), table.unpack(q, 4)) end
	for k = 0, 9 do bush(V(-27 + k * 6 + sin(k * 7) * 1.5, 1.9, 15.4), 1.5 + .4 * sin(k * 3)) end tree(-8, 15.8, 6, 2.2) tree(12.5, 15.8, 6.6, 2.4)
	for _, x in { -11, 5.4, 22 } do pole(V(x, 0, 12.7), V(x, 8, 12.7), .15, M.Concrete, "9b9c99") slab(x - .9, 7.2, 12.62, x + .9, 7.32, 12.78, M.Metal, "6a6e72", FLAT) end for _, q in { { 7.4, 12.3 }, { 7.4, 13.1 }, { 6.7, 12.7 } } do slab(-34, q[1], q[2] - .012, 34, q[1] + .024, q[2] + .012, M.SmoothPlastic, "1c1c1e", FLAT) end
	pole(V(5.4, 6.0, 12.4), V(5.4, 6.8, 12.4), .24, M.Metal, "8a8f94", FLAT) ride(loc(-9.5, 11.4, 90), "dfe3e6")
	-- カーブミラー、自動販売機、ごみ置き場、植木ばち、掲示板、道の字
	local m = loc(-1.75, 7.2, 160) bar(m, V(0, 0, 0), V(0, 2.9, 0), .045, M.Metal, "e8791e") bar(m, V(0, 2.7, .03), V(0, 2.7, .1), .4, M.SmoothPlastic, "e8791e") bar(m, V(0, 2.7, .1), V(0, 2.7, .13), .34, M.Glass, "9fb4c0", { Reflectance = .7, CastShadow = false, CanCollide = false })
	vend(loc(-1.27, -.9, 90), "c8202c") vend(loc(-1.27, .15, 90), "e6e8ea") bit(loc(-1.62, 1.0, 90), 0, .38, 0, .5, .76, .42, M.Metal, "3a6ea8", SOLID)
	for k = 0, 3 do local a = loc(-1.72, 3 + k * .62) bar(a, V(0, 0, 0), V(0, .3, 0), .17, M.Slate, k % 2 == 0 and "a8623c" or "8a8f94") bush(a * V(0, .5, 0), .5) end
	for _, q in { { 1.98, 3.6, .24, "9aa6b0" }, { 1.9, 4.1, .2, "a8b0b6" }, { 2.0, 4.6, .25, "8e99a3" } } do local c, r = V(q[1] + .3, q[3] * .8, q[2]), q[3] ball(c, r, M.SmoothPlastic, q[4], FLAT) bar(CF(c), V(0, r * .85, 0), V(0, r * 1.25, 0), r * .2, M.SmoothPlastic, q[4], FLAT) ball(c + V(0, r * 1.35, 0), r * .36, M.SmoothPlastic, q[4], FLAT) end sign(loc(2.72, 4.1, -90, 1.35), .9, .5, "ごみは朝に", "f4f4f0", "1d3f7a")
	local b = loc(2.74, .4, -90, 1.6) bit(b, 0, 0, .02, 1.9, 1.2, .06, M.Metal, "8a8f94") bit(b, 0, 0, .06, 1.76, 1.06, .02, M.SmoothPlastic, "3f6a4c") for _, q in { { -.55, .16, .5, .62, "f4f1ea" }, { .02, .2, .44, .56, "f6e8a8" }, { .55, .1, .46, .68, "dfeaf4" }, { .05, -.34, .4, .28, "f4d4d0" } } do bit(b, q[1], q[2], .08, q[3], q[4], .01, M.SmoothPlastic, q[5]) for k = 0, 2 do bit(b, q[1], q[2] + q[4] * (.28 - k * .2), .088, q[3] * .7, .035, .006, M.SmoothPlastic, "5a5f66") end end
	do local p = box(V(4.4, .01, 2.6), CF(.5, .012, -1.6) * A(0, -PI / 2, 0), M.SmoothPlastic, WHITE, { Transparency = 1, CanCollide = false, CanQuery = false, CastShadow = false }) local t = label(p, Enum.NormalId.Top, "止\nま\nれ", "e8e8e4", JP) t.Parent.PixelsPerStud = 18 t.TextTransparency = .12 end
	sign(CF(4.0, 5.7, -11.2), .95, 4.2, "クリーニング", "2a5fa8", "ffffff", true) sign(CF(-4.0, 4.6, -5.4), .9, 2.6, "そろばん", "f4f1ea", "a01010", true)
	for k = 0, 2 do local z = -4 - k * 14 bar(loc(3.4, z), V(0, 5.2, 0), V(-1, 5.5, 0), .035, M.Metal, "8a8f94") bit(loc(2.3, z), 0, 5.5, 0, .6, .09, .24, M.Metal, "c9cdd1") bit(loc(2.3, z), 0, 5.44, 0, .5, .03, .18, M.Neon, "f4faff") pole(V(3.1, 6.1, z), V(3.1, 6.9, z), .24, M.Metal, "8a8f94", FLAT) end
	-- 塀の上のねこ
	local c = loc(-2.05, 1.9, 100, 2.02) local fur = "1a1a1c" bit(c, 0, .13, -.02, .15, .16, .36, M.Fabric, fur) ball(c * V(0, .3, .2), .1, M.Fabric, fur, FLAT) for _, g in { 1, -1 } do wedge(V(.05, .08, .04), c * CF(g * .055, .41, .19), M.Fabric, fur, FLAT) ball(c * V(g * .04, .32, .29), .017, M.Neon, "f0d040", FLAT) bit(c, g * .05, .04, .12, .045, .1, .06, M.Fabric, fur) end bar(c, V(0, .12, -.18), V(.02, -.22, -.26), .022, M.Fabric, fur)
end

-- ───── 石の街 ─────
do
	deco("Jeru", "jeru")
	-- 通りの上に渡した日よけの布。まん中が少したれる
	for k, c in { "b5533c", "d9c49a", "3f6f8f", "c98a3a", "8a3a44" } do local z = 1.6 - k * 4.4 for j = -3, 3 do local x, y = j * 1.52, 5.7 - (1 - (j / 3.4) ^ 2) * .55 box(V(1.56, .04, 2.1), CF(x, y, z) * A(0, 0, j * .105), M.Fabric, vary(c, .02), QUIET) end for _, g in { 1, -1 } do for _, d in { .98, -.98 } do beam(V(g * 4.5, 5.55, z + d), V(g * 5.35, 5.95, z + d), .03, .03, M.Fabric, "8a7a5c", FLAT) end end end
	-- 壁のランタン
	for k = 0, 6 do local g = k % 2 == 0 and 1 or -1 local a = loc(g * 5.3, 5 - k * 3.6, -g * 90, 3.1) bit(a, 0, .3, .22, .04, .04, .44, M.Metal, "2a2420") bit(a, 0, .02, .42, .2, .3, .2, M.Glass, "ffc46a", { Transparency = .25, CastShadow = false, CanCollide = false }) bit(a, 0, .0, .42, .09, .16, .09, M.Neon, "ffb040") bit(a, 0, .2, .42, .26, .05, .26, M.Metal, "2a2420") bit(a, 0, -.15, .42, .24, .04, .24, M.Metal, "2a2420") end
	glow(V(4.6, 3, 5), 6, .7, "ffb060", { Shadows = false }) glow(V(-4.6, 3, 1.4), 6, .5, "ffb060", { Shadows = false })
	-- 屋台。くだものと、つぼ、じゅうたん
	for _, g in { 1, -1 } do
		local a = loc(g * 4.55, 5.6, -g * 90) bit(a, 0, .42, 0, 2, .84, 1, M.WoodPlanks, "8a623c", SOLID) for _, q in { { -.95, .45 }, { .95, .45 }, { -.95, -.45 }, { .95, -.45 } } do bar(a, V(q[1], 0, q[2]), V(q[1], 2.4, q[2]), .035, M.Wood, "5a3f28") end for k = 0, 4 do box(V(.42, .04, 1.5), a * CF(-.84 + k * .42, 2.42, .1) * A(.18, 0, 0), M.Fabric, hex(k % 2 == 0 and (g > 0 and "b5402c" or "2f6a7a") or "ece2c8"), QUIET) end
		for k = 0, 2 do box(V(.58, .16, .8), a * CF(-.64 + k * .64, .95, .02) * A(.25, 0, 0), M.Wood, hex "6a4a2c", FLAT) for j = 0, 5 do ball(a * V(-.8 + k * .64 + j % 2 * .3, 1.08 - (j // 2) * .06, -.2 + (j // 2) * .24), .11, M.SmoothPlastic, (g > 0 and { "e8872a", "c8302c", "d8c23a" } or { "7a9a3a", "e8b23a", "7a2a4a" })[k + 1], FLAT) end end
	end
	for _, q in { { -4.9, 6.75, .3 }, { 3.3, 6.7, .26 }, { -3.2, 6.7, .22 }, { 4.95, -10.6, .32 }, { 4.7, -11.3, .22 }, { -4.95, -12.4, .3 }, { -4.7, -13, .2 }, { 4.95, -16, .3 }, { -4.95, -17.4, .28 } } do local a = loc(q[1], q[2]) bar(a, V(0, 0, 0), V(0, q[3] * 1.5, 0), q[3], M.Slate, vary("a8653f", .03)) ball(a * V(0, q[3] * 1.5, 0), q[3], M.Slate, "a8653f", FLAT) bar(a, V(0, q[3] * 2.2, 0), V(0, q[3] * 2.8, 0), q[3] * .5, M.Slate, "8f5232") end
	for _, q in { { -2.2, "8a2a30", "d8b06a" }, { 2.2, "2f5a7a", "e4d3a4" } } do local a = loc(q[1], 6.94, 180, 2.1) bit(a, 0, 0, .03, 1.5, 2.4, .04, M.Fabric, q[2]) bit(a, 0, 0, .055, 1.2, 2.1, .02, M.Fabric, q[3]) bit(a, 0, 0, .07, 1.04, 1.94, .02, M.Fabric, q[2]) for k = -2, 2 do box(V(.34, .34, .02), a * CF(0, k * .4, .085) * A(0, 0, PI / 4), M.Fabric, hex(k % 2 == 0 and q[3] or "c9793a"), FLAT) end end
end

return "段の部品 " .. table.concat(steps, " ") .. "、部品 " .. (function() local t = {} for _, f in INMU:GetChildren() do local d = f.Name:sub(1, 2) == "Wk" and f:FindFirstChild("Deco") if d then local n = 0 for _, p in d:GetDescendants() do if p:IsA("BasePart") then n += 1 end end t[#t + 1] = f.Name:sub(3) .. " " .. n end end return table.concat(t, " ") end)()
