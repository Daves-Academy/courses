# Lesson 4: Loops and functions

#### for loops
```lua
for i = 1, 3 do
	print("Round " .. i)
end

for i = 10, 1, -3 do
	print(i)   -- 10, 7, 4, 1
end
```
`for i = start, stop, step do ... end`. The step is optional.

#### while loops
```lua
local count = 0
while count < 3 do
	count += 1
	task.wait(1)
end
print("Done waiting")
```
`task.wait(1)` pauses for about a second. **Every loop that might run for a long time needs a `task.wait`**, or the game freezes.

#### Functions
```lua
local function double(number)
	return number * 2
end

local function greet(name)
	print("Hello, " .. name .. "!")
end

print(double(21))
greet("Sam")
```
A function takes inputs (parameters), does a job, and can `return` an answer.

#### Why use them
You write the code once and use it many times, and give each job a clear name.

#### Running things at the same time
```lua
task.spawn(function()
	for i = 1, 3 do
		print("Background", i)
		task.wait(1)
	end
end)
print("This prints straight away")
```
`task.spawn` runs a function without making the rest of the script wait.

## Watch out
- A `while true` loop with no `task.wait`, which freezes the game.
- Forgetting `end` after a function or loop.
- Using `wait()`. The newer `task.wait()` is better.
- A loop that never reaches its end condition.

## Try these

1. (easy) Count to 5 with a `for` loop.
2. (easy) Write `greet(name)` and use it twice.
3. (medium) Print the 7 times table.
4. (medium) Write `isEven(n)` that returns `true` or `false`.
5. (medium) Count down from 5 to 1 with a one-second wait between numbers, then print "Go!".
6. (hard) Use `task.spawn` to run a countdown in the background while the script prints a message straight away.
7. (hard) Write `average(a, b, c)` and use it.
8. (hard) Explain why a loop without `task.wait` can freeze a game.

## Check yourself

1. What does `task.wait(1)` do?
2. What does `return` do in a function?
3. What does `task.spawn` do?
4. Why must long loops have a wait?

<details><summary>Answers</summary>

1. Pauses for about one second.
2. Sends a value back to the code that called it.
3. Runs a function without making the rest of the script wait.
4. Otherwise they hog the server and freeze the game.

</details>

---
Previous: [Variables and decisions](03-variables-and-decisions.md) | [Back to the course](README.md) | Next: [Parts and properties](05-parts-and-properties.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
