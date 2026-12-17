# Lesson 7: SQL injection

When a program joins typed text into SQL, the text can change the command. This is called **SQL injection**. Here is the problem and the fix:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, secret TEXT)")
db.execute("INSERT INTO users VALUES ('sam', 'blue'), ('ria', 'red')")

typed = "nobody' OR '1'='1"

unsafe = f"SELECT * FROM users WHERE name = '{typed}'"
print("Unsafe finds:", db.execute(unsafe).fetchall())

safe = db.execute("SELECT * FROM users WHERE name = ?", (typed,))
print("Safe finds:", safe.fetchall())
```
The unsafe line returns everyone. The safe version treats the text as plain data. **Always use placeholders.**

## Your tasks
- **Start here:** run it.
- **Build it:** change `typed` to a real name and see both behave the same.
- **Challenge:** explain in your own words why placeholders stop the problem.

Next: [Permissions and privacy](08-permissions-and-privacy.md)
