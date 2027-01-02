-- 全員に共通の所: 場所の行き来、踊っている印、パイの当たり、料理人、命中の数
local Players, Run, net = game:GetService("Players"), game:GetService("RunService"), game:GetService("ReplicatedStorage"):WaitForChild("InmuNet")
local S, HALL, rng = 3.5, CFrame.new(Vector3.new(0, -5.8, .5) * 3.5), Random.new()
local GRAVITY, SPEED, GAP, WINDUP = 60, 50, .45, .5   -- パイの落ち方と速さ、次を投げられるまでの間、料理人の構え（秒）
local CHEF = (HALL * CFrame.new(Vector3.new(.72, 1.35, .30) * S)).Position
local function now() return workspace:GetServerTimeNow() end

-- ───── 出入り ─────
local function arrive(player, name)
	local char = player.Character if not char or not char.PrimaryPart then return end
	char:SetAttribute("Dance", nil)
	char:PivotTo(goal(name, rng:NextNumber(-.5, .5)) * CFrame.new(0, char.PrimaryPart.Size.Y / 2 + (char:FindFirstChildOfClass("Humanoid") or { HipHeight = 2 }).HipHeight + .1, 0))
end
-- 遊ぶ人どうしは、すり抜ける。せまい階段や廊下に集まっても、つまらないように
local Physics = game:GetService("PhysicsService") Physics:RegisterCollisionGroup("Player") Physics:CollisionGroupSetCollidable("Player", "Player", false)
local function pass(char) local function f(o) if o:IsA("BasePart") then o.CollisionGroup = "Player" end end char.DescendantAdded:Connect(f) for _, o in char:GetDescendants() do f(o) end end
-- 部屋や道を囲む見えない壁は、パイだけ通す。宙に貼りついて見えるので（車や手すりのまわりの低い物は、通さない）
-- 階段の段は、遊ぶ人だけ通す。段を1つずつ乗りこえると体がはねるので、かぶせてある見えない坂（Ramp）を歩かせる
for _, n in { "Fence", "Pie", "Step" } do Physics:RegisterCollisionGroup(n) end Physics:CollisionGroupSetCollidable("Fence", "Pie", false) Physics:CollisionGroupSetCollidable("Step", "Player", false)
for _, o in workspace.INMU:GetDescendants() do if o.Name == "Lid" or o.Name == "Ramp" or o.Name == "Fence" and o.Size.Y > 3 * S then o.CollisionGroup = "Fence" elseif o.Name == "Step" then o.CollisionGroup = "Step" end end
local joined = 0
local function join(player)
	player.CharacterAdded:Connect(pass) if player.Character then pass(player.Character) end
	player.RespawnLocation = workspace.INMU.Spawn["P" .. joined % 15] joined += 1
	local board, count = Instance.new("Folder"), Instance.new("IntValue") board.Name, count.Name = "leaderstats", "命中" count.Parent, board.Parent = board, player
end
Players.PlayerAdded:Connect(join) for _, p in Players:GetPlayers() do join(p) end

-- ───── パイ ─────
local pies, id, thrower = {}, 0, {}   -- thrower は、まだ命中に数えていないパイを投げた人
--- from から to へ、山なりに届く速さで投げる
local function launch(from, to, char, by)
	local d = to - from local T = math.clamp(d.Magnitude / SPEED, .2, 1.8)
	local rule = RaycastParams.new() rule.FilterType, rule.FilterDescendantsInstances = Enum.RaycastFilterType.Exclude, { char } rule.CollisionGroup = "Pie"
	-- 天井の低い所では、山の頂上が天井に当たらないように、低く速く飛ばす
	local up = workspace:Raycast(from + d / 2, Vector3.yAxis * 25, rule) if up then T = math.min(T, math.sqrt(8 * math.max(up.Distance - 1, .3) / GRAVITY)) end
	id += 1 pies[id] = { from = from, v = d / T + Vector3.yAxis * GRAVITY * T / 2, t = now(), at = from, rule = rule }
	local k = id thrower[k] = by task.delay(6, function() thrower[k] = nil end)
	net:FireAllClients("pie", id, from, pies[id].v, pies[id].t, char)
