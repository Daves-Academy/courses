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
- `local` makes a variable that exists only in the part of the code where you made it. Always use it.
- `..` joins text. Numbers are turned into text for you.
- `if ... then ... end` runs code when a test is true. Every `if` ends with `end`.

#### Types
```lua
local a = 10          -- number
local b = "hello"     -- string
local c = true        -- boolean
local d = nil         -- no value
print(typeof(a), typeof(b), typeof(c), typeof(d))
```

#### Comparing
| Test | Meaning |
|---|---|
| `a == b` | equal |
| `a ~= b` | not equal |
| `a < b`, `a > b` | less, greater |
| `a <= b`, `a >= b` | at most, at least |

Combine with `and`, `or`, `not`:

```lua
local health = 40
local hasShield = true
if health < 50 and not hasShield then
	print("Danger!")
end
```

#### Maths
```lua
print(7 + 2, 7 - 2, 7 * 2, 7 / 2)
print(7 // 2)     -- 3, divide and round down
print(7 % 2)      -- 1, the remainder
print(2 ^ 3)      -- 8
print(math.floor(3.7), math.max(4, 9), math.random(1, 6))
coins += 1        -- the same as coins = coins + 1
```

## Watch out
- Forgetting `then` or `end`.
- Writing `!=` instead of `~=`.
- Forgetting `local`, which makes the variable global and easy to break.
- Using `+` to join text. Use `..`.

## Try these

1. (easy) Change the coins to see each of the three messages.
2. (easy) Print `typeof` for a number, text and true.
3. (medium) Make `level` and `lives` variables and print a sentence using both.
4. (medium) Say whether a number is odd or even using `%`.
5. (medium) Turn a score out of 100 into a grade A, B, C or F.
6. (hard) Use `and` and `not` to print "Danger" only when health is low and there is no shield.
7. (hard) Roll a dice with `math.random(1, 6)` and print a message for a six.
8. (hard) Explain what is wrong with `if coins = 5 then`.

## Check yourself

1. Which symbol joins text?
2. How do you write "not equal"?
3. How does an `if` block end?
4. Why use `local`?

<details><summary>Answers</summary>

1. `..`
2. `~=`
3. With `end`.
4. It keeps the variable to the code where it's made and avoids mistakes.

</details>

---
Previous: [Your first script](02-your-first-script.md) | [Back to the course](README.md) | Next: [Loops and functions](04-loops-and-functions.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
