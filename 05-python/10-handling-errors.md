# Lesson 10: Handling errors

## What you'll learn
- Read a traceback and find the cause.
- Catch errors with `try` and `except`.
- Check input before using it.
- Raise your own errors.

## Learn

Everyone gets errors. A good programmer reads them calmly. They come in two main kinds. A **syntax error** means Python can't understand the code. A **runtime error** happens while the program runs.

#### Reading a traceback
```text
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    print(10 / 0)
ZeroDivisionError: division by zero
```
Read the last line for the kind and message, then the `line` number.

#### Common errors
| Error | Usual cause |
|---|---|
| `NameError` | a variable name is misspelled or not made yet |
| `TypeError` | mixing types, like `"5" + 5` |
| `ValueError` | right type, wrong value, like `int("abc")` |
| `IndexError` | a list position that doesn't exist |
| `KeyError` | a dictionary key that doesn't exist |
| `ZeroDivisionError` | dividing by zero |

#### try and except
```python
try:
    number = int("abc")
except ValueError:
    print("That was not a whole number.")
```
Python tries the code in `try`. If that error happens, it runs the `except` block instead of crashing.

#### Asking again until it's valid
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

#### Checking first, or catching
Sometimes you can check before the error. Sometimes it's simpler to catch it. Be specific about the error you catch, and don't write a bare `except:`. It hides real bugs.

```python
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b
```

#### Raising your own
```python
def set_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120")
    return age
```
`finally` runs whatever happens, which is handy for cleaning up.

## Common mistakes
- A bare `except:` that catches everything and hides the real problem.
- Putting far too much inside `try`. Keep it to the line that can fail.
- Catching an error and doing nothing, so the program continues with bad data.
- Reading the first line of a traceback instead of the last.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Trigger a `ZeroDivisionError` and read the message.
2. [S] Trigger a `NameError` by misspelling a variable, then fix it.
3. [B] Ask for a whole number. If the typing isn't a whole number, print a friendly message instead of crashing.
4. [B] Keep asking until the user types a whole number between 1 and 10.
5. [B] Write `safe_divide(a, b)` that returns `None` when `b` is zero.
6. [C] Write `read_age()` that keeps asking until it gets a valid age from 0 to 120, using your own `raise` and `except`.
7. [C] Given a list, print the item at a position typed by the user, but handle `IndexError` and `ValueError`.
8. [C] Write a short function with a deliberate bug, then find it by reading the traceback and add a fix.

## Quick check
1. Which line of a traceback do you read first?
2. What does `ValueError` usually mean?
3. Why avoid a bare `except:`?
4. What does `raise` do?

<details><summary>Answers</summary>

1. The last line.
2. The type was right but the value wasn't, like `int("abc")`.
3. It hides every error, including real bugs.
4. Creates an error on purpose.

</details>

Next: [Saving to files](11-saving-to-files.md)
