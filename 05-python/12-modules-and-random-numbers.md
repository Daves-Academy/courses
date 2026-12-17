# Lesson 12: Modules and random numbers

## What you'll learn
- Import code you didn't write.
- Use `random`, `math` and `datetime`.
- Make your own module.
- Build a small guessing game.

## Learn

A **module** is a file of ready-made code. You bring it in with `import`. Python comes with many.

```python
import math
print(math.sqrt(49))
print(math.pi)
print(math.floor(3.7), math.ceil(3.2))
```

#### random
```python
import random

print(random.randint(1, 6))
print(random.choice(["rock", "paper", "scissors"]))
cards = [1, 2, 3, 4]
random.shuffle(cards)
print(cards)
```
Don't name your own file `random.py`. Python would import yours instead of the real one.

#### datetime
```python
from datetime import date

today = date.today()
print(today.year)
print(today.strftime("%d %B %Y"))
```

#### Your own module
Any `.py` file is a module. Save `tools.py`:

```python
def double(n):
    return n * 2
```
Then in another file in the same folder: `import tools` and `print(tools.double(4))`.

#### A guessing game
```python
import random

secret = random.randint(1, 10)
for attempt in range(1, 5):
    guess = int(input("Guess from 1 to 10: "))
    if guess == secret:
        print(f"You got it in {attempt}!")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
else:
    print(f"It was {secret}.")
```
The `else` on a loop runs only if the loop finished without `break`.

#### Installing more
Thousands of extra modules exist. Install one with `pip install name` in a terminal. Only install well-known packages, because installing a package runs its code on your computer.

## Common mistakes
- Naming your file the same as a module (`random.py`, `math.py`).
- Forgetting `import` and getting a `NameError`.
- Writing `random.choice` without brackets or the wrong module name.
- Installing packages you've found by a typo or from an unknown source.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Print the square root of 144 and the value of pi, rounded to 3 places.
2. [S] Print a random number from 1 to 100 five times.
3. [B] Simulate rolling two dice and print the total.
4. [B] Pick a random name from a list of five.
5. [B] Print today's date as "17 December 2026" style text (use `strftime`).
6. [C] Make rock, paper, scissors against the computer, with a winner message.
7. [C] Make your own `tools.py` module with two functions and use it from a second file (show both files in your answer).
8. [C] Write a dice game: roll until you get a 6, then print how many rolls it took.

## Quick check
1. What does `import` do?
2. Why not call your file `random.py`?
3. What does `random.randint(1, 6)` give?
4. What command installs a package?

<details><summary>Answers</summary>

1. Brings in a module of ready-made code.
2. Python would import your file instead of the real module.
3. A random whole number from 1 to 6, including both ends.
4. `pip install name`

</details>

Next: [Classes and objects](13-classes-and-objects.md)
