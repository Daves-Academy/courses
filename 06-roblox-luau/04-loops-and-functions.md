# Lesson 4: Loops and functions

```lua
for i = 1, 3 do
	print("Round " .. i)
end

local function double(number)
	return number * 2
end

print(double(21))

local count = 0
while count < 3 do
	count += 1
	task.wait(1)
end
print("Done waiting")
```
Use `task.wait` to pause. A loop that never waits can freeze the game.

## Your tasks
- **Start here:** change the loop to count to 5.
- **Build it:** write `isEven(number)` that returns `true` or `false`.
- **Challenge:** make a countdown from 5 to 1 with a one second wait between.

Next: [Parts and properties](05-parts-and-properties.md)
