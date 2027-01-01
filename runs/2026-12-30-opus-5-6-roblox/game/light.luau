-- 場所ごとの光。屋上は、くもり空のやわらかい昼。食堂は、奥の窓から日が入る石の部屋
local MOOD = {
	roof = {
		Lighting = { ClockTime = 13, GeographicLatitude = 52, Brightness = 1.9, ExposureCompensation = .2, Ambient = rgb(100, 100, 104), OutdoorAmbient = rgb(128, 127, 132), ColorShift_Top = rgb(255, 246, 236), EnvironmentDiffuseScale = .2, EnvironmentSpecularScale = .8 },   -- 日の向きは、元のコードの主光（ほぼ真上、少し手前の左）に合う値を総当たりで求めた
		Atmosphere = { Density = .32, Offset = .1, Color = rgb(196, 199, 208), Decay = rgb(172, 178, 190), Glare = 0, Haze = 2 },
		ColorCorrectionEffect = { Contrast = .06, Saturation = -.06, Brightness = 0, TintColor = rgb(255, 255, 255) },
		BloomEffect = { Intensity = .25, Size = 24, Threshold = 1.6 },
	},
	hall = {
		Lighting = { ClockTime = 12.3, GeographicLatitude = -32, Brightness = 3, ExposureCompensation = .1, Ambient = rgb(108, 103, 94), OutdoorAmbient = rgb(108, 103, 94), ColorShift_Top = rgb(255, 227, 180), EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = .25 },
		Atmosphere = { Density = 0, Offset = 0, Color = rgb(196, 199, 208), Decay = rgb(172, 178, 190), Glare = 0, Haze = 0 },
		ColorCorrectionEffect = { Contrast = .08, Saturation = .04, Brightness = 0, TintColor = rgb(255, 248, 236) },
		BloomEffect = { Intensity = .55, Size = 40, Threshold = 1.15 },
	},
}
MOOD.play = table.clone(MOOD.hall)   -- 歩いて遊ぶときの食堂。動画のカメラより明るくして、投げ合いを見やすくする
MOOD.play.Lighting = table.clone(MOOD.hall.Lighting) MOOD.play.Lighting.ExposureCompensation, MOOD.play.Lighting.Ambient, MOOD.play.Lighting.OutdoorAmbient = .38, rgb(146, 137, 122), rgb(146, 137, 122)
MOOD.play.BloomEffect = { Intensity = .38, Size = 40, Threshold = 1.55 }
local function mood(name)
	for class, props in MOOD[name] do local o = class == "Lighting" and Lighting or Lighting:FindFirstChildOfClass(class) for k, v in props do o[k] = v end end
end
