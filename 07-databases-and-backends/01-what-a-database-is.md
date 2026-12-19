# Lesson 1: What a database is

A **database** stores information in a way that is quick to search, safe to change and shared by many people or programs at once. Almost every app uses one. A game keeps scores in one, a shop keeps orders, and a school keeps timetables.

#### Tables
Data lives in **tables**, which look like spreadsheets.

| id | name | age |
|---|---|---|
| 1 | Sam | 14 |
| 2 | Ria | 12 |

- A **column** is one kind of information (name, age).
- A **row** is one thing (one student).
- A **primary key** is a column, usually `id`, that gives every row its own number so you can always find exactly that one.

#### SQL
You talk to most databases using **SQL** (say "sequel" or "S-Q-L"), a language for asking questions and making changes. It reads a bit like English: `SELECT name FROM students WHERE age > 12`.

#### SQLite
We'll use **SQLite**. It stores a whole database in one file, needs no setup, and is built into Python. It is used in phones, browsers and games. Bigger systems such as PostgreSQL and MySQL use the same SQL with some differences.

#### Spreadsheet or database?
A spreadsheet is fine for a small list that one person edits. Use a database when:
- there are lots of rows,
- several people or programs need it at once,
- the data connects (students, classes, scores), or
- mistakes would be costly.

#### Ways to run SQL
Install **DB Browser for SQLite** from [sqlitebrowser.org](https://sqlitebrowser.org/), which lets you type SQL and see tables. Or run it from Python (lesson 9). Make a new empty database to follow along.

## Watch out
- Thinking a database is just a big spreadsheet. The links between tables are the point.
- Mixing up the database (the whole thing), a table, and a row.
- Storing everything in one giant table.
- Believing SQL only works in one product. The basics are the same everywhere.

## Try these

1. (easy) Draw a table of your favourite games with at least four columns.
2. (easy) Mark the column you'd use as the primary key.
3. (medium) Design a table for a pet shelter. Write the columns and three example rows.
4. (medium) Install DB Browser for SQLite and make an empty database.
5. (medium) Write down three things a school would keep in a database.
6. (hard) Say for each case whether you'd use a spreadsheet or a database, and why: a shopping list, a school's grades, a game's high scores.
7. (hard) Find the name of one database used by a big website.
8. (hard) Explain, in two sentences, why a key must be different for every row.

## Check yourself

1. What is a row?
2. What does a primary key do?
3. What is SQL?
4. Why use SQLite for learning?

<details><summary>Answers</summary>

1. One item in a table, such as one student.
2. Gives every row its own number so you can find exactly that row.
3. A language for asking a database questions and changing its data.
4. It needs no setup, and a database is one file.

</details>

---
[Back to the course](README.md) | Next: [Making tables and adding data](02-making-tables-and-adding-data.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
