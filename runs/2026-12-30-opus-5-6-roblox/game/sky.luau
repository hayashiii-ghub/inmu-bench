-- 空と、画面全体の仕上げ
for _, c in Lighting:GetChildren() do c:Destroy() end
for _, n in { "Probe", "Baseplate", "SpawnLocation" } do local p = workspace:FindFirstChild(n) if p then p:Destroy() end end
for _, c in workspace.Terrain:GetChildren() do if c:IsA("Clouds") then c:Destroy() end end
Lighting.LightingStyle = Enum.LightingStyle.Realistic Lighting.PrioritizeLightingQuality = true
Lighting.ShadowSoftness, Lighting.GlobalShadows = 1, true
local function add(class, props, parent) local o = Instance.new(class) for k, v in props do o[k] = v end o.Parent = parent or Lighting end
add("Clouds", { Cover = .90, Density = .13, Color = rgb(245, 248, 255) }, workspace.Terrain)
add("Atmosphere", {}) add("ColorCorrectionEffect", {}) add("BloomEffect", {})
add("DepthOfFieldEffect", { FocusDistance = 16, InFocusRadius = 26, NearIntensity = 0, FarIntensity = .22 })
mood("roof")
return "ok"
