# Lesson 5: Changing and deleting data

```sql
UPDATE students SET age = 13 WHERE name = 'Ria';
DELETE FROM students WHERE name = 'Leo';
SELECT * FROM students;
```
- `UPDATE ... SET column = value WHERE ...` changes matching rows.
- `DELETE FROM ... WHERE ...` removes matching rows.

#### The big danger
```text
UPDATE students SET age = 0;
DELETE FROM students;
```
With no `WHERE`, **every row** changes or goes. There is no "undo". Before any `UPDATE` or `DELETE`, run the same `WHERE` in a `SELECT` first and check which rows match.

```sql
SELECT * FROM students WHERE name = 'Max';
```
Only if that shows what you expect, change `SELECT *` to `DELETE`.

#### Changing several columns
```sql
UPDATE students SET name = 'Maxine', age = 15 WHERE name = 'Max';
```

#### Transactions
A **transaction** groups changes so they all happen or none do. You can check, then keep or cancel them:

```text
BEGIN;
DELETE FROM students WHERE age > 13;
SELECT * FROM students;
ROLLBACK;     -- undo everything since BEGIN (use COMMIT; to keep it)
```
That is also why banks never do "take money out" and "put money in" as separate unprotected steps.

#### Back up first
Before you change a lot of real data, copy the database file.

## Watch out
- Running `UPDATE` or `DELETE` with no `WHERE`.
- Writing `WHERE` with a typo so it matches nothing, and thinking it worked.
- Deleting when you meant to set a value.
- No backup.

## Try these

1. (easy) Change Ria's age to 13 and check the result.
2. (easy) Delete Leo and check.
3. (medium) Use `SELECT` first, then `DELETE`, for one student of your choice.
4. (medium) Change two columns of one row in a single `UPDATE`.
5. (medium) Add 1 to everybody's age (that one is meant to have no `WHERE`).
6. (hard) Use `BEGIN`, delete everyone over 13, look at the table, then `ROLLBACK`.
7. (hard) Explain why a bank needs transactions.
8. (hard) Write a three-step habit for safely deleting rows.

## Check yourself

1. What happens if you forget `WHERE` on a `DELETE`?
2. What should you do before an `UPDATE` or `DELETE`?
3. What does `ROLLBACK` do?
4. Why take a backup?

<details><summary>Answers</summary>

1. Every row is deleted.
2. Run the same `WHERE` in a `SELECT` and check the rows.
3. Cancels the changes since `BEGIN`.
4. There's no undo for deleted data.

</details>

---
Previous: [Filtering with WHERE](04-filtering-with-where.md) | [Back to the course](README.md) | Next: [Designing tables and linking them](06-designing-tables-and-linking-them.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
