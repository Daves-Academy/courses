# Lesson 6: Events

An **event** runs your code when something happens. You attach a function to it with `:Connect`.

#### Touched
```lua
local part = Instance.new("Part")
part.Size = Vector3.new(6, 1, 6)
part.Position = Vector3.new(0, 1, 10)
part.Anchored = true
part.BrickColor = BrickColor.new("Bright green")
part.Parent = workspace

part.Touched:Connect(function(otherPart)
	local humanoid = otherPart.Parent:FindFirstChildOfClass("Humanoid")
	if humanoid then
		print("A player touched the part")
	end
end)
```
Many parts can touch the part (a hand, a foot), so `Touched` can fire many times quickly. Checking for a `Humanoid` tells you it was a character and not a loose brick.

#### Only once at a time (a debounce)
```lua
local busy = false
part.Touched:Connect(function(otherPart)
	if busy then return end
	local humanoid = otherPart.Parent:FindFirstChildOfClass("Humanoid")
	if humanoid then
		busy = true
		part.BrickColor = BrickColor.new("Bright red")
		task.wait(2)
		part.BrickColor = BrickColor.new("Bright green")
		busy = false
	end
end)
```
This pattern is called a **debounce**. It stops the code running again until it has finished.

#### Click detectors
Insert a **ClickDetector** into a part. In a Script:

```lua
local part = workspace:WaitForChild("ClickMe")
local detector = part:WaitForChild("ClickDetector")
detector.MouseClick:Connect(function(player)
	print(player.Name .. " clicked it")
end)
```

#### Proximity prompts
A **ProximityPrompt** shows "Press E" near a part. It works on phones and consoles too:

```lua
local prompt = workspace:WaitForChild("Door"):WaitForChild("ProximityPrompt")
prompt.Triggered:Connect(function(player)
	print(player.Name .. " used the door")
end)
```

#### Disconnecting
`local connection = part.Touched:Connect(...)` gives you a handle. `connection:Disconnect()` stops listening.

## Watch out
- Using `Touched` without a debounce so it fires many times.
- Not checking that the thing that touched is a player.
- Writing the function but forgetting `:Connect`.
- Forgetting the closing `end)`.

## Try these

1. (easy) Make the green part and walk onto it.
2. (easy) Make it print the touching player's character name.
3. (medium) Make the part change colour when touched, with a debounce so it takes two seconds to reset.
4. (medium) Add a ClickDetector to a part and print who clicked.
5. (medium) Add a ProximityPrompt and print who used it.
6. (hard) Make a part that only works once, using `Disconnect`.
7. (hard) Make a "lava" part that sets a player's health to 0 when touched.
8. (hard) Explain what a debounce is and why `Touched` needs one.

## Check yourself

1. What does `:Connect` do?
2. Why check for a `Humanoid`?
3. What is a debounce?
4. What does `Triggered` belong to?

<details><summary>Answers</summary>

1. Attaches a function to an event.
2. To know a character touched the part, not a loose object.
3. A guard that stops code from running again until it has finished.
4. A `ProximityPrompt`.

</details>

---
Previous: [Parts and properties](05-parts-and-properties.md) | [Back to the course](README.md) | Next: [Tables, scores and the leaderboard](07-tables-scores-and-the-leaderboard.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
