# Lesson 4: Filtering with WHERE

`WHERE` keeps only the rows that match a test.

```sql
SELECT name, age FROM students WHERE age >= 14;
SELECT name FROM students WHERE name = 'Sam';
SELECT name FROM students WHERE age BETWEEN 13 AND 14;
SELECT name FROM students WHERE name IN ('Sam', 'Zoe');
SELECT name FROM students WHERE age > 12 AND NOT name = 'Leo';
SELECT name FROM students WHERE age < 13 OR age > 14;
```
Comparisons are `=`, `<>` (not equal), `<`, `>`, `<=`, `>=`. One `=` is the test in SQL.

#### Searching text
```sql
SELECT name FROM students WHERE name LIKE 'S%';
SELECT name FROM students WHERE name LIKE '%a%';
```
`%` means "anything". `_` means exactly one character. `LIKE` isn't case-sensitive for plain letters in SQLite.

#### NULL
`NULL` means "no value". It isn't zero or empty text. You can't test it with `=`:

```sql
SELECT name FROM students WHERE age IS NULL;
SELECT name FROM students WHERE age IS NOT NULL;
```

#### Brackets
`AND` is worked out before `OR`. Use brackets to be clear:

```sql
SELECT name FROM students WHERE (age = 14 OR age = 15) AND name <> 'Leo';
```

#### Counting matches
```sql
SELECT COUNT(*) FROM students WHERE age >= 14;
```

## Watch out
- Writing `WHERE age = NULL`. Use `IS NULL`.
- Forgetting the single quotes around text.
- Mixing `AND` and `OR` without brackets and getting a surprise.
- Expecting `LIKE 'S'` to match "Sam". You need `'S%'`.

## Try these

1. (easy) Show students aged 14 or older.
2. (easy) Find the student called Sam.
3. (medium) Show students whose names start with Z.
4. (medium) Show students aged 13 or 14, using `BETWEEN`.
5. (medium) Show students whose name contains the letter "a".
6. (hard) Show students aged 14 who are not called Sam.
7. (hard) Count how many students are younger than 14.
8. (hard) Explain why `WHERE age = NULL` finds nothing, and what to write instead.

## Check yourself

1. How do you test for a missing value?
2. What does `%` mean in `LIKE`?
3. Which runs first, `AND` or `OR`?
4. What does `BETWEEN 13 AND 14` include?

<details><summary>Answers</summary>

1. `IS NULL`
2. Any run of characters, including none.
3. `AND`
4. Both 13 and 14.

</details>

---
Previous: [Asking questions with SELECT](03-asking-questions-with-select.md) | [Back to the course](README.md) | Next: [Changing and deleting data](05-changing-and-deleting-data.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
