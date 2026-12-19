# Lesson 5: Parts and properties

#### Finding things
```lua
local part = workspace:WaitForChild("MyPart")
print(part.Name, part.Size, part.Color)
```
`workspace` is the 3D world. `WaitForChild` waits until the object exists, which is safer than writing `workspace.MyPart`. Make a part called `MyPart` first.

#### Changing properties
```lua
local part = workspace:WaitForChild("MyPart")
part.BrickColor = BrickColor.new("Bright red")
part.Size = Vector3.new(6, 1, 6)
part.Anchored = true
part.Transparency = 0.5
```
A `Vector3` holds three numbers (x, y, z). Positions and sizes use it.

#### Making a part
```lua
local part = Instance.new("Part")
part.Name = "MyNewPart"
part.Size = Vector3.new(6, 1, 6)
part.Position = Vector3.new(0, 10, 0)
part.Anchored = true
part.BrickColor = BrickColor.new("Bright red")
part.Parent = workspace
```
`Instance.new` makes any kind of object. Set `Parent` **last**, because that's when it appears in the world.

#### A staircase
```lua
for i = 1, 10 do
	local step = Instance.new("Part")
	step.Size = Vector3.new(6, 1, 2)
	step.Position = Vector3.new(0, i, i * 2)
	step.Anchored = true
	step.Parent = workspace
end
```

#### Cleaning up
```lua
local part = workspace:FindFirstChild("MyNewPart")
if part then
	part:Destroy()
end
```
`FindFirstChild` gives `nil` if something isn't there, so check before using it.

## Watch out
- Writing `workspace.Thing.Name` when `Thing` doesn't exist yet. Use `WaitForChild`.
- Setting `Parent` before the other properties.
- Forgetting `Anchored = true`.
- Making thousands of parts in a loop. This will slow the game.

## Try these

1. (easy) Make a part called `MyPart` and print its size and colour from a script.
2. (easy) Change its colour and size from a script.
3. (medium) Make a part from code at a position of your choice.
4. (medium) Make a row of five parts.
5. (medium) Destroy a part by script after printing its name.
6. (hard) Make a staircase of ten steps.
7. (hard) Make a part that changes colour every second for ten seconds.
8. (hard) Explain what `WaitForChild` is for.

## Check yourself

1. Why set `Parent` last?
2. What is a `Vector3`?
3. What does `FindFirstChild` return if there's no match?
4. What does `Instance.new` do?

<details><summary>Answers</summary>

1. That's when the part appears, so it has all its properties already.
2. Three numbers (x, y, z) used for sizes and positions.
3. `nil`
4. Makes a new object, such as a Part.

</details>

---
Previous: [Loops and functions](04-loops-and-functions.md) | [Back to the course](README.md) | Next: [Events](06-events.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
