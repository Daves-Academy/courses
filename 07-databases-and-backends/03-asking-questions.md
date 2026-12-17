# Lesson 3: Asking questions

`SELECT` reads data.

```sql
SELECT * FROM students;
SELECT name, age FROM students WHERE age >= 13 ORDER BY name;
SELECT COUNT(*) FROM students;
```
`*` means every column. `WHERE` filters, and `ORDER BY` sorts.

## Your tasks
- **Start here:** run each line.
- **Build it:** find the students younger than 14.
- **Challenge:** find the oldest student with `ORDER BY age DESC LIMIT 1`.

Next: [Changing and deleting](04-changing-and-deleting.md)
