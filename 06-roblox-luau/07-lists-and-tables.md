# Lesson 7: Lists and tables

A **table** is Luau's list. It can also hold named values.

```lua
local games = { "chess", "tag", "maze" }
table.insert(games, "snake")
print(#games, games[1])

for index, game in games do
	print(index, game)
end

local player = { name = "Sam", health = 100 }
player.health -= 20
print(player.name, player.health)
```
Luau starts counting at 1, not 0.

## Your tasks
- **Start here:** add your own game to the list.
- **Build it:** make a table for a weapon with a name and damage.
- **Challenge:** find the biggest number in `{4, 19, 7}`.

Next: [Scores](08-scores.md)
