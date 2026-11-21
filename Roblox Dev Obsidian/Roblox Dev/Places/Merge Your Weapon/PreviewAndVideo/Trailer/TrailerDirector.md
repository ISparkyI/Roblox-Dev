---
tags: [trailer, removed, script, client]
place: StarterPlayer/StarterPlayerScripts/TrailerDirector
type: LocalScript
---
# TrailerDirector (removed)
Client side: camera, titles, music, fades, timeline. Restore as a **LocalScript** named `TrailerDirector` in
`StarterPlayer/StarterPlayerScripts`. Start: **F8** or the red **PLAY TRAILER** button (top right) in Play mode.
See [[Places/Merge Your Weapon/PreviewAndVideo/Trailer/Trailer - Restore Guide|Trailer - Restore Guide]].

```lua
-- TrailerDirector (Studio only): plays the ~20 s game trailer in Play mode. Press F8, start screen recording
-- (OBS / Roblox recorder) during the 3-2-1, the whole trailer then plays by itself with the game's real merges,
-- fights, crates, VFX, music and sounds. Server side: ServerScriptService/TrailerService.
local RunService = game:GetService("RunService")
if not RunService:IsStudio() then return end
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")
local TS = game:GetService("TweenService")
local StarterGui = game:GetService("StarterGui")
local K = require(RS:WaitForChild("UIKit"))
local NF = require(RS:WaitForChild("NumberFormat"))
local RE = RS:WaitForChild("Remotes"):WaitForChild("TrailerCtl", 30)
local player = Players.LocalPlayer
local pg = player:WaitForChild("PlayerGui")
local PLOTS = workspace:WaitForChild("Spawn"):WaitForChild("Plots")
local ZONES = workspace:WaitForChild("Zones")
local running = false

-- overlay ------------------------------------------------------------------------------------------------------------
local gui = Instance.new("ScreenGui")
gui.Name = "TrailerUI" gui.ResetOnSpawn = false gui.IgnoreGuiInset = true gui.DisplayOrder = 500 gui.Enabled = false
gui.Parent = pg
local root = Instance.new("Frame") root.BackgroundTransparency = 1 root.Size = UDim2.fromScale(1, 1) root.Parent = gui
local sc = Instance.new("UIScale") sc.Parent = root
local function rescale()
	local vp = workspace.CurrentCamera.ViewportSize
	sc.Scale = vp.Y / 1080
	root.Size = UDim2.fromOffset(vp.X / sc.Scale, vp.Y / sc.Scale)
end
workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(rescale)
rescale()
local flash = Instance.new("Frame") flash.BackgroundColor3 = Color3.new(1, 1, 1) flash.BackgroundTransparency = 1 flash.Size = UDim2.fromScale(1, 1) flash.ZIndex = 50 flash.BorderSizePixel = 0 flash.Parent = gui

local function title(text, size, ypos, color, dur, xpos)
	local h = Instance.new("Frame") h.BackgroundTransparency = 1 h.AnchorPoint = Vector2.new(0.5, 0.5)
	h.Size = UDim2.fromOffset(1800, size * 1.4) h.Position = UDim2.new(xpos or 0.5, 0, ypos, 0) h.ZIndex = 20 h.Parent = root
	local s = Instance.new("UIScale") s.Scale = 0.2 s.Parent = h
	K.label(h, text, size, { size = UDim2.fromScale(1, 1), z = 21, color = color, localize = false, stroke = math.floor(size / 7) })
	h.Rotation = math.random(-4, 4)
	TS:Create(s, TweenInfo.new(0.28, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
	K.sfx("popHi")
	task.delay(dur or 1.2, function()
		TS:Create(s, TweenInfo.new(0.15, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Scale = 0 }):Play()
		task.delay(0.16, function() h:Destroy() end)
	end)
	return h
end
-- scene change: quick fade to black and back (the cut + teleports happen while it is black)
local fadeF = Instance.new("Frame")
fadeF.Name = "Fade" fadeF.Size = UDim2.fromScale(1, 1) fadeF.BackgroundColor3 = Color3.new(0, 0, 0)
fadeF.BackgroundTransparency = 1 fadeF.BorderSizePixel = 0 fadeF.ZIndex = 40 fadeF.Parent = gui
local function wipe()
	TS:Create(fadeF, TweenInfo.new(0.15, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { BackgroundTransparency = 0 }):Play()
	task.delay(0.24, function()
		TS:Create(fadeF, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 }):Play()
	end)
end
local function whiteFlash(a)
	flash.BackgroundTransparency = a or 0.3
	TS:Create(flash, TweenInfo.new(0.25), { BackgroundTransparency = 1 }):Play()
end

-- camera --------------------------------------------------------------------------------------------------------------
local camConn
local function camStop() if camConn then camConn:Disconnect() camConn = nil end end
local function ease(t) return t < 0.5 and 4 * t * t * t or 1 - (-2 * t + 2) ^ 3 / 2 end
-- getA / getB: functions -> CFrame (so shots can follow moving things); fov optional {a, b}
local function shot(getA, getB, dur, fov, style)
	camStop()
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Scriptable
	local t0 = os.clock()
	camConn = RunService.RenderStepped:Connect(function()
		local k = math.clamp((os.clock() - t0) / dur, 0, 1)
		local e = style == "linear" and k or style == "out" and (1 - (1 - k) ^ 3) or ease(k)
		cam = workspace.CurrentCamera
		if cam.CameraType ~= Enum.CameraType.Scriptable then cam.CameraType = Enum.CameraType.Scriptable end
		cam.CFrame = getA():Lerp(getB(), e)
		if fov then cam.FieldOfView = fov[1] + (fov[2] - fov[1]) * e end
	end)
end
local function C(cf) return function() return cf end end
local function rootCF()
	local r = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not r then return CFrame.new() end
	local _, y = r.CFrame:ToEulerAnglesYXZ()
	return CFrame.new(r.Position) * CFrame.Angles(0, y, 0)
end
local function rel(off, lookOff) -- camera at rootCF*off looking at rootCF*lookOff
	return function()
		local b = rootCF()
		return CFrame.lookAt((b * CFrame.new(off)).Position, (b * CFrame.new(lookOff)).Position)
	end
end

-- hide everything else --------------------------------------------------------------------------------------------------
local hideConn
local function hideUI(on)
	pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, not on) end)
	UIS.MouseIconEnabled = not on
	if hideConn then hideConn:Disconnect() hideConn = nil end
	local hidden = {}
	if on then
		hideConn = RunService.RenderStepped:Connect(function()
			for _, g in pg:GetChildren() do
				if g:IsA("ScreenGui") and g ~= gui and g.Enabled and g.Name ~= "CratePopUI" then g.Enabled = false hidden[g] = true end
			end
		end)
	end
	return hidden
end

-- timeline ----------------------------------------------------------------------------------------------------------------
local T0
local function at(t) while os.clock() - T0 < t do RunService.Heartbeat:Wait() end end

local function field()
	local plot = PLOTS:FindFirstChild("Plot" .. tostring(player:GetAttribute("PlotId")))
	return plot and plot:FindFirstChild("Base") and plot.Base:FindFirstChild("Field")
end
local function F(x, y, z) local f = field() return f.CFrame * CFrame.new(x, y, z) end
local function FL(pos, look) local f = field() return CFrame.lookAt((f.CFrame * CFrame.new(pos)).Position, (f.CFrame * CFrame.new(look)).Position) end

local HOOK_STICK, HOOK_TITAN = Vector3.new(-20, 0, 8), Vector3.new(-6, 0, 8)
local MERGE = Vector3.new(14, 0, -4)

local function play()
	if running then return end
	running = true
	local f = field()
	if not f then warn("[Trailer] no plot") running = false return end
	-- prep: big weapons for the fights, a full plot for the last shot
	RE:FireServer("prep")
	RE:FireServer("plot")
	task.wait(0.6)
	RE:FireServer("clear")
	task.wait(0.4)
	player:SetAttribute("HideWeaponNames", true)
	local hx, hz = f.Size.X / 2 - 6, f.Size.Z / 2 - 6
	local tiers = { 34, 33, 32, 31, 30, 28, 26, 24, 22, 20, 18, 16, 14, 12, 10, 9, 8, 6, 5, 3 }
	local i = 0
	for gx = -hx, hx, 11 do
		for _, gz in { -hz, hz } do
			i += 1
			RE:FireServer("spawn", tiers[(i - 1) % #tiers + 1], Vector3.new(gx, 0, gz))
			task.wait(0.03)
		end
	end
	local mx0 = f.Position.X < 0 and 1 or -1
	local muz0 = Vector3.new(0, 0, mx0)
	local hookBase = f.CFrame:PointToWorldSpace(Vector3.new(-14, 0, 8))
	local stickPos, titanPos = hookBase + muz0 * 8, hookBase - muz0 * 9
	RE:FireServer("spawn", 1, f.CFrame:PointToObjectSpace(stickPos))
	RE:FireServer("spawn", 35, f.CFrame:PointToObjectSpace(titanPos))
	RE:FireServer("park")
	-- zombies of every zone in the trailer: up and standing before the shots (they never reset during the trailer)
	RE:FireServer("zones", { 1, 3, 4, 5, 7, 9, 10 })
	-- stream the far places in
	for n = 1, 10 do
		local z = ZONES:FindFirstChild("Zone" .. n)
		local s = z and z.Markers:FindFirstChild("FightStart")
		if s then pcall(function() player:RequestStreamAroundAsync(s.Position, 2) end) end
	end
	pcall(function() player:RequestStreamAroundAsync(Vector3.new(0, 10, 2080), 2) end)
	local hidden = hideUI(true)
	gui.Enabled = true
	-- 3-2-1 (cut it out of the video)
	for n = 3, 1, -1 do
		local h = title(tostring(n), 90, 0.9, Color3.fromHex("FF5A5A"), 0.7, 0.95)
		task.wait(1)
	end
	task.wait(0.3)
	-- music: one of the game's tracks (already loaded by the lobby player); the lobby music is paused meanwhile
	local SSv = game:GetService("SoundService")
	local paused = {}
	for _, snd in SSv:GetChildren() do
		if snd:IsA("Sound") and snd:GetAttribute("IsMusic") and snd.Playing then snd:Pause() paused[snd] = true end
	end
	local src = SSv:FindFirstChild("LobbyMusic") and SSv.LobbyMusic:FindFirstChild("Urban Cool")
	local music = src and src:Clone() or Instance.new("Sound")
	if not src then music.SoundId = "rbxassetid://1845308040" end
	music.Name = "TrailerMusic" music.Looped = false music.SoundGroup = nil music.Volume = 1.1
	music.Parent = SSv
	if not music.IsLoaded then music.Loaded:Wait() end
	music.TimePosition = 0 music:Play()
	local function whoosh()
		local w = SSv:FindFirstChild("BoostWhoosh")
		if not w then return end
		local c = w:Clone() c.Volume = 0.5 c.Looped = false c.Parent = SSv c:Play()
		TS:Create(c, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Volume = 0 }):Play()
		task.delay(0.5, function() c:Destroy() end)
	end
	-- side views: weapons on the plot point at the road (world X); the camera looks along world Z so the muzzle
	-- is on the LEFT of the screen
	local fw = field()
	local mx = fw.Position.X < 0 and 1 or -1
	-- weapons lie along world Z, muzzle = +Z on plots at -X (mirrored on +X): look along X -> muzzle on the left
	local look = Vector3.new(-mx, 0, 0)
	local muz = Vector3.new(0, 0, mx)
	local function side(centre, dist, height, sideways)
		local pos = centre - look * dist + Vector3.new(0, height, 0) + muz * (sideways or 0)
		return CFrame.lookAt(pos, centre)
	end
	local stickW = stickPos + Vector3.new(0, 1.5, 0)
	local titanW = titanPos + Vector3.new(0, 3, 0)
	local mergeW = fw.CFrame:PointToWorldSpace(MERGE) - muz * 4.5 + Vector3.new(0, 1, 0)
	T0 = os.clock()
	player:SetAttribute("TrailerT0", T0)
	task.spawn(function()
		for _, cut in { 2.8, 8.8, 11.8, 13.7, 15.6, 17.5, 19.4, 23.6, 27.2, 29.6 } do
			at(cut - 0.21)
			if not running then return end
			wipe()
		end
	end)

	-- 1) HOOK 0.0 - 2.8: a tiny stick ... camera flies back: a huge Titan Cannon next to it
	shot(C(side(stickW, 13, 10, 1)), C(side(stickW, 12, 9, 0)), 1.2, { 50, 48 }, "linear")
	title("FROM THIS...", 110, 0.18, Color3.new(1, 1, 1), 1.0)
	at(1.2)
	whoosh()
	shot(C(side(stickW, 12, 9, 0)), C(side(titanW, 15, 13, 0)), 0.8, { 48, 55 }, "out")
	at(1.5)
	title("TO THIS!", 140, 0.18, Color3.fromHex("FFD84A"), 1.2)
	whiteFlash(0.5)

	-- 2) MERGES 2.8 - 8.8: 4 merges, 1.5 s each (pair pops -> one flies into the other -> flash -> the new weapon)
	at(2.8)
	whoosh()
	local orbit0 = os.clock()
	local zoom, zoomTo = 1, 1
	local zc = RunService.RenderStepped:Connect(function(dt) zoom += (zoomTo - zoom) * math.min(1, dt * 4) end)
	task.delay(6.2, function() zc:Disconnect() end)
	shot(function()
		local a = (os.clock() - orbit0) * 0.22
		return side(mergeW, 13 * zoom, 15 * zoom, math.sin(a) * 4)
	end, function()
		local a = (os.clock() - orbit0) * 0.22
		return side(mergeW, 11 * zoom, 13 * zoom, math.sin(a) * 4)
	end, 6.0, { 55, 50 }, "linear")
	-- {time, tier, camera zoom: bigger weapons -> camera further away}
	local seq = { { 2.9, 1, 1 }, { 4.4, 9, 1.1 }, { 5.9, 20, 1.35 }, { 7.4, 34, 1.9 } }
	for k, m in seq do
		at(m[1] - 0.5)
		zoomTo = m[3]
		at(m[1])
		RE:FireServer("merge", m[2], MERGE)
		task.delay(0.95, function() whiteFlash(0.6) end)
		if k == 1 then task.delay(0.95, function() title("MERGE!", 150, 0.2, Color3.fromHex("7CF04A"), 1.2) end) end
	end
	at(8.0)
	title("TIER 1  >  TIER 35", 100, 0.2, Color3.fromHex("FFD84A"), 1.0)
	at(8.5)
	RE:FireServer("tp", 1, -6)

	-- 3) FIGHT Zone 1 8.8 - 11.8
	at(8.8)
	whoosh()
	shot(rel(Vector3.new(11, 8, 13), Vector3.new(-3, 1, -16)), rel(Vector3.new(8, 7, 9), Vector3.new(-3, 1, -18)), 3.0, { 60, 56 })
	at(9.1)
	title("FIGHT ZOMBIES!", 120, 0.18, Color3.fromHex("FF5A5A"), 2.0)

	-- 4) ZONES montage 11.8 - 19.4 (1.9 s each)
	local zs = { 3, 4, 7, 10 }
	-- behind-and-to-the-side (3/4 view): the player + his weapons in the lower corner, the zombies ahead in the middle
	local angles = { { Vector3.new(10, 8, 12), Vector3.new(-3, 1, -16) }, { Vector3.new(-10, 8, 12), Vector3.new(3, 1, -16) },
		{ Vector3.new(10, 9, 13), Vector3.new(-3, 1, -18) }, { Vector3.new(-10, 8, 12), Vector3.new(3, 1, -16) } }
	at(11.77)
	RE:FireServer("tp", zs[1], 4)
	for k, n in zs do
		at(11.8 + (k - 1) * 1.9)
		if k < #zs then task.delay(1.87, function() RE:FireServer("tp", zs[k + 1], 4) end) end
		local an = angles[k]
		shot(rel(an[1], an[2]), rel(an[1] * Vector3.new(0.8, 0.9, 0.7), an[2]), 1.9, { 62, 58 }, "linear")
		if k == 1 then title("10 ZONES", 130, 0.18, Color3.new(1, 1, 1), 4.5) end
	end

	-- 5) CRATES 16.6 - 20.8
	at(19.37)
	RE:FireServer("stage")
	at(19.42)
	RE:FireServer("crates", { 3, 5, 6, 8, 9, 10 })
	local bloom = game:GetService("Lighting"):FindFirstChildOfClass("BloomEffect")
	local bloomI = bloom and bloom.Intensity
	if bloom then bloom.Intensity = bloomI * 0.35 task.delay(5, function() bloom.Intensity = bloomI end) end
	at(19.4)
	whoosh()
	shot(rel(Vector3.new(4, 16, -24), Vector3.new(0, 1, -5)), rel(Vector3.new(-3, 13, -20), Vector3.new(0, 1.5, -5)), 4.2, { 58, 55 })
	at(19.8)
	title("LOOT CRATES!", 120, 0.18, Color3.fromHex("FFD84A"), 2.4)

	-- 6) BIG FIGHT 20.8 - 24.4 + cash counter
	at(23.57)
	RE:FireServer("tp", 9, 10)
	at(23.6)
	whoosh()
	shot(rel(Vector3.new(-11, 8, 13), Vector3.new(0, 1.5, -20)), rel(Vector3.new(9, 8, 11), Vector3.new(0, 1.5, -20)), 3.6, { 66, 62 })
	whiteFlash(0.4)
	title("BECOME UNSTOPPABLE!", 110, 0.16, Color3.fromHex("FF5A5A"), 3.0)
	RE:FireServer("killall", 9, 2.6)
	do
		local h = Instance.new("Frame") h.BackgroundTransparency = 1 h.AnchorPoint = Vector2.new(0.5, 0.5) h.Size = UDim2.fromOffset(1000, 130) h.Position = UDim2.fromScale(0.5, 0.82) h.Parent = root
		local _, set = K.label(h, "$0", 110, { size = UDim2.fromScale(1, 1), z = 21, color = Color3.fromHex("7CF04A"), localize = false, stroke = 14 })
		local c0 = os.clock()
		task.spawn(function()
			while os.clock() - c0 < 3.3 do
				local k = (os.clock() - c0) / 3.3
				set("$" .. NF.short(math.floor(10 ^ (3 + k * 9.0))))
				RunService.Heartbeat:Wait()
			end
			h:Destroy()
		end)
	end

	-- 7) PORTAL 24.4 - 26.8
	at(27.17)
	RE:FireServer("tp", 11)
	at(27.2)
	whoosh()
	shot(C(CFrame.lookAt(Vector3.new(18, 30, 1995), Vector3.new(0, 19, 2100))), C(CFrame.lookAt(Vector3.new(4, 21, 2070), Vector3.new(0, 19, 2100))), 2.4, { 60, 70 })
	at(27.5)
	title("WORLD 2 SOON...", 100, 0.82, Color3.fromHex("C77DFF"), 1.9)

	-- 8) LOGO 26.8 - 30.5
	at(29.4)
	RE:FireServer("park")
	at(29.6)
	whiteFlash(0)
	shot(C(FL(Vector3.new(-30, 40, -60), Vector3.new(0, 0, 0))), C(FL(Vector3.new(-12, 26, -44), Vector3.new(0, 0, 4))), 3.7, { 60, 55 }, "out")
	at(29.8)
	title("MERGE YOUR WEAPON", 150, 0.36, Color3.fromHex("FFD84A"), 3.3)
	at(30.5)
	title("PLAY NOW!", 120, 0.62, Color3.fromHex("7CF04A"), 2.6)
	at(33.3)

	-- back to normal
	camStop()
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Custom cam.FieldOfView = 70
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if hum then cam.CameraSubject = hum end
	gui.Enabled = false
	hideUI(false)
	for g in hidden do if g.Parent then g.Enabled = true end end
	RE:FireServer("stop")
	player:SetAttribute("HideWeaponNames", nil)
	TS:Create(music, TweenInfo.new(1), { Volume = 0 }):Play()
	task.delay(1.1, function() music:Destroy() for snd in paused do if snd.Parent then snd:Resume() end end end)
	running = false
end

UIS.InputBegan:Connect(function(inp, gp)
	if inp.KeyCode == Enum.KeyCode.F8 and not UIS:GetFocusedTextBox() then task.spawn(play) end
end)
-- on-screen button (Studio only): starts the trailer; it is hidden with the rest of the UI while the trailer runs
do
	local bg = Instance.new("ScreenGui")
	bg.Name = "TrailerButton" bg.ResetOnSpawn = false bg.DisplayOrder = 1000 bg.IgnoreGuiInset = true bg.Parent = pg
	local btn = Instance.new("TextButton")
	btn.Name = "Play" btn.AnchorPoint = Vector2.new(1, 0) btn.Position = UDim2.new(1, -120, 0, 18) btn.Size = UDim2.fromOffset(200, 50)
	btn.BackgroundColor3 = Color3.fromHex("FF5A5A") btn.Font = Enum.Font.LuckiestGuy btn.Text = "PLAY TRAILER" btn.TextSize = 26
	btn.TextColor3 = Color3.new(1, 1, 1) btn.AutoButtonColor = true btn.Parent = bg
	local cr = Instance.new("UICorner") cr.CornerRadius = UDim.new(0, 12) cr.Parent = btn
	local st = Instance.new("UIStroke") st.Thickness = 3 st.Color = Color3.fromHex("1E1B2E") st.ApplyStrokeMode = Enum.ApplyStrokeMode.Border st.Parent = btn
	local ts = Instance.new("UIStroke") ts.Thickness = 2 ts.Color = Color3.fromHex("1E1B2E") ts.Parent = btn
	btn.Activated:Connect(function() if not running then task.spawn(play) end end)
end
local be = Instance.new("BindableEvent") be.Name = "TrailerPlay" be.Parent = player
be.Event:Connect(function() task.spawn(play) end)
```
