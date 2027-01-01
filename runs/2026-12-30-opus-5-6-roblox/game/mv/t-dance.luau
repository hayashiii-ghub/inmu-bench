-- ───── 屋上と食堂（1回目のサビ）: 57.17〜87.29 秒。先に作ってある30秒を、カメラもそのまま使う ─────
local function kept(n) return INMU:FindFirstChild(n) or RS.InmuMv[n] end   -- 地下を歩いているあいだに見始めると、しまってある
local five, diners, H = gather(kept "Crew", 5), gather(kept "Folk", 9), kept "Hall"
local dof = Lighting:FindFirstChildOfClass("DepthOfFieldEffect")
local old = INMU:FindFirstChild("MvSplat") if old then old:Destroy() end
local splat = H.Splat:Clone() splat.Name, splat.Parent = "MvSplat", INMU   -- 顔についたカスタード
local function film(b) local cf, f = camera(b) focus(b, cf.Position) eye, fov, lens = cf, f, { dof.FocusDistance, dof.FarIntensity, dof.InFocusRadius } end
cut(SONG[1], "roof", function(t)
	local b = beatOf(t) local at = reader("cut", frame(b))
	for i, me in five do fit(me, bones(at, i), root, parts, places) sing(me, at(561) / 1e5) end
	film(b)
end)
cut(SONG[1] + FILMHALL / BPS, "hall", function(t)
	local b = beatOf(t) local at = reader("hall", frame(b) + hallMeta.zero - hallMeta.first)
	for i, me in diners do fit(me, bones(at, i), HALL, parts, places) express(me, at(1014 + i) > 100 and "laugh") end
	parts[#parts + 1], places[#places + 1] = H.FilmCup, HALL * seven(at, 1006) * CF(H.FilmCup:GetAttribute("Center") * S)
	parts[#parts + 1], places[#places + 1] = splat, b > 63.65 and HALL * bones(at, 3)[3] * CF(splat:GetAttribute("Center") * S) or AWAY
	for _, p in H.FilmPie:GetChildren() do parts[#parts + 1], places[#places + 1] = p, HALL * seven(at, 999) * p:GetAttribute("Offset") end
	film(b)
end)
