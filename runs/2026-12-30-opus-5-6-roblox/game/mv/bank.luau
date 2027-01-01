-- 銀行の前の広場。3人は原点で +z を向く
set "bank"
slab(-60, -.3, -70, 60, 0, 40, M.Concrete, "a9a59c", { CanCollide = false }) for i = -9, 9 do slab(i * 1.5 - .012, 0, -24, i * 1.5 + .012, .004, 14, M.Concrete, "8a867e", FLAT) end for k = -15, 9 do slab(-14, 0, k * 1.5 - .012, 14, .004, k * 1.5 + .012, M.Concrete, "8a867e", FLAT) end
-- 橙の看板。上は黒地に、笑った丸い顔
do
	local at = CF(-2.35, 0, -1.5) * A(0, .30, 0) * A(0, 0, -.022) local function b(w, h, d, y, c, e, x, z) return box(V(w, h, d), at * CF(x or 0, y, z or 0), M.SmoothPlastic, hex(c), e) end
	b(1.42, .12, .60, .06, "d07a10") local body = b(1.36, 4.9, .46, 2.55, "ffa01c", { Reflectance = .02 }) local top = b(1.36, 1.05, .46, 5.52, "20242c", { Reflectance = .06 }) b(1.38, .03, .48, 5.0, "141416") b(.02, 5.9, .47, 3.05, "b86a08", nil, .69)
	for _, face in { Enum.NormalId.Back, Enum.NormalId.Front } do local g = Instance.new("SurfaceGui") g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence = face, Enum.SurfaceGuiSizingMode.PixelsPerStud, 40, 1 g.Parent = body
		for k, c in { "王", "道", "銀", "行" } do local l = Instance.new("TextLabel") l.BackgroundTransparency, l.Size, l.Position, l.Text, l.TextColor3, l.FontFace, l.TextScaled = 1, UDim2.fromScale(.86, .20), UDim2.fromScale(.07, .10 + (k - 1) * .215), c, hex "3a2410", Font.fromName("NotoSansJP", Enum.FontWeight.Bold), true l.Parent = g end end
	local f = at * CF(0, 5.52, .24) local function disc(x, y, r, c, z) box(V(.02, r * 2, r * 2), f * CF(x, y, z or 0) * A(0, PI / 2, 0), M.SmoothPlastic, hex(c), FLAT).Shape = Enum.PartType.Cylinder end
	disc(0, 0, .36, "f4f4f2") disc(0, 0, .30, "e8482e", .004) disc(0, .03, .275, "f8f6f2", .008) for _, g in { 1, -1 } do disc(g * .10, .07, .036, "2a2a30", .014) end for k = -4, 4 do local a = k * .2 disc(sin(a) * .17, .03 - cos(a) * .15, .022, "e8482e", .014) end
end
-- 丸い高いビル。下は石、上は黒いガラスとひさし
do
	local x, z, r = 5, -42, 17 pole(V(x, 0, z), V(x, 10, z), r + .8, M.Limestone, "b9ab97") for k = 0, 3 do pole(V(x, 2.4 + k * 2.4, z), V(x, 2.6 + k * 2.4, z), r + 1.0, M.Limestone, "cbbfac", FLAT) end
	for k = 0, 35 do local a = k / 36 * 2 * PI for f = 0, 2 do box(V(1.5, 1.5, .3), CF(x, 3.7 + f * 2.4, z) * A(0, a, 0) * CF(0, 0, r + .75), M.SmoothPlastic, hex "2c3844", { Reflectance = .2, CastShadow = false }) end end
	pole(V(x, 10, z), V(x, 58, z), r, M.SmoothPlastic, "1f3040", { Reflectance = .30 }) for k = 0, 23 do pole(V(x, 10.6 + k * 2, z), V(x, 10.9 + k * 2, z), r + .35, M.Metal, k % 2 == 0 and "9fb0bd" or "6d7f8d", FLAT) end for k = 0, 39 do local a = k / 40 * 2 * PI box(V(.14, 48, .16), CF(x, 34, z) * A(0, a, 0) * CF(0, 0, r + .06), M.Metal, hex "51626f", FLAT) end
	pole(V(x, 58, z), V(x, 59.2, z), r + .9, M.Metal, "b9c4cb")
end
-- 右うしろの、青いガラスのビル
slab(16, 0, -46, 34, 34, -30, M.SmoothPlastic, "6fa3bd", { Reflectance = .28 }) for k = 1, 11 do slab(15.95, k * 2.9 - .12, -46.05, 34.05, k * 2.9 + .12, -29.95, M.Metal, "c6d6de", FLAT) end for k = 0, 9 do slab(16 + k * 2 - .06, 0, -29.98, 16 + k * 2 + .06, 34, -29.9, M.Metal, "c6d6de", FLAT) end
slab(-46, 0, -52, -28, 22, -40, M.Concrete, "c4bdb1") for k = 1, 6 do slab(-46.05, k * 3.2 - .8, -52.05, -27.95, k * 3.2 + .8, -39.95, M.SmoothPlastic, "46525e", { Reflectance = .15, CastShadow = false }) end
for _, q in { { -7.5, -9, 6.6, 2.7 }, { -4.6, -12, 7.4, 3.0 }, { 5.2, -11, 5.2, 2.0 }, { 8.6, -13, 6.4, 2.6 }, { 1.6, -14, 5.4, 2.1 }, { 13, -10, 6.4, 2.7 }, { 17, -14, 7.5, 3.1 }, { -13, -14, 7.4, 3.1 } } do tree(q[1], q[2], q[3], q[4]) end
slab(-16, 0, -17, 22, .55, -7.4, M.Limestone, "9b9184") for k = 0, 21 do bush(V(-15 + k * 1.7, .8, -7.9 - k % 3 * .5), 1.15) end
return finish()
