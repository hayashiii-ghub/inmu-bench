-- トカゲの部屋。奥の壁は z = -2.3、左は緑のブラインド、右は白い壁。床の落とし戸は x ±.95、z -.85〜.15
set "toko"
for k = 0, 21 do local z0 = -2.3 + k * .30 local c = vary("4a2f20", .025) local function plank(x0, x1) slab(x0, -.06, z0, x1, 0, z0 + .285, M.WoodPlanks, c, { Reflectance = .03 }) end if z0 > -.90 and z0 < .10 then plank(-5, -.95) plank(.95, 5) else plank(-5, 5) end end
slab(-5, -3.2, -3, -.99, -.06, 5, M.Wood, "2a1a12") slab(.99, -3.2, -3, 5, -.06, 5, M.Wood, "2a1a12") slab(-1, -3.2, -3, 1, -.06, -.86, M.Wood, "2a1a12") slab(-1, -3.2, .16, 1, -.06, 5, M.Wood, "2a1a12") slab(-1, -3.3, -1, 1, -3.2, 1, M.SmoothPlastic, "050505")
slab(-5, 0, -2.5, 5, 3.2, -2.3, M.SmoothPlastic, "eceae6") slab(5, 0, -2.5, 5.2, 3.2, 4.5, M.SmoothPlastic, "e6e4e0") slab(-5.2, 0, -2.5, -5, 3.2, 4.5, M.SmoothPlastic, "7fc4a4") slab(-5, 3.2, -2.5, 5, 3.4, 4.5, M.SmoothPlastic, "f0efec")
for k = 0, 62 do box(V(4.25, .046, .012), CF(-2.85, .04 + k * .05, -2.24) * A(.35, 0, 0), M.SmoothPlastic, vary("86cbaa", .012), FLAT) end for _, x in { -4.0, -2.35, -.95 } do slab(x - .008, 0, -2.225, x + .008, 3.2, -2.215, M.SmoothPlastic, "e8f4ee", FLAT) end slab(-5, 3.05, -2.3, -.7, 3.2, -2.15, M.SmoothPlastic, "a6d8c0", FLAT)
slab(-5, 0, -2.29, 5, .09, -2.24, M.SmoothPlastic, "d8d6d2", FLAT)
-- 黒いビニールをかぶせたソファ
do
	local m = new() m:grid(44, 26, function(u, v)
		local x = -1.75 + u * 3.3 local s = v * 2.9 local y, z if s < .75 then y, z = .10 + s, -2.0 elseif s < .95 then y, z = .85, -2.0 + (s - .75) elseif s < 1.4 then y, z = .85 - (s - .95) * .86, -1.80 + (s - .95) * .12 elseif s < 2.2 then y, z = .46, -1.75 + (s - 1.4) else y, z = math.max(.02, .46 - (s - 2.2) * .8), -.95 + (s - 2.2) * .06 end
		local arm = smooth((math.abs(u - .5) - .40) / .05) if s > .95 and s < 2.4 then y += arm * .20 end
		return V(x + .03 * noise(u * 9, v * 9, 1), math.max(.01, y + .055 * noise(u * 13, v * 11, 2) + .025 * noise(u * 31, v * 26, 3)), z + .06 * noise(u * 11, v * 13, 4) + .02 * noise(u * 29, v * 31, 5))
	end) m:done(M.SmoothPlastic, hex "101114", { Reflectance = .10, DoubleSided = true })
end
for _, g in { 1, -1 } do group(g > 0 and "flapL" or "flapR") for k = 0, 3 do slab(g > 0 and -.94 or .005, -.055, -.845 + k * .25, g > 0 and -.005 or .94, -.005, -.605 + k * .25, M.WoodPlanks, vary("4a2f20", .02)) end close() end
glow(V(.6, 2.7, 1.8), 10, 1.15, "fff6ea") glow(V(-2.6, 2.6, .6), 9, .7, "f2fff6", { Shadows = false }) spot(V(1.4, 2.6, 4.2), V(0, .8, -.8), 70, 12, 1.4, "fff4e6")
return finish()
