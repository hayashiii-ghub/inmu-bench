-- 石の大聖堂。通路は z の向き、奥（-z）に細長い窓。柱は x=±4.2 に4mおき
set "nave"
local STONE, LIGHT, DARK = "a89a84", "b8ab95", "857a69"
for i = -6, 5 do for j = -13, 5 do slab(i * 1.1, -.1, j * 2.0, i * 1.1 + 1.1, 0, j * 2.0 + 2.0, M.Slate, vary("b0a48e", .035)) end end
for _, g in { 1, -1 } do
	slab(math.min(g * 6.6, g * 6.9), 0, -26, math.max(g * 6.6, g * 6.9), 7.4, 12, M.Limestone, DARK)
	for k = 0, 8 do
		local z = 8 - k * 4
		pole(V(g * 4.2, 0, z), V(g * 4.2, 5.6, z), .36, M.Limestone, STONE) for j = 0, 7 do local a = j / 8 * 2 * PI pole(V(g * 4.2 + sin(a) * .40, .5, z + cos(a) * .40), V(g * 4.2 + sin(a) * .40, 5.5, z + cos(a) * .40), .085, M.Limestone, LIGHT) end
		pole(V(g * 4.2, 0, z), V(g * 4.2, .30, z), .66, M.Limestone, DARK) pole(V(g * 4.2, .30, z), V(g * 4.2, .52, z), .56, M.Limestone, STONE) pole(V(g * 4.2, 5.4, z), V(g * 4.2, 5.75, z), .60, M.Limestone, LIGHT)
		if k < 8 then
			-- 柱と柱のあいだの、とがったアーチと、その上の壁
			for _, d in { 1, -1 } do local last for i = 0, 5 do local u = i / 5 local p = V(g * 4.2, 5.6 + 1.75 * sin(u * PI / 2) , z - 2 + d * 2 * (1 - (1 - cos(u * PI / 2)) ) * 1 ) if last then beam(last, p, .55, .26, M.Limestone, STONE) end last = p end end
			slab(math.min(g * 4.05, g * 4.45), 7.3, z - 4, math.max(g * 4.05, g * 4.45), 8.6, z, M.Limestone, STONE)
			-- 横の壁の、高い窓
			local x = g * 6.55 for _, dz in { -1.55, -.55 } do slab(x - .04, 2.6, z - 2 + dz + .05, x + .04, 5.4, z - 2 + dz + .95, M.Neon, "cfdbe4", FLAT) slab(x - .04, 5.4, z - 2 + dz + .18, x + .04, 5.8, z - 2 + dz + .82, M.Neon, "cfdbe4", FLAT) for j = 1, 5 do slab(x - .06, 2.6 + j * .5, z - 2 + dz, x + .06, 2.63 + j * .5, z - 2 + dz + 1, M.Metal, "4a4b4e", FLAT) end slab(x - .06, 2.6, z - 2 + dz + .48, x + .06, 5.7, z - 2 + dz + .51, M.Metal, "4a4b4e", FLAT) end
			for _, dz in { -1.65, -.55, .5 } do slab(x - .12, 2.4, z - 2 + dz, x + .12, 5.9, z - 2 + dz + .12, M.Limestone, LIGHT) end slab(x - .16, 2.3, z - 3.8, x + .16, 2.6, z - .2, M.Limestone, LIGHT)
			-- 木の長いす
			for j = 0, 2 do local bz = z - .7 - j * 1.25 local x0, x1 = math.min(g * 2.3, g * 5.9), math.max(g * 2.3, g * 5.9) if bz < 1.5 then slab(x0, .40, bz - .22, x1, .46, bz + .22, M.Wood, "4a2f20") slab(x0, .46, bz + .18, x1, .95, bz + .24, M.Wood, "54361f") for _, e in { x0, x1 - .07 } do slab(e, 0, bz - .26, e + .07, 1.02, bz + .28, M.Wood, "3c2518") end end end
		end
		-- 天井のとがったアーチ
		local last for i = -8, 8 do local u = math.abs(i) / 8 local x = 4.2 * (i < 0 and -1 or 1) * u local y = 5.7 + 4.6 * math.sqrt(math.max(0, 1 - ((u + .55) / 1.55) ^ 2)) / math.sqrt(1 - (.55 / 1.55) ^ 2) local p = V(x, y, z) if last then beam(last, p, .34, .34, M.Limestone, LIGHT) if k < 8 then local m = (last + p) / 2 + V(0, .16, -2) box(V((p - last).Magnitude + .04, .12, 4), CFrame.lookAt(m, m + V(0, 0, -1), V(-(p - last).Y, (p - last).X, 0)), M.Limestone, vary("9a8e79", .02)) end end last = p end
	end
