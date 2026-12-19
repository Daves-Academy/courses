# Lesson 6: Designing tables and linking them

Imagine scores for students. You could put the student's name in every score row, but then a name change means editing many rows, and a typo makes "Sam" and "Sma" different people. Instead, give each thing **its own table** and link them with ids.

```sql
CREATE TABLE scores (
  id INTEGER PRIMARY KEY,
  student_id INTEGER NOT NULL,
  subject TEXT NOT NULL,
  points INTEGER NOT NULL CHECK (points BETWEEN 0 AND 100),
  FOREIGN KEY (student_id) REFERENCES students (id)
);

INSERT INTO scores (student_id, subject, points) VALUES
  (1, 'maths', 80), (1, 'art', 65),
  (2, 'maths', 70), (3, 'maths', 55),
  (4, 'art', 90);
```
`student_id` is a **foreign key**. It holds the `id` of a row in `students`. Each score points to exactly one student, and one student can have many scores. That is called a **one-to-many** relationship.

#### Rules of thumb
- One table for each kind of thing.
- Every table has a primary key.
- Don't store the same fact twice.
- Store one fact per column (not `"maths, art"` in one cell).

#### Many-to-many
Students and clubs: one student can join many clubs, and a club has many students. Use a third table, called a **join table**, that holds the pairs.

```text
students (id, name)
clubs (id, name)
memberships (student_id, club_id)
```

#### Draw it first
Sketch boxes for tables with lines between them before you write SQL. It's much cheaper to fix a drawing.

#### Turning foreign keys on
SQLite checks foreign keys only if you ask: `PRAGMA foreign_keys = ON;`

## Watch out
- Storing lists in one cell, such as `"maths, art"`.
- Repeating a name instead of using an id.
- Not making the foreign key column match the type of the key it points at.
- Forgetting to turn on foreign key checking in SQLite.

## Try these

1. (easy) Create the `scores` table and add the rows.
2. (easy) Say which column is the foreign key and what it points at.
3. (medium) Design (on paper) tables for a library: books, members and loans.
4. (medium) Design the join table for students and clubs and add two rows by hand.
5. (medium) Explain why `"maths, art"` in one cell is a bad idea.
6. (hard) Turn on foreign keys and try to add a score for a student who doesn't exist.
7. (hard) Draw a design for an online shop with customers, products and orders.
8. (hard) Say what is wrong with a table `orders (id, customer_name, customer_address, item)`.

## Check yourself

1. What is a foreign key?
2. What kind of relationship is student to scores?
3. When do you need a join table?
4. Why not repeat the student's name in every score row?

<details><summary>Answers</summary>

1. A column that holds the id of a row in another table.
2. One-to-many.
3. For a many-to-many relationship.
4. Changes and typos then cause mismatches.

</details>

---
Previous: [Changing and deleting data](05-changing-and-deleting-data.md) | [Back to the course](README.md) | Next: [Joining tables](07-joining-tables.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
