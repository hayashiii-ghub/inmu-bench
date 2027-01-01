-- 黄色い石の街。通りは z の向きで、奥（-z）に門と丸屋根。石の壁の前の場面は z = 28 のあたり
set "jeru"
local D0 = PI / 180
local ST = { "ded0b4", "d3c3a3", "e7dcc6", "ccba98", "d9caac" }
local function stone(k) return vary(ST[rng:NextInteger(1, #ST)], k or .02) end
slab(-14, -.3, -70, 14, 0, 26, M.Cobblestone, "cfc4ac", { CanCollide = false })
for z = -20, 5 do for x = -5, 5 do if rng:NextNumber() < .55 then slab(x * 1.0 + .02, 0, z * 1.0 + .02, x * 1.0 + .98, rng:NextNumber(.004, .014), z * 1.0 + .98, M.Limestone, vary("d6cbb4", .03), FLAT) end end end
--- 上の丸い窓や入口。turn は面の向き（度）
local function arch(x, y, z, w, h, turn, dark)
	local at = CF(x, y, z) * A(0, turn * D0, 0) local function b(sx, sy, sz, cf, mat, c, e) return box(V(sx, sy, sz), at * cf, mat, hex(c), e) end
	b(w, h, .1, CF(0, h / 2, 0), M.SmoothPlastic, dark or "3a2f26", FLAT) box(V(.1, w, w), at * CF(0, h, 0) * A(0, PI / 2, 0), M.SmoothPlastic, hex(dark or "3a2f26"), FLAT).Shape = Enum.PartType.Cylinder
	for k = 0, 6 do local a = (k + .5) / 7 * PI b(.24, w * .5 * PI / 7 + .05, .2, CF(cos(a) * (w / 2 + .1), h + sin(a) * (w / 2 + .1), .06) * A(0, 0, a), M.Limestone, stone(), FLAT) end
	for _, g in { 1, -1 } do for k = 0, math.max(1, floor(h / .5)) - 1 do b(.22 + k % 2 * .08, .47, .18, CF(g * (w / 2 + .1), .25 + k * .5, .06), M.Limestone, stone(), FLAT) end end b(w + .5, .12, .3, CF(0, -.06, .1), M.Limestone, stone(), FLAT)
end
-- 左右の家。1軒ずつ、高さと出入りを変える
for _, g in { -1, 1 } do
	local z, k = 7, 0 while z > -19 do
		local len, h, out = 6 + rng:NextNumber(-1, 1.5), 7.4 + rng:NextNumber(-1.4, 2.4), 5.35 + rng:NextNumber(-.12, .3) k += 1
		slab(g > 0 and out or -out - 5, 0, z - len, g > 0 and out + 5 or -out, h, z, M.Limestone, stone()) slab(g * out - .16, h, z - len - .1, g * out + .16, h + .3, z + .1, M.Limestone, stone())
		for n = 0, floor(h / .62) do for m = 0, 5 do if rng:NextNumber() < .5 then local w = rng:NextNumber(.5, 1.0) box(V(rng:NextNumber(.03, .09), .56, w), CF(g * out, .32 + n * .62, z - len * (m + .5) / 6), M.Limestone, stone(.03), FLAT) end end end
		for m = 0, 1 do arch(g * out - g * .02, 3.9 + (k % 2) * .3, z - len * (m * 2 + 1) / 4, .72, 1.25, -90 * g) end if k % 2 == 1 then arch(g * out - g * .02, 0, z - len * .5, 1.2, 2.0, -90 * g, "4a3524") else arch(g * out - g * .02, 1.0, z - len * .5, .8, 1.2, -90 * g) end
		if k % 2 == 0 then for m = 0, 3 do bush(V(g * (out - .15), h - .4 - m * .75, z - 1.2 - m * .12), 1.3 - m * .15) end end z -= len
	end
end
-- 奥の門と、その向こうの丸屋根
for _, g in { -1, 1 } do slab(g > 0 and 2.3 or -8, 0, -21.4, g > 0 and 8 or -2.3, 8.6, -19.4, M.Limestone, stone()) for n = 0, 12 do for m = 0, 5 do if rng:NextNumber() < .6 then box(V(rng:NextNumber(.5, .9), .56, .1), CF(g * (2.9 + m * .85), .32 + n * .62, -19.38), M.Limestone, stone(.03), FLAT) end end end end
slab(-2.4, 6.6, -21.4, 2.4, 9.6, -19.4, M.Limestone, stone()) for k = 0, 14 do local a = (k + .5) / 15 * PI box(V(1.3, .56, 2.1), CF(cos(a) * 2.95, 3.9 + sin(a) * 2.95, -20.4) * A(0, 0, a), M.Limestone, stone()) end
slab(-8.2, 8.6, -21.6, 8.2, 9.0, -19.2, M.Limestone, stone()) for k = -1, 1 do arch(k * 1.5, 7.2, -19.3, .7, .8, 0, "8a9098") end for k = -8, 8 do slab(k * .95 - .3, 9.6, -21, k * .95 + .3, 10.1, -19.6, M.Limestone, stone()) end
slab(-13, 0, -66, 13, 5.0, -58, M.Limestone, "d8cdb4") slab(-4.4, 5.0, -65, 4.4, 6.8, -58.4, M.Limestone, "ddd3bc") pole(V(0, 6.8, -62), V(0, 8.6, -62), 2.7, M.Limestone, "e4dcc8") ball(V(0, 8.7, -62), 2.85, M.Metal, "71869c", { Reflectance = .08 }) pole(V(0, 11.2, -62), V(0, 12.6, -62), .08, M.Metal, "c0a050") for k = -5, 5 do arch(k * 2.2, 1.8, -57.9, 1.0, 1.4, 0, "6a5a48") end
for _, x in { -6.8, 7.0 } do pole(V(x, 8, -23), V(x + .4, 13.5, -23), .2, M.Wood, "7a6248") for k = 0, 10 do local a = k / 11 * 2 * PI for n = 0, 2 do beam(V(x + .4 + cos(a) * n * .9, 13.5 + .35 * n - n * n * .22, -23 + sin(a) * n * .9), V(x + .4 + cos(a) * (n + 1) * .9, 13.5 + .35 * (n + 1) - (n + 1) ^ 2 * .22, -23 + sin(a) * (n + 1) * .9), .34, .03, M.Grass, "4c6a34", FLAT) end end end
-- 地面にならべた布
for _, g in { -1, 1 } do for k = 0, 17 do box(V(2.15, .02, .40), CF(g * 2.05 + rng:NextNumber(-.05, .05), .024, 2.6 - k * .62) * A(0, rng:NextNumber(-.02, .02), 0), M.Fabric, vary("6f8fb2", .035), FLAT) for n = 0, 3 do box(V(.012, .024, .40), CF(g * 2.05 - .8 + n * .53, .025, 2.6 - k * .62), M.Fabric, hex "587698", FLAT) end end end
-- 石の壁の前
slab(-9, -.3, 27, 9, 0, 40, M.Limestone, "bfa67c", { CanCollide = false }) slab(-7, 0, 27.4, 7, 5, 27.9, M.Limestone, "8a6c44")
do local y = 0 while y < 4.2 do local h, x = rng:NextNumber(.42, .62), -5.2 - rng:NextNumber(0, .6) while x < 5.2 do local w = rng:NextNumber(.55, 1.25) box(V(w - .035, h - .035, .3 + rng:NextNumber(0, .10)), CF(x + w / 2, y + h / 2, 27.95) * A(rng:NextNumber(-.015, .015), rng:NextNumber(-.02, .02), rng:NextNumber(-.012, .012)), M.Limestone, stone(.035)) x += w end y += h end end
-- 白い大きい生き物
group "pal" do local src = workspace.INMU.MvCast.beast["1"] local p = src:Clone() local c = p:GetAttribute("Center") p.Size *= 2.9 put(p, CF(c * 2.9 * S), p.Material, p.Color) end close()
return finish()
