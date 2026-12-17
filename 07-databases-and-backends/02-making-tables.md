# Lesson 2: Making tables

This lesson and the next ones run SQL. Use [sqlitebrowser.org](https://sqlitebrowser.org/) or run it in Python (lesson 6).

```sql
CREATE TABLE students (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  age INTEGER
);

INSERT INTO students (name, age) VALUES ('Sam', 14), ('Ria', 12), ('Leo', 15);
```
`PRIMARY KEY` gives each row its own number. `NOT NULL` means it can't be empty.

## Your tasks
- **Start here:** run it.
- **Build it:** add two more students.
- **Challenge:** try to insert a student with no name. What happens?

Next: [Asking questions](03-asking-questions.md)
