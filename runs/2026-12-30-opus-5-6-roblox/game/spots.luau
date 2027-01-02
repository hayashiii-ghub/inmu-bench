-- 場所の原点と、歩くときの行き先。サーバー・遊ぶ人の側・組み立ての、どれでも同じ物を使う
-- 歩ける家は屋上の真下にあり、LOT（屋上の座標の m）が、その家の前の道の原点。lot(x, y, z) は、そこからの m
local LOT = Vector3.new(11.9, -11.0, 10.3)
local function lot(x, y, z) return CFrame.new((LOT + Vector3.new(x, y, z)) * 3.5) end
local PLACE = { street = CFrame.new(0, 0, 7000), shibuya = CFrame.new(1200, 0, 8400), bank = CFrame.new(2400, 0, 8400), lane = CFrame.new(2400, 0, 11200), pool = CFrame.new(3600, 0, 11200) }
-- 地下の部屋は、家の下で廊下（tunnel）につながる。house（MV の家の中）と jeru は、つながらない所に置く
-- 画質が低いとき、部屋の明かりはカメラの Focus から横に240、縦に120スタッドくらいまでしか付かず、Focus を動かすと付くまで4秒ほどかかる。だから、明かりで照らす部屋は LIT のまわりに集めて、MV のあいだは Focus をそこに置いたままにする。Focus から500スタッドより遠い物は、形も消える
local LIT = lot(20, -9, -38)
for n, o in { cellar = { -5.92, -4.6, -2.7 }, toko = { 4.7, -4.6, -2.2 }, cave = { 3.8, -14, -2.15 }, tunnel = { 22.8, -14, -8 }, throne = { 12.6, -14, -18.1 }, chapel = { 10.1, -14, -38.3 }, dark = { 39, -14, -14.3 }, room = { 30.4, -14, -33.6 }, nave = { 22.8, -14, -60.8 }, house = { 46, -14, -64 }, jeru = { 74, -14, -50 } } do PLACE[n] = lot(o[1], o[2], o[3]) end
-- 行き先: 立つ所（m。y は床）と、向き（度。0 で +z、90 で +x）。from が無ければ lot、あればその場所の原点から
local GOAL = {   -- カメラは約3.6m うしろに付くので、うしろに壁や扉が来ない所に立たせる
	roof = { -11.9, 11, -4.3, 180 }, hall = { -11.9, 5.2, -7.1, 180 }, living = { -14.6, 2.28, -6.9, 200 }, entry = { -4.4, 2.28, -6.4, 90 }, garage = { -10.6, 0, .9, 184 }, street = { -.5, 0, 6.4, 205 },
	cellar = { -5.9, -4.6, .6, 180 }, toko = { 4.7, -4.6, 1.2, 180 }, tunnel = { 22.8, -14, 0, 180 }, cave = { 7.6, -14, -2.15, 270 }, throne = { 12.6, -14, -13.2, 180 }, chapel = { 16.4, -14, -32.0, 240 }, dark = { 39, -14, -8.4, 180 }, room = { 30.4, -14, -30.9, 180 }, nave = { 22.8, -14, -54.8, 180 }, gate = { 29.8, -14, -42.3, 180 },
	shibuya = { 0, 0, 9, 180, from = "shibuya" }, bank = { 1.5, 0, 7.6, 180, from = "bank" }, jeru = { 0, 0, 2.6, 180, from = "jeru" }, lane = { .5, 0, 2.6, 180, from = "lane" },
}
--- 行き先の、床の上の位置と向き。wide（m）だけ左右にずらせる
local function goal(name, wide) local g = GOAL[name] local a = math.rad(g[4]) return (g.from and PLACE[g.from] or lot(0, 0, 0)) * CFrame.new(Vector3.new(g[1], g[2], g[3]) * 3.5) * CFrame.Angles(0, a + math.pi, 0) * CFrame.new((wide or 0) * 3.5, 0, 0) end
-- スキン。一覧に出す順に { 姿（MV の人。chef は食堂の料理人）, 名前, すその長い服なら足の振りの大きさ }。名前は、原作のほうの呼び名
local SKIN = { { "c3", "野獣先輩" }, { "king", "野獣先輩\n（王）", .3 }, { "c4", "MUR" }, { "c5", "KMR" }, { "c2", "遠野" }, { "c1", "やっほり\nくん" }, { "purple", "TNOK" }, { "polo", "SGW" }, { "chef", "中野くん", .2 }, { "angel", "GO" }, { "lizard", "レシート\nリザード" }, { "shades", "イニ義893" }, { "cop1", "SKGC" } }
--- 食堂にいるか
local function dining(char) local h = char and char:FindFirstChild("HumanoidRootPart") if not h then return false end local q = h.Position / 3.5 - LOT return q.X > -18.6 and q.X < -5.2 and q.Y > 4.8 and q.Y < 10.4 and q.Z > -14.7 and q.Z < -1 end
