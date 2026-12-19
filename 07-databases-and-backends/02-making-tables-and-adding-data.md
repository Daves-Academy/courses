# Lesson 2: Making tables and adding data

This lesson and the next ones build on each other, using the same database. Run the SQL in DB Browser, or in Python later.

```sql
CREATE TABLE students (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  age INTEGER
);
```
- `CREATE TABLE` makes a table.
- Each line gives a **column**, its **type**, and optional rules.
- `PRIMARY KEY` gives each row its own number, which SQLite fills in for you.
- `NOT NULL` means the column can't be empty.

#### Types in SQLite
| Type | For |
|---|---|
| `INTEGER` | whole numbers |
| `REAL` | decimals |
| `TEXT` | words |
| `BLOB` | raw data such as a picture |

Dates are normally stored as text like `2026-12-17`.

#### Adding rows
```sql
INSERT INTO students (name, age) VALUES ('Sam', 14), ('Ria', 12), ('Leo', 15);
INSERT INTO students (name, age) VALUES ('Zoe', 13), ('Max', 14);
```
Text goes in single quotes. List the columns, then the values in the same order. We left out `id` so SQLite numbers them.

#### Other rules
```sql
CREATE TABLE pets (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  species TEXT DEFAULT 'unknown',
  age INTEGER CHECK (age >= 0)
);
```
`DEFAULT` fills in a value when you don't. `CHECK` refuses bad data. Putting the rules in the database means no program can sneak in nonsense.

#### Getting errors
```text
INSERT INTO students (age) VALUES (10);
```
This fails: `NOT NULL constraint failed: students.name`. The database protected itself. Read errors in SQL like Python ones, and fix the cause.

## Watch out
- Forgetting quotes around text values.
- Putting values in a different order from the columns.
- Using double quotes for text (single quotes are standard).
- Forgetting that `CREATE TABLE` can only run once for the same name.

## Try these

1. (easy) Create the `students` table and add the five students.
2. (easy) Try to insert a student with no name and read the error.
3. (medium) Create a `pets` table with a `CHECK` that age isn't negative.
4. (medium) Add three pets, and try one with a negative age.
5. (medium) Make a `games` table with a `DEFAULT` for the platform.
6. (hard) Insert a name with an apostrophe, such as O'Brien. Work out how to do it (hint: double the apostrophe).
7. (hard) Create a table with a `UNIQUE` column for email addresses and test that duplicates fail.
8. (hard) Decide the best type for: a price, a username, a birth date, a count of lives.

## Check yourself

1. What does `NOT NULL` do?
2. What quotes do text values use in SQL?
3. What does `PRIMARY KEY` do?
4. What does `CHECK` do?

<details><summary>Answers</summary>

1. Stops a column being left empty.
2. Single quotes.
3. Gives each row its own unique id.
4. Refuses values that break a rule, such as a negative age.

</details>

---
Previous: [What a database is](01-what-a-database-is.md) | [Back to the course](README.md) | Next: [Asking questions with SELECT](03-asking-questions-with-select.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
