# Lesson 3: Asking questions with SELECT

`SELECT` reads data. It never changes anything, so it's safe to experiment with.

```sql
SELECT * FROM students;
SELECT name, age FROM students;
SELECT name AS student, age FROM students ORDER BY name;
SELECT name FROM students ORDER BY age DESC LIMIT 2;
SELECT DISTINCT age FROM students;
```
- `*` means every column.
- `AS` gives a column a nicer name in the results.
- `ORDER BY` sorts (add `DESC` to go biggest first).
- `LIMIT 2` stops after two rows.
- `DISTINCT` removes repeats.

#### Doing sums
```sql
SELECT name, age + 1 AS next_year FROM students;
SELECT name || ' is ' || age AS sentence FROM students;
```
`||` joins text.

#### The order of a query
You write `SELECT ... FROM ... WHERE ... ORDER BY ... LIMIT ...`, always in that order. Read it as "choose these columns, from this table, filtered, sorted, limited".

#### Reading the result
The result is a new table. It isn't saved. Running `SELECT` again gives a fresh answer.

#### Style
Write the keywords in capitals and put each part on its own line when a query gets long. It makes mistakes easier to spot.

## Watch out
- Using `SELECT *` in finished programs, which fetches more than needed.
- Forgetting that `ORDER BY` goes before `LIMIT`.
- Using double quotes for text.
- Misspelling a column name, which gives an error.

## Try these

1. (easy) Run `SELECT * FROM students`.
2. (easy) Show just the names, sorted A to Z.
3. (medium) Show the three oldest students.
4. (medium) Show each student's name with their age next year.
5. (medium) Show the different ages (no repeats).
6. (hard) Show the youngest student with a single query.
7. (hard) Make a column that says "Sam is 14" for each row.
8. (hard) Explain why SELECT can't break anything.

## Check yourself

1. What does `*` mean in `SELECT *`?
2. How do you sort biggest first?
3. What does `DISTINCT` do?
4. What does `LIMIT 3` do?

<details><summary>Answers</summary>

1. Every column.
2. `ORDER BY column DESC`
3. Removes repeated results.
4. Returns at most three rows.

</details>

---
Previous: [Making tables and adding data](02-making-tables-and-adding-data.md) | [Back to the course](README.md) | Next: [Filtering with WHERE](04-filtering-with-where.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
