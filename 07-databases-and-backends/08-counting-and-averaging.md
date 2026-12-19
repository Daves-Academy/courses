# Lesson 8: Counting and averaging

**Aggregate** functions turn many rows into one answer.

```sql
SELECT COUNT(*) FROM scores;
SELECT AVG(points) FROM scores;
SELECT MIN(points), MAX(points), SUM(points) FROM scores;
```

#### GROUP BY
Group the rows and calculate for each group:

```sql
SELECT subject, COUNT(*) AS entries, AVG(points) AS average
FROM scores
GROUP BY subject
ORDER BY average DESC;
```
This gives one row per subject.

#### Joining and grouping
```sql
SELECT s.name, AVG(sc.points) AS average
FROM students AS s
JOIN scores AS sc ON sc.student_id = s.id
GROUP BY s.id
ORDER BY average DESC;
```

#### WHERE and HAVING
`WHERE` filters rows **before** grouping. `HAVING` filters groups **after**.

```sql
SELECT subject, AVG(points) AS average
FROM scores
GROUP BY subject
HAVING AVG(points) > 65;
```

#### Rounding
```sql
SELECT subject, ROUND(AVG(points), 1) AS average FROM scores GROUP BY subject;
```

#### Check your thinking
When a number looks odd, run the plain `SELECT` for the same rows and count by hand. Averages of averages can mislead.

## Watch out
- Mixing a normal column with an aggregate and not grouping by it.
- Using `WHERE` to filter on an aggregate. Use `HAVING`.
- Forgetting `NULL`s are ignored by `AVG` and `COUNT(column)`.
- Trusting a number without checking a few rows.

## Try these

1. (easy) Count the rows in `scores`.
2. (easy) Find the highest and lowest points.
3. (medium) Find the average points per subject.
4. (medium) Find the average per student, with names, highest first.
5. (medium) Count how many scores each student has.
6. (hard) Show only subjects with more than one score, using `HAVING`.
7. (hard) Round the averages to one decimal place.
8. (hard) Explain the difference between `WHERE` and `HAVING`.

## Check yourself

1. What does `GROUP BY` do?
2. Which filters before grouping, `WHERE` or `HAVING`?
3. Does `AVG` count `NULL` values?
4. What does `COUNT(*)` count?

<details><summary>Answers</summary>

1. Makes one result row for each group of rows.
2. `WHERE`
3. No, it ignores them.
4. The rows.

</details>

---
Previous: [Joining tables](07-joining-tables.md) | [Back to the course](README.md) | Next: [SQL inside Python](09-sql-inside-python.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
