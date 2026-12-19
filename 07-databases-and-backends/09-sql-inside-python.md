# Lesson 9: SQL inside Python

Python has SQLite built in, in the `sqlite3` module.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE pets (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
db.execute("INSERT INTO pets (name, age) VALUES (?, ?)", ("Miso", 3))
db.execute("INSERT INTO pets (name, age) VALUES (?, ?)", ("Rex", 5))
db.commit()

for row in db.execute("SELECT name, age FROM pets WHERE age > ?", (2,)):
    print(row)
db.close()
```
- `":memory:"` is a temporary database. Use a file name such as `pets.db` to keep it.
- `?` is a **placeholder**. The values go in a tuple after the query.
- `commit()` saves the changes.

#### Always use placeholders
**Never** build a query by joining text together. Someone could type text that changes the query (SQL injection, which you'll see in Course 8). Placeholders keep the values and the command separate.

#### Getting results
```python
import sqlite3

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.execute("CREATE TABLE pets (name TEXT, age INTEGER)")
db.executemany("INSERT INTO pets VALUES (?, ?)", [("Miso", 3), ("Rex", 5), ("Pip", 1)])
one = db.execute("SELECT * FROM pets WHERE name = ?", ("Rex",)).fetchone()
print(one["name"], one["age"])
everyone = db.execute("SELECT * FROM pets ORDER BY age").fetchall()
print([row["name"] for row in everyone])
```
`fetchone` gives one row (or `None`), and `fetchall` gives a list. `row_factory = sqlite3.Row` lets you use column names.

#### Wrapping it in functions
```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")

def add_note(text):
    text = text.strip()
    if not text:
        raise ValueError("A note can't be empty")
    db.execute("INSERT INTO notes (text) VALUES (?)", (text,))
    db.commit()

def all_notes():
    return [row[0] for row in db.execute("SELECT text FROM notes ORDER BY id")]

add_note("Buy milk")
add_note("Learn SQL")
print(all_notes())
```
A one-item tuple needs a comma: `(text,)`.

## Watch out
- Forgetting `commit()`, so changes aren't saved.
- Building SQL with an f-string.
- Writing `(text)` instead of `(text,)` for one value.
- Forgetting to close or reuse connections carefully in bigger programs.

## Try these

1. (easy) Run the first example.
2. (easy) Change it to use a file called `pets.db`, run it twice, and see what happens.
3. (medium) Add a third pet and print only pets older than 1.
4. (medium) Write `add_pet(name, age)` and `find_pet(name)` functions.
5. (medium) Write `delete_pet(name)` and check it worked.
6. (hard) Make a small program that asks for notes in a loop and stores them in a file database.
7. (hard) Make `add_note` refuse empty and space-only text, as above, and test it.
8. (hard) Explain why `commit()` is needed.

## Check yourself

1. What is `?` in a query for?
2. What does `commit()` do?
3. What does `fetchone()` return when nothing matches?
4. How do you write a tuple with one value?

<details><summary>Answers</summary>

1. A placeholder for a value, kept separate from the command.
2. Saves the changes to the database.
3. `None`
4. `(value,)`

</details>

---
Previous: [Counting and averaging](08-counting-and-averaging.md) | [Back to the course](README.md) | Next: [A tiny web server](10-a-tiny-web-server.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
