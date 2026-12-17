# Lesson 5: Parts and properties

Everything you see is made of **parts**. A script can make or change them.

```lua
local part = Instance.new("Part")
part.Name = "MyPart"
part.Size = Vector3.new(6, 1, 6)
part.Position = Vector3.new(0, 10, 0)
part.Anchored = true
part.BrickColor = BrickColor.new("Bright red")
part.Parent = workspace
```
`Anchored` stops the part from falling. Set `Parent` last, because that is when it appears.

## Your tasks
- **Start here:** run it and find the part.
- **Build it:** make three parts in a row.
- **Challenge:** use a loop to make a staircase of 10 parts.

Next: [Events](06-events.md)
