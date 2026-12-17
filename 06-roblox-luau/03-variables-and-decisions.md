# Lesson 3: Variables and decisions

```lua
local playerName = "Sam"
local coins = 5
coins = coins + 3

print(playerName .. " has " .. coins .. " coins")

if coins >= 10 then
	print("Rich!")
elseif coins >= 5 then
	print("Nice")
else
	print("Keep going")
end
```
`local` makes a variable. `..` joins text. `then` and `end` mark the block.

## Your tasks
- **Start here:** change the coins to see each message.
- **Build it:** add a `level` variable and print it.
- **Challenge:** print whether the number of coins is odd or even. (Use `%`.)

Next: [Loops and functions](04-loops-and-functions.md)
