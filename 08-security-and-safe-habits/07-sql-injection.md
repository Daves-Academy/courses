# Lesson 7: SQL injection

When a program builds a database command by joining typed text into it, the typed text can change the command. This is called **SQL injection**, and it is one of the oldest and most damaging web bugs. It's completely preventable.

#### The problem and the fix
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
In the unsafe version the quote inside `typed` closes the text early and `OR '1'='1'` makes the test always true, so **everyone's rows** come back. In the safe version, the database treats the whole of `typed` as a plain value to look for, so nothing matches.

#### The rule
**Never build SQL by joining text. Always pass values separately with placeholders (`?`).** Frameworks and libraries have the same feature under different names (parameters, prepared statements, query builders).

#### What attackers can do
With injection they might read other people's data, change or delete rows, or skip a login check. A famous joke shows a school database table being dropped by a student's name.

#### Table and column names
Placeholders only work for **values**. If you must let a user choose a column or sort order, compare against a fixed allow-list:

```python
ALLOWED = {"name", "age"}
column = "age"
if column not in ALLOWED:
    raise ValueError("bad column")
print(f"SELECT * FROM students ORDER BY {column}")
```

#### Defence in depth
- Give the database user only the permissions it needs.
- Validate input too (the last lesson).
- Don't show database error messages to users. They reveal how your database is built.
- Keep software updated.

#### The same idea elsewhere
Any time you mix typed text into a command (a shell command, an HTML page, a file path), the same kind of bug can appear. Keep data and instructions separate.

## Watch out
- Using an f-string or `+` to build SQL.
- Thinking quotes can be "cleaned out" by hand. Use placeholders.
- Using placeholders for the value but joining the column name.
- Showing raw database errors to users.

## Try these

1. (easy) Run the example and read both results.
2. (easy) Change `typed` to a real name and check both versions behave the same.
3. (medium) Write `find_user(name)` safely using a placeholder.
4. (medium) Try your safe function with `x' OR '1'='1` and show it finds nobody.
5. (medium) Write a safe `sort_students(column)` using an allow-list.
6. (hard) Explain in your own words why placeholders stop the problem.
7. (hard) Explain why showing database errors to users is risky.
8. (hard) Find out how your favourite language or framework spells "placeholder" or "parameter".

## Check yourself

1. What is SQL injection?
2. What is the fix?
3. Can placeholders be used for table names?
4. Why not show database errors to users?

<details><summary>Answers</summary>

1. Typed text changing a database command because it was joined into the SQL.
2. Pass values with placeholders instead of joining text.
3. No, use a fixed allow-list for names.
4. They reveal details attackers can use.

</details>

---
Previous: [Trusting input](06-trusting-input.md) | [Back to the course](README.md) | Next: [Permissions and privacy](08-permissions-and-privacy.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
