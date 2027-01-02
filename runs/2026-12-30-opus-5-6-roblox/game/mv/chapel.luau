-- 大理石の聖堂。色ガラスの窓、赤い石の柱、つやのある床
set "chapel"
for i = -7, 7 do for j = -8, 6 do slab(i * 1.2, -.1, j * 1.2, i * 1.2 + 1.2, 0, j * 1.2 + 1.2, M.Marble, vary((i + j) % 2 == 0 and "cdc6b8" or "b8b0a1", .02), { Reflectance = .10 }) if (i + j) % 3 == 0 then box(V(.26, .012, .26), CF(i * 1.2, .001, j * 1.2) * A(0, PI / 4, 0), M.Marble, hex("2f2d2c"), { Reflectance = .1 }) end end end
slab(-8.6, 0, -9.8, 9.6, 11, -9.4, M.Limestone, "877d6e") slab(-8.8, 0, -9.8, -8.4, 11, 9, M.Limestone, "81776a") slab(9.4, 0, -9.8, 9.8, 11, 9, M.Limestone, "7b7265") slab(-8.8, 11, -9.8, 9.8, 11.3, 9, M.Limestone, "5a5349") slab(-8.8, 0, 8.6, 9.8, 11, 9, M.Limestone, "6a6257")
for k = 0, 2 do slab(-3.6 - k * .4, 0, -9.4, 4.4 + k * .4, .14 * (3 - k), -8.4 + k * .4, M.Marble, "b5ad9f") end
local GLASSES = { "2f5fb0", "3f86c8", "b83a34", "d8a23a", "e8e2cc", "2a4a86", "8a3a6a", "5aa0c0" }
--- 色ガラスの窓。at は中心の下。turn は、面の向き（度）
local function window(x, y, z, w, h, turn)
	local cf = CF(x, y, z) * A(0, turn * PI / 180, 0) local function p(sx, sy, px, py, pz, mat, c, e) return box(V(sx, sy, .05), cf * CF(px, py, pz), mat, hex(c), e) end
	local n, m = 4, math.round(h / .34) for r = 0, m - 1 do for k = 0, n - 1 do p(w / n - .02, h / m - .02, -w / 2 + (k + .5) * w / n, (r + .5) * h / m, 0, M.Neon, (k + r) % 5 == 0 and "e8d9a8" or GLASSES[(k * 3 + r * 5 + (r * k) % 3) % 8 + 1], FLAT) end end
	for r = 0, 3 do local a, b = r / 4 * PI / 2, (r + 1) / 4 * PI / 2 local half = w / 2 * cos((a + b) / 2) p(half * 2, w * .72 * (sin(b) - sin(a)), 0, h + w * .72 * (sin(a) + sin(b)) / 2, 0, M.Neon, GLASSES[r % 3 + 1], FLAT) end
	for _, g in { 1, -1 } do p(.12, h, g * (w / 2 + .05), h / 2, .06, M.Limestone, "a3977f") local last for k = 0, 6 do local a = k / 6 * PI / 2 local q = V(g * (w / 2 + .05) * cos(a), h + (w * .72 + .06) * sin(a), .06) if last then beam((cf * CF(last)).Position, (cf * CF(q)).Position, .12, .12, M.Limestone, "a3977f") end last = q end end
	p(w + .4, .16, 0, -.08, .08, M.Limestone, "a3977f") p(.05, h + .5, 0, h / 2, .04, M.Metal, "2b2a29") for r = 1, 3 do p(w, .035, 0, h * r / 4, .04, M.Metal, "2b2a29") end
end
for _, x in { -6.3, -2.4, 6.6 } do window(x, 2.5, -9.36, 1.35, 3.6, 0) end for _, z in { -5.6, -1.2, 3.2 } do window(-8.36, 2.5, z, 1.35, 3.6, 90) end window(9.36, 2.5, -4.6, 1.35, 3.6, -90)
local GOLD = { Reflectance = .18 }
local function column(x, z, r, c) pole(V(x, 1.0, z), V(x, 7.6, z), r, M.Marble, c, { Reflectance = .08 }) pole(V(x, 0, z), V(x, .22, z), r * 1.75, M.Marble, "8f8674") pole(V(x, .22, z), V(x, .82, z), r * 1.38, M.Metal, "9c7a34", GOLD) for _, y in { .24, .52, .80, .96 } do pole(V(x, y, z), V(x, y + .07, z), r * 1.52, M.Metal, "b8923f", GOLD) end for k = 0, 11 do local a = k / 12 * 2 * PI slab(x + sin(a) * r * 1.4 - .03, .30, z + cos(a) * r * 1.4 - .03, x + sin(a) * r * 1.4 + .03, .78, z + cos(a) * r * 1.4 + .03, M.Metal, "c9a24a", GOLD) end pole(V(x, 7.6, z), V(x, 7.75, z), r * 1.3, M.Metal, "b8923f", GOLD) pole(V(x, 7.75, z), V(x, 8.5, z), r * 1.25, M.Metal, "9c7a34", GOLD) slab(x - r * 1.7, 8.5, z - r * 1.7, x + r * 1.7, 8.8, z + r * 1.7, M.Limestone, "a3977f") end
column(-4.4, -7.0, .34, "4a4644") column(1.2, -7.6, .30, "8a4a40") column(2.6, -7.0, .40, "6e6a62") column(4.4, -6.6, .34, "7c3a32") column(-6.8, -3.4, .36, "7c3a32") column(-6.8, 1.0, .36, "4a4644") column(6.6, -2.4, .46, "7c3a32") column(8.0, 1.4, .40, "4a4644")
slab(-8.4, 8.8, -7.4, 9.4, 9.6, -6.2, M.Limestone, "766c5e")
slab(7.2, 0, -5.2, 9.2, 2.0, -3.6, M.Marble, "6a5244") slab(7.0, 2.0, -5.4, 9.3, 2.12, -3.4, M.Metal, "9c7a34", GOLD)
-- 差しこむ光の筋と、床に落ちる色
for k, q in { { -8, 6.0, -5.6, -.6, 0, -2.2, 1.0 }, { -8, 5.6, -1.2, .4, 0, .2, .8 }, { -6.3, 6.2, -9, -1.0, 0, -1.6, .8 }, { 6.6, 6.4, -9, 3.0, 0, -1.0, 1.1 }, { 9, 6.0, -4.6, 2.2, 0, -.4, .9 }, { -2.4, 6.0, -9, .6, 0, -2.6, .7 } } do beam(V(q[1], q[2], q[3]), V(q[4], q[5], q[6]), q[7], q[7] * .8, M.Neon, "fff0d2", { Transparency = .955, CastShadow = false, CanQuery = false }) end
for k = 0, 27 do local x, z = -4.6 + rng:NextNumber(0, 6.4), -3.0 + rng:NextNumber(0, 4.4) box(V(rng:NextNumber(.25, .8), .006, rng:NextNumber(.12, .3)), CF(x, .004 + k * .0004, z) * A(0, .5, 0), M.Neon, hex(({ "5a8ad0", "c86a58", "e0b86a", "8ab8d8", "f2e6c8" })[k % 5 + 1]), { Transparency = .72, CastShadow = false }) end
glow(V(-3, 4.4, -1), 13, .9, "ffeed0") glow(V(3.6, 4.0, -3), 12, .7, "ffe8c8") spot(V(-5.5, 6.4, -4.4), V(.2, .4, -.6), 40, 12, 3.2, "fff0d6") spot(V(4.8, 6.0, 1.0), V(.4, .8, -.4), 46, 12, 1.6, "ffe2b4")
return finish()
