---
tags: [trailer, removed, studio-only]
game: "[[Places/Merge Your Weapon/Merge Your Weapon|Merge Your Weapon]]"
removed: 2026-11-18
---
# Trailer (in-Studio auto-director) — removed before release

The game trailer (`PreviewAndVideo/MW_Trailer.mp4`) was recorded with an automatic director that played the whole ~33 s
trailer inside Roblox Studio Play mode (F8 or the on-screen **PLAY TRAILER** button), with the game's real merges,
fights, crates, VFX, music and sounds. Everything was **Studio only** (`RunService:IsStudio()`), but it was removed
from the place on **2026-11-18** before the release. This note + the two code notes are enough to put it back.

Code:
- [[Places/Merge Your Weapon/PreviewAndVideo/Trailer/TrailerDirector|TrailerDirector]] — LocalScript, `StarterPlayer/StarterPlayerScripts/TrailerDirector`
- [[Places/Merge Your Weapon/PreviewAndVideo/Trailer/TrailerService|TrailerService]] — Script, `ServerScriptService/TrailerService`
- hooks in 5 game scripts — below (paste them back exactly where described)

## How to restore
1. Create the two scripts from the code notes (exact names and places above).
2. Paste the 6 hooks below back into their scripts.
3. Play → wait until the plot is loaded → press **F8** or the red **PLAY TRAILER** button (top right).
4. Start OBS recording during the 3-2-1 (cut it out later). OBS: mixer → "Пристрій відтворення" must NOT be muted.

## Timeline (~33 s)
| Time | Shot |
|---|---|
| 0.0–2.8 | HOOK: "FROM THIS..." stick (side view, muzzle left) → camera pans right to the Titan Cannon "TO THIS!" |
| 2.8–8.8 | 4 real merges (tiers 1, 9, 20, 34) — the pair flies TOWARDS each other, meets in the middle; camera zooms out for big weapons (1 / 1.1 / 1.35 / 1.9) |
| 8.8–11.8 | FIGHT ZOMBIES! — Zone 1, 3/4 view behind the player |
| 11.8–19.4 | 10 ZONES — zones 3, 4, 7, 10, 1.9 s each, sides alternate |
| 19.4–23.6 | LOOT CRATES! — empty studs stage at (0, 500, −2600), 6 crates open, bloom ×0.35 |
| 23.6–27.2 | BECOME UNSTOPPABLE! — Zone 9 (volcano), every zombie dies (nearest first, 2.6 s), cash counter $1K → $1T |
| 27.2–29.6 | WORLD 2 SOON... — portal island |
| 29.6–33.3 | MERGE YOUR WEAPON / PLAY NOW! — top view of the full plot |

Scene changes: quick fade to black (0.15 s in, 0.22 s out); teleports happen while the screen is black.
Music: clone of `SoundService.LobbyMusic["Urban Cool"]` (lobby music paused). Whoosh = `BoostWhoosh` cut to 0.45 s.

## Hooks in other scripts (removed — paste back to restore)

### 1. ServerScriptService/PlotWeaponService — at the very END of the script
```lua
-- TRAILER (Studio only): ServerStorage.TrailerWeapons:Invoke(player, cmd, ...) - used by TrailerService
--   "clear"                    remove all his weapons from the plot
--   "spawn", tier, localPos    a weapon at the field's local position (pop + VFX)
--   "merge", tier, localPos    two weapons of `tier` side by side -> the real merge (fly + VFX + sound) -> tier+1
if game:GetService("RunService"):IsStudio() then
	local bf = Instance.new("BindableFunction")
	bf.Name = "TrailerWeapons"
	bf.Parent = game:GetService("ServerStorage")
	bf.OnInvoke = function(player, cmd, a, b)
		local plot = plotOf(player)
		if not plot then return end
		local field = fieldOf(plot)
		if cmd == "clear" then
			for _, w in weaponsFolder(plot):GetChildren() do
				if w:GetAttribute("OwnerUserId") == player.UserId then w:Destroy() end
			end
		elseif cmd == "spawn" then
			local pos = field.CFrame:PointToWorldSpace(b)
			local m = createWeapon(plot, player, a, Vector3.new(pos.X, fieldTop(field), pos.Z))
			if m then
				m:SetAttribute("Trailer", true)
				m.ModelStreamingMode = Enum.ModelStreamingMode.Persistent -- far zones: stay loaded on the client
				popIn(m)
				RE_Fx:FireAllClients("spawn", a, m:GetBoundingBox().Position, player.UserId)
			end
			return m
		elseif cmd == "merge" then
			for _, w in weaponsFolder(plot):GetChildren() do if w:GetAttribute("TrailerMerge") then w:Destroy() end end
			local p1 = field.CFrame:PointToWorldSpace(b)
			local g = Vector3.new(p1.X, fieldTop(field), p1.Z)
			local muzzle = Vector3.new(0, 0, field.Position.X < 0 and 1 or -1) -- weapons on the plot lie along Z
			local t = createWeapon(plot, player, a, g)
			local c = createWeapon(plot, player, a, g - muzzle * 9)
			if not (t and c) then return end
			t:SetAttribute("TrailerMerge", true) c:SetAttribute("TrailerMerge", true)
			popIn(t) popIn(c)
			task.delay(0.35, function()
				-- both fly TOWARDS each other (the client places ground weapons from their Base attribute),
				-- a small hop on the way, accelerating into the hit
				local bt, bc = t:GetAttribute("Base"), c:GetAttribute("Base")
				local FLY, GO = 0.4, 4.5 -- both reach the middle
				local s0 = os.clock()
				while os.clock() - s0 < FLY and t.Parent and c.Parent do
					local k = math.min((os.clock() - s0) / FLY, 1)
					local e = k * k
					local hop = math.sin(k * math.pi) * 1.4
					t:SetAttribute("Base", bt + (-muzzle * GO * e) + Vector3.new(0, hop, 0))
					c:SetAttribute("Base", bc + (muzzle * GO * e) + Vector3.new(0, hop, 0))
					RunService.Heartbeat:Wait()
				end
				if not (t.Parent and c.Parent) then return end
				t:SetAttribute("Base", bt - muzzle * GO)
				c:SetAttribute("Base", bc + muzzle * GO)
				-- the client animates the last fly-in only for a CARRIED weapon: pretend the player carries it
				c:SetAttribute("MergeTo", t:GetAttribute("Base").Position) -- set first: no one-frame jump over the player's head
				c:SetAttribute("CarriedBy", player.UserId) merge(player, plot, c, t)
				task.delay(0.35, function()
					for _, w in weaponsFolder(plot):GetChildren() do
						if w:GetAttribute("Tier") == a + 1 and not w:GetAttribute("TrailerMerge") and (w:GetBoundingBox().Position - (g - muzzle * GO)).Magnitude < 7 then w:SetAttribute("TrailerMerge", true) w.ModelStreamingMode = Enum.ModelStreamingMode.Persistent end
					end
				end)
			end)
		end
	end
end
```

