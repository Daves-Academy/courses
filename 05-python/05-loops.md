# Lesson 5: Loops

A **loop** repeats code so you don't have to write it again and again.

#### for and range
`range(start, stop)` makes the numbers from `start` up to, but **not including**, `stop`.

```python
for number in range(1, 4):
    print(number)
```
This prints 1, 2 and 3. `range(5)` means 0 to 4. `range(0, 10, 2)` counts in twos: 0, 2, 4, 6, 8.

#### while
A `while` loop repeats as long as its test is true.

```python
lives = 3
while lives > 0:
    print(f"Lives left: {lives}")
    lives -= 1
print("Game over")
```
Something inside the loop must eventually make the test false. If not, it runs forever. Press `Ctrl` + `C` to stop it.

#### break and continue
`break` leaves the loop now. `continue` skips to the next round.

```python
for n in range(1, 10):
    if n == 3:
        continue
    if n == 6:
        break
    print(n)
```
This prints 1, 2, 4, 5.

#### Totals and counting
```python
total = 0
for n in range(1, 6):
    total += n
print(total)
```
Start a total at 0 *before* the loop. Putting it inside the loop resets it every round.

#### Loops inside loops
```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()
```

## Watch out
- Forgetting that `range(1, 4)` stops at 3, not 4.
- A `while` loop that never changes the thing it tests, so it never stops.
- Setting the total inside the loop, so it resets each time.
- Not indenting the lines that should repeat.

## Try these

1. (easy) Print the numbers 1 to 10.
2. (easy) Print the 7 times table up to 7 x 12.
3. (medium) Add up the numbers from 1 to 100.
4. (medium) Count down from 10 to 1, then print "Lift off!".
5. (medium) Print only the even numbers up to 20.
6. (hard) Print a right-angled triangle of stars, 5 rows tall.
7. (hard) Ask for a number and print its factors (the numbers that divide into it with no remainder).
8. (hard) Print the first 10 numbers of the Fibonacci sequence (1, 1, 2, 3, 5, 8, ...).

## Check yourself

1. What numbers does `range(2, 5)` give?
2. What does `break` do?
3. How do you stop a loop that never ends?
4. Why must a `while` loop change something inside it?

<details><summary>Answers</summary>

1. 2, 3, 4
2. Leaves the loop straight away.
3. Press `Ctrl` + `C`.
4. Otherwise the test never becomes false and it runs forever.

</details>

---
Previous: [Making decisions](04-making-decisions.md) | [Back to the course](README.md) | Next: [Lists](06-lists.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
