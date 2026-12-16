# Lesson 10: Saving to files

Programs forget everything when they stop, unless they save it. `with open(...)` opens a file and closes it for you. `"w"` replaces the file and `"a"` adds to the end.

Run this in an empty folder so you don't replace a file you need.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Practise Python\n")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Feed the cat\n")

with open("notes.txt", encoding="utf-8") as file:
    print(file.read())
```

## Your tasks
- **Start here:** open `notes.txt` and look inside.
- **Build it:** ask for a note and add it to the file.
- **Challenge:** print each note with a number in front.

Next: [Using modules](11-modules.md)
