# Lesson 11: Saving to files

Programs forget everything when they stop, unless they save it. Files let you keep data. Run these in an empty folder so you don't replace a file you need.

#### Writing
```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Practise Python\n")
    file.write("Feed the cat\n")
```
`"w"` creates the file or **replaces** it. `"a"` adds to the end. `with` closes the file for you, even when something goes wrong.

#### Reading
```python
with open("notes.txt", encoding="utf-8") as file:
    text = file.read()
print(text)

with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, 1):
        print(number, line.strip())
```

#### Missing files
```python
try:
    with open("missing.txt", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("That file does not exist yet.")
```

#### Saving data with JSON
**JSON** is a common text format for lists and dictionaries.

```python
import json

data = {"name": "Sam", "scores": [5, 9, 7]}
with open("save.json", "w", encoding="utf-8") as file:
    json.dump(data, file)

with open("save.json", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded["scores"])
```

#### Folders and paths
`pathlib` helps with file locations:

```python
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)
print((folder / "x.txt").exists())
```
Only open files you trust. Don't read or write outside your project folder.

## Watch out
- Opening with `"w"` when you meant `"a"`, which wipes the file.
- Forgetting that `read()` gives one big string, not a list of lines.
- Not handling a missing file when the program first runs.
- Forgetting `encoding="utf-8"`, which can garble emoji or accents on some computers.

## Try these

1. (easy) Write two lines to a file and open it to look.
2. (easy) Read the file and print it.
3. (medium) Ask for a note and add it to the end of a notes file.
4. (medium) Print every line of a notes file with a number in front.
5. (medium) Write a function that returns the notes, or an empty list if the file doesn't exist.
6. (hard) Make a to-do list program that loads tasks from a JSON file, lets you add one, and saves again.
7. (hard) Count how many lines and words a text file has.
8. (hard) Save a high score: only replace it if the new score is bigger.

## Check yourself

1. What does mode `"w"` do?
2. Why use `with open(...)`?
3. What does JSON let you do?
4. Which error means the file isn't there?

<details><summary>Answers</summary>

1. Creates the file, or replaces it if it exists.
2. It closes the file for you, even after an error.
3. Save and load lists and dictionaries as text.
4. `FileNotFoundError`

</details>

---
Previous: [Handling errors](10-handling-errors.md) | [Back to the course](README.md) | Next: [Modules and random numbers](12-modules-and-random-numbers.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
