-- 屋上・街・木立・空。形と並びは INMU BENCH の stage.js と同じ値
home = folder("Roof")
makeFloor()
box(V(16, 1, 14.5), CF(0, -.51, 2.3), M.Concrete, rgb(92, 120, 110), { Name = "Ground" })

-- 壁・笠木・手すり
local WALL, SLAB, STRIP, RAIL, FOOT = rgb(84, 98, 108), rgb(196, 194, 200), rgb(186, 174, 170), rgb(150, 138, 132), rgb(122, 112, 107)
local RISE = .0205
local AWAY = math.sqrt(7.4 ^ 2 + 4.22 ^ 2)
for i = 1, 5 do
	local a, b = ROOF[i], ROOF[i % 5 + 1]
	local L = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2)
	local f = CF(a[1], 0, a[2]) * A(0, -math.atan2(b[2] - a[2], b[1] - a[1]), 0)
	local function lift(x) return RISE * (i == 1 and x or i == 5 and L - x or AWAY) end
	local function pt(x, y, z) return (f * CF(x, y, z)).Position end
	box(V(L, .37, .2), f * CF(L / 2, .185, -.1), M.Concrete, WALL)
	box(V(L, .012, .05), f * CF(L / 2, .006, .02), M.Concrete, STRIP)
	box(V(L + .14, .1, .3), f * CF(L / 2, .41, -.1), M.Concrete, SLAB)
	rod(pt(-.02, 1.16 + lift(0), -.15), pt(L + .02, 1.16 + lift(L), -.15), .0235, M.Metal, RAIL)
	rod(pt(0, .545, -.15), pt(L, .545, -.15), .013, M.Metal, RAIL)
	for x = .3, L, 1.4 do rod(pt(x, .44, -.15), pt(x, 1.16 + lift(x), -.15), .02, M.Metal, RAIL) rod(pt(x, .45, -.15), pt(x, .50, -.15), .037, M.Metal, FOOT) end
	for x = .05, L, .1 do rod(pt(x, .545, -.15), pt(x, 1.155 + lift(x), -.15), .0085, M.Metal, RAIL) end
	task.wait()
end

for _, p in home:GetChildren() do p.CastShadow = false end   -- 手すりの影は、あっても見た目がほとんど変わらない

-- 街
home = folder("Town")
local prism = new()
prism:grid(1, 1, function(u, v) return V(u - .5, 1 - v, v * .5) end) prism:grid(1, 1, function(u, v) return V(.5 - u, 1 - v, -v * .5) end)
prism:grid(1, 1, function(u, v) return V(.5, 1 - v, v * (.5 - u)) end) prism:grid(1, 1, function(u, v) return V(-.5, 1 - v, v * (u - .5)) end)
local tile = prism:done(M.Slate, Color3.new(1, 1, 1))
local n = 0
local function place(name, make)
	for l in lines(name) do
		local v = l:split(" ") for i = 1, 7 do v[i] = tonumber(v[i]) end
		make(v, CF(v[1], v[2], v[3]) * A(0, v[7], 0), Color3.fromHex(v[8]))
		n += 1 if n % 400 == 0 then task.wait() end
	end
end
place("walls", function(v, cf, c) box(V(v[4], v[5], v[6]), cf * CF(0, v[5] / 2, 0), M.Concrete, c, far) end)
place("plain", function(v, cf, c) box(V(v[4], v[5], v[6]), cf * CF(0, v[5] / 2, 0), M.Concrete, c, far) end)
place("roofs", function(v, cf, c) local p = tile:Clone() p.Size = V(v[4], v[5], v[6]) * S put(p, CF(cf.Position * S) * cf.Rotation * CF(0, v[5] / 2 * S, 0), M.Slate, c, far) end)
tile:Destroy()
box(V(580, 1, 580), CF(0, -11.6, 0), M.Asphalt, rgb(96, 98, 97), far)

-- 集合住宅: 明るい手すり壁と暗い奥まりが、階ごとにくり返す
place("flats", function(v, cf)
	box(V(v[4], v[5], v[6]), cf * CF(0, v[5] / 2, 0), M.SmoothPlastic, rgb(40, 46, 52), far)
	for y = 0, v[5] - 1, 2.95 do box(V(v[4] + .4, 1.05, .5), cf * CF(0, y + .5, v[6] / 2 + .3), M.Concrete, rgb(122, 134, 146), far) end
	for x = -v[4] / 2, v[4] / 2, 5.6 do box(V(.42, v[5], .6), cf * CF(x, v[5] / 2, v[6] / 2 + .3), M.Concrete, rgb(108, 120, 132), far) end
end)
-- 大きい建物の窓
for l in lines("walls") do
	local v = l:split(" ") for i = 1, 7 do v[i] = tonumber(v[i]) end
	local d = math.sqrt(v[1] ^ 2 + (v[3] - 4) ^ 2)
	if v[3] < -60 and v[5] > 9.2 and d < 190 then
		local cf = CF(v[1], v[2], v[3]) * A(0, v[7], 0)
		for y = 1.6, v[5] - 1, 2.9 do for x = -v[4] / 2 + 1.1, v[4] / 2 - .8, 2.3 do if noise(x * 3.1, y * 2.3, v[1]) > -.28 then box(V(1.4, 1.3, .1), cf * CF(x, y, v[6] / 2 + .04), M.SmoothPlastic, rgb(62, 70, 78), far) end end end
		task.wait()
	end
end

makeTrees()

-- 地平線のかすみ。雲の層の下に空の地の青が帯で見えるので、街の向こうに、雲と同じ色の低い幕を立てて隠す
for k = 0, 7 do box(V(372, 36, 1), A(0, k * PI / 4, 0) * CF(0, -4, -445), M.SmoothPlastic, rgb(203, 208, 214), far).Name = "Veil" end
return "屋上 " .. #workspace.INMU.Roof:GetChildren() .. " ＋ 街 " .. #home:GetChildren()
