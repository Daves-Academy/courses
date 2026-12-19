# Lesson 12: Your own game

Pick a simple idea you can finish. Good beginner games:
- **Coin collector:** gather coins before time runs out.
- **Obby:** an obstacle course with checkpoints.
- **Tycoon-lite:** earn coins to unlock new parts.
- **Find the items:** hidden objects around a map.

#### Plan
1. Write one sentence: what does the player do, and how do they win or score?
2. List the smallest steps, and mark the must-haves.
3. Sketch the map on paper.
4. Build and test one step at a time.

#### A coin collector
1. Build a small map with anchored parts.
2. Place coins in a folder called `Coins`.
3. Make the leaderboard.
4. Make a Script that connects every coin in the folder:

```lua
local Players = game:GetService("Players")
local coinsFolder = workspace:WaitForChild("Coins")

local function connect(coin)
	local collected = false
	coin.Touched:Connect(function(other)
		local player = Players:GetPlayerFromCharacter(other.Parent)
		if player and not collected then
			collected = true
			player.leaderstats.Coins.Value += 1
			coin:Destroy()
		end
	end)
end

for _, coin in ipairs(coinsFolder:GetChildren()) do
	connect(coin)
end
```
5. Add a screen label for the score.
6. Add a win message when all coins are collected.
7. Save the score.

#### Checklist
- [ ] It's fun to play for a few minutes.
- [ ] It works on a phone.
- [ ] The server handles all rewards.
- [ ] There are no errors in Output.
- [ ] No personal information or unlicensed assets.
- [ ] A friend has played it without your help.

#### Keep going
Add one new thing at a time: a timer, an enemy, a shop, a second level. Keep a list of ideas. Finish before you start the next game.

## Watch out
- Starting too big.
- Adding five features before testing any.
- Not asking for feedback.
- Forgetting to save a copy of your place regularly.

## Try these

1. (easy) Choose a game idea and write one sentence about it.
2. (medium) List at least eight steps, with must-haves marked.
3. (hard) Build the first three steps and let a friend play.

## Check yourself

1. Why start with a small idea?
2. Who handles rewards, the server or the client?
3. What should you do after each feature?
4. Who should play it before you share it widely?

<details><summary>Answers</summary>

1. You're more likely to finish it, and small games teach the same skills.
2. The server.
3. Test it.
4. A friend, without your help.

</details>

---
Previous: [Publishing and staying safe](11-publishing-and-staying-safe.md) | [Back to the course](README.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
