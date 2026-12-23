# Python: first steps

This is the short version. There's a [full Python course](../05-python/README.md) with exercises.

Python is a good first language. It's used for tools, games, websites and data.

## Set up
1. Get Python 3 from [python.org](https://www.python.org/downloads/). On Windows this now installs the **Python install manager** (also in the Microsoft Store). Follow its questions, and say yes if it offers to add Python to your PATH. Older installers have an **Add python.exe to PATH** box: tick it. IDLE comes with Python.
2. Open **IDLE**, choose File, New File, and save it as `main.py`.
3. Press `F5` to run.

## Your first program
```python
name = "Sam"
score = 7

print(f"Hello, {name}!")

if score >= 5:
    print("Great score!")

for number in range(1, 4):
    print(number)
```

## What it does
- It stores a name and a score in **variables**.
- An **`if`** shows a message only when the score is high enough.
- A **loop** counts from 1 to 3.
- The spaces at the start of a line matter. They show what is inside the `if` or the loop.

## Your tasks
- **Start here:** change the name and run it again.
- **Build it:** give the player three more points and add a new message for a high score.
- **Challenge:** count down from 5 to 1, then show `Go!`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
