-- 暗いコンクリートの部屋。踊り場の場面でも使う（ミラーボールと光の点は、そのときだけ出す）
set "room"
slab(-4.6, -.1, -4.2, 4.6, 0, 4.6, M.Concrete, "3d3a37", { Reflectance = .03 }) slab(-4.6, 2.9, -4.2, 4.6, 3.0, 4.6, M.Concrete, "6d6964")
for _, q in { { -4.7, -4.2, -4.6, 4.6 }, { 4.6, -4.2, 4.7, 4.6 }, { -4.7, -4.3, 4.7, -4.2 }, { -4.7, 4.6, 4.7, 4.7 } } do slab(q[1], 0, q[2], q[3], 2.95, q[4], M.Concrete, "8f8a83") end
for k = -2, 2 do for _, z in { -4.195, 4.595 } do slab(k * 1.8 - .006, 0, z - .004, k * 1.8 + .006, 2.9, z + .004, M.Concrete, "6a6660", FLAT) end for _, x in { -4.595, 4.595 } do slab(x - .004, 0, k * 1.8 - .006, x + .004, 2.9, k * 1.8 + .006, M.Concrete, "6a6660", FLAT) end end
slab(-1.6, 0, -4.2, -1.1, 2.9, -3.7, M.Concrete, "98938c") slab(4.1, 0, .8, 4.6, 2.9, 1.3, M.Concrete, "98938c")
for _, q in { { -3.4, -2.6 }, { 1.4, -3.0 }, { 3.3, -1.0 }, { 3.2, 2.4 }, { -2.2, .8 }, { -3.2, 3.4 } } do pole(V(q[1], 2.875, q[2]), V(q[1], 2.90, q[2]), .075, M.Neon, "ffe9cc") end
for _, q in { { -3.4, -3.4, -2.6 }, { 1.4, -3.6, -3.0 }, { 3.9, -1.0, -1.0 }, { 3.8, 2.4, 2.4 } } do local x = q[1] > 3.5 and q[1] - .6 or q[1] spot(V(x, 2.85, q[3]), V(q[1], 0, q[2]), 72, 5, 2.2, "ffe2bf") end
glow(V(0, 2.3, 1.6), 5, .55, "ffe6cc")
-- 黒い革のいすと、鉢の竹
slab(-3.95, .28, -3.75, -3.05, .50, -2.95, M.SmoothPlastic, "141416") slab(-3.95, .45, -3.85, -3.05, 1.15, -3.62, M.SmoothPlastic, "17171a") for _, x in { -4.0, -3.08 } do slab(x, .25, -3.75, x + .12, .72, -2.95, M.SmoothPlastic, "141416") end
pole(V(3.5, 0, -3.5), V(3.5, .38, -3.5), .24, M.SmoothPlastic, "6a3a26") for k = 0, 8 do local a, r = k * 2.4, .05 + .012 * k local x, z = 3.5 + sin(a) * r, -3.5 + cos(a) * r pole(V(x, .35, z), V(x + sin(a) * .12, 1.7 + .1 * (k % 4), z + cos(a) * .12), .013, M.Wood, "5a5a34") for j = 0, 1 do bush(V(x + sin(a) * .16, 1.15 + .4 * j + .1 * (k % 3), z + cos(a) * .16), V(.42, .26, .42)) end end
-- ミラーボール
group "ball" ball(V(0, 0, 0), .30, M.SmoothPlastic, "5c6672", { Reflectance = .3 }) pole(V(0, .28, 0), V(0, .85, 0), .012, M.Metal, "3a3a3c")
for r = 0, 8 do local b = (r + .5) / 9 * PI local n = math.max(5, floor(20 * sin(b))) for k = 0, n - 1 do local a = k / n * 2 * PI local d = V(sin(b) * sin(a), cos(b), sin(b) * cos(a)) box(V(.60 * PI * sin(b) / n * .86, .30 * PI / 9 * .88, .012), CF(d * .302) * A(0, a, 0) * A(-(PI / 2 - b), 0, 0), M.Metal, hex(({ "dfe8f2", "9fb4c8", "f6f9fc", "7c93ac" })[(k + r) % 4 + 1]), { Reflectance = .35 }) end end close()
group "dots" for k = 1, 130 do box(V(.13, .10, .012), CF(), M.Neon, hex(({ "cfe4ff", "7fb4ff", "e6a0ff", "ffd98a", "a0fff0" })[k % 5 + 1]), { CastShadow = false, Transparency = .15 }) end close()
group "club" for _, q in { { -2.6, 2.4, -1.6 }, { 2.6, 2.4, -1.6 }, { 0, 2.2, 1.6 } } do glow(V(q[1], q[2], q[3]), 7, 1.0, "58c8d8", { Shadows = false }) end close()
group "rays" for k = 1, 18 do box(V(.05, .05, 2.4), CF(), M.Neon, hex("58c8d8"), { Transparency = .90, CastShadow = false }) end close()
return finish()
