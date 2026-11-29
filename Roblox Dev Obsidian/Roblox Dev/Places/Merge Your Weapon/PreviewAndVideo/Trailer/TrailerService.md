---
tags: [trailer, removed, script, server]
place: ServerScriptService/TrailerService
type: Script
---
# TrailerService (removed)
Server side of the trailer. Restore as a **Script** named `TrailerService` in `ServerScriptService`.
Needs the hooks from [[Places/Merge Your Weapon/PreviewAndVideo/Trailer/Trailer - Restore Guide|Trailer - Restore Guide]]
(`ServerStorage.TrailerWeapons`, `TrailerCrate`, `TrailerZones`).

```lua
-- TrailerService (Studio only): server side of the trailer director (StarterPlayerScripts/TrailerDirector).
-- Remotes.TrailerCtl (client -> server): prep / clear / spawn / merge / tp / plot / crate / logo.
local RunService = game:GetService("RunService")
if not RunService:IsStudio() then return end
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SS = game:GetService("ServerStorage")
local remotes = RS:WaitForChild("Remotes")
local RE = remotes:FindFirstChild("TrailerCtl") or Instance.new("RemoteEvent")
RE.Name = "TrailerCtl" RE.Parent = remotes
local TW = SS:WaitForChild("TrailerWeapons")
local TC = SS:WaitForChild("TrailerCrate")
local ZONES = workspace:WaitForChild("Zones")
local PLOTS = workspace:WaitForChild("Spawn"):WaitForChild("Plots")
local god = {}

local function zoneStart(n, back)
	if n == 11 then return CFrame.new(0, 4, 2020) * CFrame.Angles(0, math.pi, 0) end
	local z = ZONES:FindFirstChild("Zone" .. n)
	local s = z and z.Markers:FindFirstChild("FightStart")
	local b = z and z.Markers:FindFirstChild("Bounds")
	if not s then return nil end
	local dir = b and ((b.Position - s.Position) * Vector3.new(1, 0, 1)) or Vector3.new(0, 0, 1)
	if dir.Magnitude < 0.1 then dir = Vector3.new(0, 0, 1) end
	local pos = s.Position + Vector3.new(0, 3, 0) + dir.Unit * (back or 0)
	return CFrame.lookAt(pos, pos + dir.Unit)
end

RE.OnServerEvent:Connect(function(p, cmd, a, b)
	local c = p.Character
	if cmd == "prep" then
		p:SetAttribute("Rebirths", 6)
		p:SetAttribute("Stat_WeaponSlots", 4)
		p:SetAttribute("PlotSlots", 300)
		god[p] = true
		p:SetAttribute("TutorialStep", nil)
		p:SetAttribute("TrailerHold", true)
		p:SetAttribute("TrailerAutoBuy", p:GetAttribute("AutoBuyOn") == nil and "nil" or tostring(p:GetAttribute("AutoBuyOn")))
		p:SetAttribute("AutoBuyOn", false)
		TW:Invoke(p, "clear")
	elseif cmd == "stop" then
		god[p] = nil
		local st = workspace:FindFirstChild("TrailerStage") if st then st:Destroy() end
		p:SetAttribute("TrailerHold", nil)
		local ab = p:GetAttribute("TrailerAutoBuy")
		if ab then p:SetAttribute("AutoBuyOn", ab == "true" and true or (ab == "false" and false or nil)) p:SetAttribute("TrailerAutoBuy", nil) end
	elseif cmd == "zones" then
		SS:WaitForChild("TrailerZones"):Fire(p, a)
	elseif cmd == "clear" or cmd == "spawn" or cmd == "merge" then
		TW:Invoke(p, cmd, a, b)
	elseif cmd == "tp" and c then
		local cf = zoneStart(a, b)
		if cf then c:PivotTo(cf) end
	elseif cmd == "plot" and c then
		local plot = PLOTS:FindFirstChild("Plot" .. tostring(p:GetAttribute("PlotId")))
		local sp = plot and plot:FindFirstChild("SpawnPoint")
		if sp then c:PivotTo(sp.CFrame + Vector3.new(0, 3, 0)) end
	elseif cmd == "park" and c then
		local plot = PLOTS:FindFirstChild("Plot" .. tostring(p:GetAttribute("PlotId")))
		if plot then local pos = plot:GetPivot().Position c:PivotTo(CFrame.new(0, 5, pos.Z + 30)) end
	elseif cmd == "crate" then
		TC:Fire(p, a or 10)
	elseif cmd == "stage" and c then
		-- an empty studs stage high above the map (no mobs, nothing around) for the crate shot
		local st = workspace:FindFirstChild("TrailerStage")
		if not st then
			st = Instance.new("Part")
			st.Name = "TrailerStage" st.Anchored = true st.Size = Vector3.new(120, 2, 120)
			st.CFrame = CFrame.new(0, 500, -2600) st.Material = Enum.Material.Plastic
			st.Color = Color3.fromHex("4A9E3A")
			if game:GetService("MaterialService"):FindFirstChild("Studs", true) then st.MaterialVariant = "Studs" end
			st.Parent = workspace
		end
		c:PivotTo(CFrame.new(0, 504, -2600) * CFrame.Angles(0, math.pi, 0))
	elseif cmd == "killall" then
		-- every zombie of zone a dies within b seconds, the nearest first (cash drops + death fx as in a real fight)
		local R = require(game.ServerScriptService:WaitForChild("MobRegistry"))
		local list = R.alive(p, a)
		local r = c and c:FindFirstChild("HumanoidRootPart")
		local from = r and r.Position or Vector3.zero
		table.sort(list, function(x, y) return ((x.pos or from) - from).Magnitude < ((y.pos or from) - from).Magnitude end)
		for i, m in list do
			task.delay((i - 1) * (b or 2.5) / math.max(#list, 1), function() if not m.dead then R.damage(p, m, m.hp + 1) end end)
		end
	elseif cmd == "crates" then
		for i, z in a do task.delay((i - 1) * 0.3, function() TC:Fire(p, z) end) end
	end
end)
-- only the trailer's own weapons on his plot: anything else (saved weapons restored late, auto-buy, gifts ...)
-- is removed while the trailer runs (merge results get a short grace until TrailerWeapons tags them)
local seen = {}
task.spawn(function()
	while true do
		task.wait(0.15)
		for p in god do
			local plot = PLOTS:FindFirstChild("Plot" .. tostring(p:GetAttribute("PlotId")))
			local f = plot and plot:FindFirstChild("Weapons")
			if f then
				for _, w in f:GetChildren() do
					if w:GetAttribute("OwnerUserId") == p.UserId and not w:GetAttribute("Trailer") and not w:GetAttribute("TrailerMerge") then
						seen[w] = seen[w] or os.clock()
						if os.clock() - seen[w] > 1.0 and not w:GetAttribute("Merging") then seen[w] = nil w:Destroy() end
					end
				end
			end
		end
		for w in seen do if not w.Parent then seen[w] = nil end end
	end
end)
RunService.Heartbeat:Connect(function()
	for p in god do
		local h = p.Parent and p.Character and p.Character:FindFirstChildOfClass("Humanoid")
		if h and h.Health > 0 and h.Health < h.MaxHealth then h.Health = h.MaxHealth end
	end
end)
Players.PlayerRemoving:Connect(function(p) god[p] = nil end)
```
