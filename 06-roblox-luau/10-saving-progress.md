# Lesson 10: Saving progress

When a player leaves, their score vanishes unless you **save** it. Roblox gives you **data stores** for this.

#### Turning it on
In Studio, saving only works if you've **published** the experience, and you need to allow Studio to use the data stores: **File**, **Experience Settings**, **Security**, then turn on **Enable Studio Access to API Services**. Only do this on a test place, not a live game.

#### Saving and loading
```lua
local Players = game:GetService("Players")
local DataStoreService = game:GetService("DataStoreService")

local store = DataStoreService:GetDataStore("PlayerCoins")

local function load(player, coins)
	local key = "player_" .. player.UserId
	local ok, saved = pcall(function()
		return store:GetAsync(key)
	end)
	if ok then
		coins.Value = saved or 0
	else
		warn("Could not load data: " .. tostring(saved))
	end
end

local function save(player)
	local coins = player:FindFirstChild("leaderstats") and player.leaderstats:FindFirstChild("Coins")
	if not coins then
		return
	end
	local ok, err = pcall(function()
		store:SetAsync("player_" .. player.UserId, coins.Value)
	end)
	if not ok then
		warn("Could not save: " .. tostring(err))
	end
end

Players.PlayerAdded:Connect(function(player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	leaderstats.Parent = player

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Parent = leaderstats

	load(player, coins)
end)

Players.PlayerRemoving:Connect(save)
```

#### Why `pcall`
Saving talks to Roblox's servers, which can fail or be slow. `pcall` runs a function and returns `true` or `false` instead of crashing your script. Always wrap data store calls in it.

#### Key points
- The **key** should use the player's **UserId** (a number that never changes), not their name, which can change.
- Save when a player leaves (`PlayerRemoving`), and also when the server closes (`game:BindToClose`).
- Don't save too often. Data stores have limits on how many requests you can make.
- Only save what you need: a few numbers, not whole objects.

#### Privacy
Don't store personal information. A score and an inventory are fine. A player's real name, location or chat messages should never be stored.

#### Testing
Play, collect coins, stop, and play again. If saving works, the coins come back.

## Watch out
- Forgetting `pcall`, so a failure crashes the script.
- Using the player's name as the key.
- Saving constantly and hitting the rate limit.
- Forgetting to publish and enable API access, then thinking it's broken.

## Try these

1. (easy) Turn on API access, publish, and read through the code above.
2. (easy) Explain why `pcall` is used.
3. (medium) Test saving: collect coins, stop, play again.
4. (medium) Add `game:BindToClose` that saves every player.
5. (medium) Print a clear message when load or save fails.
6. (hard) Save a second value, `Level`, using a table with both numbers.
7. (hard) Explain why `UserId` is a better key than the name.
8. (hard) List what you would and wouldn't store about a player.

## Check yourself

1. What does `pcall` do?
2. Why use `UserId` for the key?
3. When should you save?
4. Should you store a player's real name or location?

<details><summary>Answers</summary>

1. Runs code and returns whether it worked, instead of crashing.
2. It never changes, unlike a player's name.
3. When the player leaves and when the server shuts down.
4. No.

</details>

---
Previous: [Server, client and cheaters](09-server-client-and-cheaters.md) | [Back to the course](README.md) | Next: [Publishing and staying safe](11-publishing-and-staying-safe.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
