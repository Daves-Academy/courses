# Lesson 7: Tables, scores and the leaderboard

#### Tables
A **table** is Luau's list and dictionary in one. Lists start counting at **1**.

```lua
local games = { "chess", "tag", "maze" }
table.insert(games, "snake")
print(#games, games[1])

for index, game in ipairs(games) do
	print(index, game)
end

local player = { name = "Sam", health = 100 }
player.health -= 20
for key, value in pairs(player) do
	print(key, value)
end
```
`#games` gives the length. `ipairs` goes through a list in order. `pairs` goes through every key.

#### The leaderboard
Roblox shows scores in the top-right leaderboard if a player has a folder named exactly `leaderstats`. Put this in **ServerScriptService**:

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
Now a coin part. Make a part named `Coin` in the Workspace:

```lua
local Players = game:GetService("Players")
local coin = workspace:WaitForChild("Coin")
local collected = false

coin.Touched:Connect(function(otherPart)
	local player = Players:GetPlayerFromCharacter(otherPart.Parent)
	if player and not collected then
		collected = true
		player.leaderstats.Coins.Value += 1
		coin:Destroy()
	end
end)
```
`GetPlayerFromCharacter` turns a character into the player who owns it (or `nil`).

#### Why on the server
The **server** is trusted. Players' own devices (the **clients**) can be tampered with by cheaters. If the server changes the score, nobody can give themselves a million coins.

#### Services
`game:GetService("Players")` is the right way to get a service. You'll use `Players`, `ReplicatedStorage`, `DataStoreService` and others.

## Watch out
- Naming the folder `Leaderstats` or `leaderStats`. It must be `leaderstats`.
- Changing scores from a LocalScript, which only changes the player's own screen.
- Counting from 0 in a Luau list.
- Forgetting `not collected` so the coin counts twice.

## Try these

1. (easy) Make the leaderboard and see "Coins" at the top right when you play.
2. (easy) Make the coin and collect it.
3. (medium) Make five coins, each worth 1.
4. (medium) Add a second stat called `Level`.
5. (medium) Make a table of three item names and print each with its number.
6. (hard) Make a coin that comes back after five seconds.
7. (hard) Make coins with different values, stored in an attribute or a table.
8. (hard) Explain why scores must be changed on the server.

## Check yourself

1. What must the stats folder be called?
2. Where do Luau lists start counting?
3. What does `GetPlayerFromCharacter` do?
4. Why change scores on the server?

<details><summary>Answers</summary>

1. `leaderstats`
2. At 1.
3. Gives the player who owns a character, or `nil`.
4. Clients can be tampered with; the server is trusted.

</details>

---
Previous: [Events](06-events.md) | [Back to the course](README.md) | Next: [Screens and text (GUI)](08-screens-and-text-gui.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
