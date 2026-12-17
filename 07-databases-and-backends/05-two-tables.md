# Lesson 5: Two tables

Put each kind of thing in its own table and connect them with ids. A **join** combines them.

```sql
CREATE TABLE scores (student_id INTEGER, points INTEGER);
INSERT INTO scores VALUES (1, 80), (2, 65);

SELECT students.name, scores.points
FROM students
JOIN scores ON scores.student_id = students.id;
```

## Your tasks
- **Start here:** run it.
- **Build it:** add another score for Sam and run the join again.
- **Challenge:** find the average points with `AVG(points)`.

Next: [SQL inside Python](06-sql-inside-python.md)
