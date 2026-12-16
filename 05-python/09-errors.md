# Lesson 9: Fixing errors

An error message names the line and the problem. Read the last line first. `try` and `except` let your program carry on when something goes wrong.

```python
while True:
    text = input("Type a whole number: ")
    try:
        number = int(text)
        break
    except ValueError:
        print("That was not a whole number.")
print(f"Thanks, you typed {number}")
```

## Your tasks
- **Start here:** try a word, an empty line and a number.
- **Build it:** also refuse numbers below zero.
- **Challenge:** stop safely when dividing by zero.

Next: [Saving to files](10-files.md)