end
local function count(k) local by = thrower[k] thrower[k] = nil if by and by.Parent then by.leaderstats["命中"].Value += 1 end end
Run.Heartbeat:Connect(function()
	for k, q in pies do
		local t = now() - q.t local p = q.from + q.v * t - Vector3.yAxis * GRAVITY * t * t / 2
		local hit = workspace:Spherecast(q.at, .5, p - q.at, q.rule) q.at = p
		if hit or t > 4 then
			pies[k] = nil
			local model = hit and hit.Instance:FindFirstAncestorOfClass("Model") local folk = hit and hit.Instance.Name == "Hit"
			local target = model and (folk or model:FindFirstChildOfClass("Humanoid")) and model or nil
			-- 遊ぶ人は、正面（左右60度まで）から飛んできたときだけ、顔に当たったことにする
			local front = target and (folk or (q.v * Vector3.new(1, 0, 1)).Unit:Dot(target:GetPivot().LookVector) < -.5)
			net:FireAllClients("hit", k, hit and hit.Position or p, hit and hit.Normal or Vector3.yAxis, target, front)
			if front then count(k) end
		end
	end
end)

-- ───── 遊ぶ人からの合図。値は信用せず、場所・間隔・距離を確かめる ─────
local last, moved, wore, masked = {}, {}, {}, {}
Players.PlayerRemoving:Connect(function(p) last[p], moved[p], wore[p], masked[p] = nil, nil, nil, nil end)
local ASK = {}
function ASK.dance(player, on) player.Character:SetAttribute("Dance", on == true or nil) end
function ASK.go(player, name) if type(name) == "string" and GOAL[name] and now() - (moved[player] or 0) > .5 then moved[player] = now() arrive(player, name) end end
--- スキンは、体が生き返っても残るように、人のほうに印をつける。name が無ければ、もとの姿
function ASK.skin(player, name)
	local ok = name == nil for _, q in SKIN do ok = ok or q[1] == name end
	if ok and now() - (wore[player] or 0) > .3 then wore[player] = now() player:SetAttribute("Skin", name) end
end
--- 顔までスキンの人になるか。印が無ければ、自分の顔のまま
function ASK.mask(player, on) if now() - (masked[player] or 0) > .3 then masked[player] = now() player:SetAttribute("Mask", on == true or nil) end end
function ASK.throw(player, to)
	local char = player.Character local head = char:FindFirstChild("Head")
	if typeof(to) ~= "Vector3" or to ~= to or not head or now() - (last[player] or 0) < GAP then return end
	local d = to - head.Position if d.Magnitude < .5 then return end if d.Magnitude > 90 then to = head.Position + d.Unit * 90 end
	last[player] = now()
	launch(head.Position + d.Unit * 1.4 + Vector3.new(0, .2, 0), to, char, player)
end
--- MV の人たちは、遊ぶ人の側だけで動いているので、当たったことを投げた人から知らせてもらう
function ASK.struck(player, k) if type(k) == "number" and thrower[k] == player then count(k) end end
net.OnServerEvent:Connect(function(player, what, value) local f, human = ASK[what], player.Character and player.Character:FindFirstChildOfClass("Humanoid") if f and human and human.Health > 0 then f(player, value) end end)

-- ───── 料理人。食堂にいるだれかへ、ときどき投げてくる ─────
while true do
	task.wait(rng:NextNumber(4.5, 8))
	local list = {} for _, p in Players:GetPlayers() do if dining(p.Character) and p.Character:FindFirstChild("Head") then list[#list + 1] = p.Character end end
	if #list > 0 then
		local char = list[rng:NextInteger(1, #list)] net:FireAllClients("chef", char, now())
		task.wait(WINDUP)
		if char:FindFirstChild("Head") then launch(CHEF, char.Head.Position, workspace.INMU.Folk["6"], nil) end
	end
end
