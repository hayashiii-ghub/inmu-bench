-- 最後の路地。左は石のブロック塀、右は金網の塀。車は奥（-z）へ走り去る
set "lane"
slab(-9, -.2, -60, 9, 0, 10, M.Asphalt, "6b6d70", { CanCollide = false }) slab(-40, -.25, -70, 40, -.2, 20, M.Asphalt, "5a5c5e", { CanCollide = false })
for k = 0, 23 do local a, b = 8 - k * 2.6, 8 - (k + 1) * 2.6 local function bend(z) return .010 * math.max(0, -z - 12) ^ 1.6 end beam(V(-.58 + bend(a), .006, a), V(-.58 + bend(b), .006, b), .13, .008, M.Concrete, "e6e7e4", FLAT) beam(V(1.65 + bend(a), .006, a), V(1.65 + bend(b), .006, b), .13, .008, M.Concrete, "e6e7e4", FLAT)
	-- 左の塀: 石積みの上にブロック。右の塀: 波板と柱
	beam(V(-2.05 + bend(a), .55, a), V(-2.05 + bend(b), .55, b), .30, 1.1, M.Concrete, vary("8b8d8a", .02)) for n = 0, 3 do beam(V(-2.03 + bend(a), 1.20 + n * .20, a), V(-2.03 + bend(b), 1.20 + n * .20, b), .20, .188, M.Concrete, vary("a3a5a2", .03)) end beam(V(-2.01 + bend(a), 2.0, a), V(-2.01 + bend(b), 2.0, b), .26, .07, M.Concrete, "b9bbb8")
	for n = 0, 4 do local z = a - n * .52 slab(-1.93 + bend(z), 1.10 + n % 2 * .2, z - .008, -1.91 + bend(z), 1.29 + n % 2 * .2, z + .008, M.Concrete, "6a6c6a", FLAT) slab(-1.93 + bend(z), 1.50 + n % 2 * .2, z - .008, -1.91 + bend(z), 1.69 + n % 2 * .2, z + .008, M.Concrete, "6a6c6a", FLAT) slab(-1.91 + bend(z), .0, z - .01, -1.89 + bend(z), 1.08, z + .01, M.Concrete, "707270", FLAT) end
	beam(V(2.85 + bend(a), .22, a), V(2.85 + bend(b), .22, b), .24, .44, M.Concrete, "b0b2ae") beam(V(2.85 + bend(a), 1.65, a), V(2.85 + bend(b), 1.65, b), .04, 2.5, M.Metal, vary("8f9a94", .02)) slab(2.78 + bend(a), .4, a - .04, 2.90 + bend(a), 3.1, a + .04, M.Metal, "6d7672") beam(V(2.82 + bend(a), 2.92, a), V(2.82 + bend(b), 2.92, b), .07, .06, M.Metal, "6d7672", FLAT)
	beam(V(2.25 + bend(a), .035, a), V(2.25 + bend(b), .035, b), .55, .07, M.Concrete, "a9aba6", FLAT)
end
-- 左の塀の先は、曲がり角。その奥に、もう1枚の塀と家と木
slab(-2.35, 0, -2.6, -1.75, 2.12, -2.1, M.Concrete, "9a9c99") beam(V(-3.6, 1.1, -3.6), V(-1.75, 1.1, -7.0), .3, 2.2, M.Concrete, "9b9d9a") beam(V(-1.75, 1.0, -7.0), V(-1.45, 1.0, -26), .3, 2.0, M.Concrete, "8e908d") for n = 0, 4 do beam(V(-3.42, .42 + n * .42, -3.55), V(-1.60, .42 + n * .42, -6.9), .02, .012, M.Concrete, "6a6c6a", FLAT) end
slab(-13, 0, -9.4, -4.2, 9, -4.6, M.Plaster, "f4f6f6") slab(-13.4, 5.2, -9.8, -3.9, 5.5, -4.3, M.Concrete, "c4c8c8") for _, x in { -11.2, -8.6, -5.9 } do for _, y in { 2.7, 6.2 } do slab(x - .75, y, -4.64, x + .75, y + 1.5, -4.56, M.SmoothPlastic, "2b353c", { Reflectance = .2, CastShadow = false }) slab(x - .02, y, -4.6, x + .02, y + 1.5, -4.52, M.Metal, "c0c4c4", FLAT) slab(x - .85, y - .1, -4.6, x + .85, y, -4.42, M.Metal, "c8cccc", FLAT) end end
slab(-14, 0, 9, -4.2, 3.0, .4, M.Plaster, "b4babc") slab(-14.2, 3.0, 9.2, -4.0, 3.15, .2, M.Slate, "54585c") slab(4.6, 0, -34, 18, 9, -10, M.Concrete, "9a9c9a") slab(-2, 0, -66, 12, 7, -52, M.Plaster, "b9bcb8")
for _, q in { { -3.4, -12, 7.4, 2.7 }, { -2.6, -15.5, 8.2, 3.0 }, { -4.6, -18, 9, 3.4 }, { -1.9, -21, 8, 2.8 }, { 2.4, -40, 8.5, 3.4 }, { 6.6, -44, 8, 3.2 }, { -5, -38, 9, 3.6 }, { -3.1, -.8, 3.3, .9 }, { -3.2, 2.6, 3.1, .9 } } do tree(q[1], q[2], q[3], q[4]) end
for k = 0, 8 do bush(V(-2.75 + rng:NextNumber(-.1, .1), 2.05 + rng:NextNumber(0, .2), 4.6 - k * .8), .8) end
for k = 0, 2 do pole(V(3.4, 0, -4 - k * 14), V(3.4, 8, -4 - k * 14), .13, M.Concrete, "8f918e") for _, y in { 7.2, 7.6 } do pole(V(3.4, y, 8), V(4.6, y - .1, -46), .012, M.SmoothPlastic, "1a1a1c", FLAT) end end
car("patrol2", "police")
return finish()
