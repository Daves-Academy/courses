# Lesson 11: Using modules

A **module** is ready-made code you bring in with `import`. `random` makes choices and numbers. Don't name your own file `random.py`, or the import breaks.

```python
import random

secret = random.randint(1, 10)
for attempt in range(4):
    guess = input("Guess from 1 to 10: ")
    if guess == str(secret):
        print("You got it!")
        break
    print("No.")
else:
    print(f"It was {secret}.")
```

## Your tasks
- **Start here:** play it three times.
- **Build it:** say whether each wrong guess was too high or too low.
- **Challenge:** make rock, paper, scissors using `random.choice`.

Next: [Classes and objects](12-classes.md)
