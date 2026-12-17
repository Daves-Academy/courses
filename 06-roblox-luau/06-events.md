# Lesson 6: Events

An **event** runs code when something happens. `Touched` happens when something touches a part.

```lua
local part = Instance.new("Part")
part.Size = Vector3.new(6, 1, 6)
part.Position = Vector3.new(0, 1, 10)
part.Anchored = true
part.BrickColor = BrickColor.new("Bright green")
part.Parent = workspace

part.Touched:Connect(function(otherPart)
	local character = otherPart.Parent
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Health = 0
	end
end)
```
This makes a part that resets any character who touches it. It checks for a `Humanoid` first, so other parts don't trigger it.

## Your tasks
- **Start here:** walk onto the part.
- **Build it:** change it so the part changes colour when touched, instead of hurting anyone.
- **Challenge:** make a part that only works once.

Next: [Lists and tables](07-lists-and-tables.md)
