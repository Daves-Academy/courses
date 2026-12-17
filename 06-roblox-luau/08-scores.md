# Lesson 8: Scores

Roblox shows scores in the **leaderboard** if a player has a folder named `leaderstats`. Put this in **ServerScriptService**.

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	leaderstats.Parent = player

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Value = 0
	coins.Parent = leaderstats
end)
```
Now make a coin part that adds to the score:

```lua
local coin = workspace:WaitForChild("Coin")
local used = false

coin.Touched:Connect(function(otherPart)
	local player = game:GetService("Players"):GetPlayerFromCharacter(otherPart.Parent)
	if player and not used then
		used = true
		player.leaderstats.Coins.Value += 1
		coin:Destroy()
	end
end)
```
Make a part named `Coin` first. The score is changed on the **server**, so players can't change it themselves.

## Your tasks
- **Start here:** play and collect the coin.
- **Build it:** make five coins.
- **Challenge:** make a coin that comes back after five seconds.

Next: [Server, client and cheating](09-server-client-and-cheating.md)
