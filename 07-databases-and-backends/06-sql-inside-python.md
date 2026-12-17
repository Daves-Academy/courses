# Lesson 6: SQL inside Python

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
The `?` marks are **placeholders**. Always use them. Never join typed text into SQL yourself (you'll see why in the security course).
`":memory:"` keeps the database in memory. Use a file name like `pets.db` to keep it.

## Your tasks
- **Start here:** run it.
- **Build it:** use a file name so the data stays after the program ends.
- **Challenge:** add a function `add_pet(name, age)`.

Next: [A tiny web server](07-a-tiny-web-server.md)
