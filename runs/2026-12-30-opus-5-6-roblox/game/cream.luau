-- 画面にかかるカスタードの絵。ふちは波打たせ、下へ3本垂らし、左上からの光でふくらみをつける
local W, H, h = 220, 260, {} local PINS, DOTS = { { 70, 176, 11 }, { 112, 222, 13 }, { 148, 196, 9 } }, { { 26, 44, 9 }, { 196, 60, 11 }, { 188, 172, 8 }, { 30, 158, 7 }, { 120, 12, 6 } }
local function far(x, y)
	local dx, dy = x - 110, y - 100 local a, r = math.atan2(dy, dx), math.sqrt(dx * dx + dy * dy)
	local d = r - (68 + 10 * math.sin(a * 3 + 1.3) + 8 * math.sin(a * 5 + .4) + 5 * math.sin(a * 8 + 2))
	for _, q in PINS do local e = math.sqrt((x - q[1]) ^ 2 + (y - clamp(y, 100, q[2])) ^ 2) - q[3] * (.75 + .25 * smooth((y - q[2] + 40) / 40)) local k = math.max(16 - math.abs(d - e), 0) / 16 d = math.min(d, e) - k * k * 4 end
	for _, q in DOTS do d = math.min(d, math.sqrt((x - q[1]) ^ 2 + (y - q[2]) ^ 2) - q[3]) end
	return d
end
local function up(x, y) return h[clamp(y, 0, H - 1) * W + clamp(x, 0, W - 1)] end
for y = 0, H - 1 do for x = 0, W - 1 do local t = clamp(-far(x + .5, y + .5) / 24, 0, 1) h[y * W + x] = math.sqrt(1 - (1 - t) ^ 2) * 16 + math.sin(x * .11 + math.sin(y * .07) * 2) * math.sin(y * .09) * 1.6 * t end if y % 16 == 15 then task.wait() end end
local pic = picture(W, H, function(x, y)
	local nx, ny = up(x - 2, y) - up(x + 2, y), up(x, y - 2) - up(x, y + 2) local l = math.sqrt(nx * nx + ny * ny + 9) local lit = clamp((-nx * .45 - ny * .6 + 3 * .66) / l, 0, 1) local shine = lit ^ 40 * 26
	local r, g, b = 214 + 40 * lit, 152 + 72 * lit, 46 + 84 * lit
	for _, q in { { 78, 72 }, { 140, 92 } } do local dx, dy = (x - q[1]) / 13, (y - q[2]) / 13 local s = dx * dx + dy * dy if s < 1 then local k = clamp(.35 + .75 * (-dx * .5 - dy * .6 + math.sqrt(1 - s) * .6), 0, 1) r, g, b, shine = 226 * k + 20, 30 * k, 36 * k, k ^ 20 * 160 end end
	return r + shine, g + shine, b + shine, clamp(.5 - far(x + .5, y + .5), 0, 1) * 255
end)
local root = workspace.INMU.Hall
if root:FindFirstChild("Cream") then root.Cream:Destroy() end
local o = Instance.new("ImageLabel") o.Name, o.ImageContent, o.Parent = "Cream", fixed(pic), root
return "カスタードの絵"
