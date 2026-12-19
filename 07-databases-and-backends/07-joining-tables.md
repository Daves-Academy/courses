# Lesson 7: Joining tables

A **join** puts related rows from two tables side by side.

```sql
SELECT students.name, scores.subject, scores.points
FROM students
JOIN scores ON scores.student_id = students.id;
```
`ON` says how rows match: a score belongs with the student whose `id` equals its `student_id`.

#### Shorter with aliases
```sql
SELECT s.name, sc.subject, sc.points
FROM students AS s
JOIN scores AS sc ON sc.student_id = s.id
WHERE sc.points >= 70
ORDER BY sc.points DESC;
```
An **alias** (`s`, `sc`) is a short nickname for a table.

#### INNER and LEFT
A plain `JOIN` (an inner join) shows only students **who have scores**. A `LEFT JOIN` keeps every student, with empty (`NULL`) results for those with none:

```sql
SELECT s.name, sc.points
FROM students AS s
LEFT JOIN scores AS sc ON sc.student_id = s.id;
```
Max has no scores, and appears with a blank. Use `LEFT JOIN` when you want "everyone, including those with nothing".

#### Joining three tables
Keep adding joins: `JOIN clubs ON ...`. Build it one join at a time, checking the result each step.

#### Find rows with no match
```sql
SELECT s.name
FROM students AS s
LEFT JOIN scores AS sc ON sc.student_id = s.id
WHERE sc.id IS NULL;
```

## Watch out
- Forgetting the `ON`, which pairs every row with every row (a huge result).
- Ambiguous column names such as `id`, which are in both tables. Use `table.column`.
- Using an inner join and losing rows with no match.
- Joining on the wrong columns.

## Try these

1. (easy) Show each student's name with their subjects and points.
2. (easy) Only show scores of 70 or more.
3. (medium) Use aliases to shorten the query.
4. (medium) Show every student, including those with no scores, using `LEFT JOIN`.
5. (medium) Sort the joined result by points, highest first.
6. (hard) Find students with no scores at all.
7. (hard) Show the name of the student with the single highest score.
8. (hard) Explain what happens if you leave out `ON`.

## Check yourself

1. What does `ON` do in a join?
2. What is the difference between `JOIN` and `LEFT JOIN`?
3. What is a table alias?
4. How do you find rows with no match?

<details><summary>Answers</summary>

1. Says how rows in the two tables match.
2. `LEFT JOIN` keeps all rows from the left table, even without a match.
3. A short nickname for a table in a query.
4. A `LEFT JOIN` where the other table's key `IS NULL`.

</details>

---
Previous: [Designing tables and linking them](06-designing-tables-and-linking-them.md) | [Back to the course](README.md) | Next: [Counting and averaging](08-counting-and-averaging.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
