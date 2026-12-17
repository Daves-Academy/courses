# Lesson 4: Changing and deleting

Always use `WHERE`. Without it, you change or delete every row.

```sql
UPDATE students SET age = 13 WHERE name = 'Ria';
DELETE FROM students WHERE name = 'Leo';
SELECT * FROM students;
```

## Your tasks
- **Start here:** run it and check the result.
- **Build it:** change Sam's age.
- **Challenge:** explain what would happen without `WHERE name = 'Leo'`.

Next: [Two tables](05-two-tables.md)