end
-- 天井の、ななめに交わる筋
for k = 0, 7 do local z = 8 - k * 4 for _, g in { 1, -1 } do local last for i = -8, 8 do local u = math.abs(i) / 8 local p = V(4.2 * i / 8, 5.65 + 4.6 * math.sqrt(math.max(0, 1 - ((u + .55) / 1.55) ^ 2)) / math.sqrt(1 - (.55 / 1.55) ^ 2), z - 2 + g * 2 * i / 8) if last then beam(last, p, .16, .16, M.Limestone, LIGHT) end last = p end end end
-- 奥の壁と細長い窓
slab(-7, 0, -26.4, 7, 13, -26, M.Limestone, DARK) for _, q in { { -.75, 3.0, 5.6 }, { 0, 3.0, 6.6 }, { .75, 3.0, 5.6 }, { -3.0, 2.8, 4.4 }, { 3.0, 2.8, 4.4 } } do slab(q[1] - .28, q[2], -25.98, q[1] + .28, q[3], -25.94, M.Neon, "e2ebf0", FLAT) slab(q[1] - .19, q[3], -25.98, q[1] + .19, q[3] + .32, -25.94, M.Neon, "e2ebf0", FLAT) for _, g in { 1, -1 } do slab(q[1] + g * .34 - .06, q[2] - .1, -26, q[1] + g * .34 + .06, q[3] + .3, -25.8, M.Limestone, LIGHT) end end
slab(-7, 0, 12, 7, 13, 12.4, M.Limestone, DARK) slab(-2.2, 0, -24.5, 2.2, .3, -22, M.Limestone, LIGHT) slab(-1.0, .3, -24, 1.0, 1.3, -23, M.Limestone, "cfc4ae")
for _, q in { { 0, 5.4, 2.6 }, { 0, 5.4, -4.5 }, { 0, 5.4, -12 }, { 0, 5.4, -20 } } do glow(V(q[1], q[2], q[3]), 13, .42, "fff3e0", { Shadows = false }) end for _, g in { 1, -1 } do glow(V(g * 5.6, 4.2, -2), 9, .4, "e6eef6", { Shadows = false }) glow(V(g * 5.6, 4.2, -10), 9, .4, "e6eef6", { Shadows = false }) end spot(V(-3.6, 5.0, 3.6), V(.2, .9, -1.0), 60, 11, 1.5, "fff2dc") spot(V(3.4, 4.6, .6), V(-.2, 1.0, -2.4), 60, 10, 1.1, "ffeed6")
-- お盆と杯。杯は脚をにぎる所が原点
local CLEAR, WINE = { Transparency = .70, Reflectance = .06, CastShadow = false }, { CastShadow = false }
local function goblet(x, y, z, full, tint) pole(V(x, y - .085, z), V(x, y - .078, z), .036, M.SmoothPlastic, "e8eef2", CLEAR) pole(V(x, y - .08, z), V(x, y, z), .007, M.SmoothPlastic, "e8eef2", { Transparency = .4, CastShadow = false }) pole(V(x, y, z), V(x, y + .095, z), .046, M.SmoothPlastic, "e8eef2", CLEAR) if full then pole(V(x, y + .004, z), V(x, y + .064, z), .041, M.SmoothPlastic, tint or "d8a01c", WINE) end end
local function salver() pole(V(0, -.012, 0), V(0, 0, 0), .20, M.Metal, "c4c6c8", { Reflectance = .25 }) pole(V(0, 0, 0), V(0, .008, 0), .205, M.Metal, "a8abae") pole(V(0, .002, 0), V(0, .012, 0), .185, M.Metal, "d0d2d4", { Reflectance = .25 }) end
for k = 1, 2 do group("tray" .. k) salver() goblet(-.10, .10, .02, true) goblet(.02, .10, -.06, true, "e8dfa0") goblet(.11, .10, .04, true) close() end
group "goblet" goblet(0, .045, 0, true) close() group "drained" goblet(0, .045, 0, false) close()
group "spray" for k = 1, 9 do rod(V(0, 0, 0), V(.2, 0, 0), .011 + .005 * (k % 3), M.SmoothPlastic, hex("e2a21e"), { Transparency = .25, CastShadow = false }) end close()
group "drops" for k = 1, 34 do ball(V(0, 0, 0), rng:NextNumber(.006, .017), M.SmoothPlastic, k % 3 == 0 and "f2d468" or "e0a820", { Transparency = .1, CastShadow = false }) end close()
return finish()