### 2. ServerScriptService/PlotWeaponService — AUTO MERGE loop (`byTier` filter)
Auto Merge must skip the trailer's weapons (otherwise it merges the flying pair by itself):
```lua
if t and w:GetAttribute("OwnerUserId") == p.UserId and (w:GetAttribute("CarriedBy") or 0) == 0
	and (w:GetAttribute("EquippedBy") or 0) == 0 and not w:GetAttribute("Merging")
	and not w:GetAttribute("Trailer") and not w:GetAttribute("TrailerMerge") then
```

### 3. ServerScriptService/ZoneService — `spawnZone`, the stagger line
```lua
local delay = (i - 1) * (p:GetAttribute("TrailerHold") and 0 or STAGGER) -- trailer: all at once
```
(release version: `local delay = (i - 1) * STAGGER`)

### 4. ServerScriptService/ZoneService — before `Players.PlayerRemoving:Connect(function(p) away[p] = nil end)`
```lua
-- TRAILER (Studio only): ServerStorage.TrailerZones:Fire(player, { zone numbers }) -> spawn those zones right now
-- (TrailerService sets the player attribute TrailerHold: zones then never reset and zombies rise all at once)
if game:GetService("RunService"):IsStudio() then
	local be = Instance.new("BindableEvent")
	be.Name = "TrailerZones"
	be.Parent = game:GetService("ServerStorage")
	be.Event:Connect(function(p, list)
		for _, n in list do
			local zone = ZONES:FindFirstChild("Zone" .. n)
			if zone and not Registry.zone(p, n).active then spawnZone(p, zone) end
		end
	end)
end
```
and in the main loop (zone reset when away):
```lua
if os.clock() - away[p][n] >= RESET_AFTER and not p:GetAttribute("TrailerHold") then resetZone(p, n) away[p][n] = nil end
```
(release version: `if os.clock() - away[p][n] >= RESET_AFTER then resetZone(p, n) away[p][n] = nil end`)

### 5. ServerScriptService/CrateService — at the very END of the script
```lua
-- TRAILER (Studio only): ServerStorage.TrailerCrate:Fire(player, zone) -> give one crate of that zone and open it
if game:GetService("RunService"):IsStudio() then
	local be = Instance.new("BindableEvent")
	be.Name = "TrailerCrate"
	be.Parent = ServerStorage
	be.Event:Connect(function(p, zone)
		giveCrates(p, zone, 1)
		local t = crateTool(p, zone)
		if t then openCrate(p, t) end
	end)
end
```

### 6. StarterPlayerScripts/WeaponClient — `RE_Fx.OnClientEvent`, first sound check
Plot sounds are muted when the player is far from his plot; in the trailer the camera is there, so keep them:
```lua
if byUserId == player.UserId and not nearMe(pos) and not player:GetAttribute("TrailerHold") then byUserId = nil end -- trailer (Studio): the camera is there, keep the sounds
```
(release version: `if byUserId == player.UserId and not nearMe(pos) then byUserId = nil end -- far away: effects only, no sound`)

## Player attributes used
`TrailerHold` (zones never reset, zombies rise at once, plot sounds always on), `TrailerT0`, `TrailerAutoBuy` (saved AutoBuyOn),
`HideWeaponNames`. Weapon attributes: `Trailer`, `TrailerMerge`.
Runtime instances: `Remotes.TrailerCtl` (RemoteEvent), `ServerStorage.TrailerWeapons / TrailerCrate / TrailerZones`,
`workspace.TrailerStage`, `PlayerGui.TrailerUI / TrailerButton`, `player.TrailerPlay` (BindableEvent).
