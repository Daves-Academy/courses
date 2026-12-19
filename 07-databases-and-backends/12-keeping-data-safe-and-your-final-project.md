# Lesson 12: Keeping data safe, and your final project

#### Safe habits
- **Collect less.** Don't store what you don't need. Data you never keep can't leak.
- **Never store passwords in plain text.** Course 8 shows how to hash them.
- **Use placeholders** for every value in every query.
- **Limit access.** The program that shows scores doesn't need permission to delete tables.
- **Back up** the database file, and test that the backup works.
- **Say what you collect** and why, and let people ask for their data to be deleted.
- **Children's data** needs extra care. Avoid real names, photos and locations.
- **Don't put real people's data in examples** you share.

#### Planning a project
Ideas:
- A quiz with questions and scores in SQLite.
- A book or game collection tracker with a small web page.
- A school club sign-up, with names kept to a minimum.
- A high-score API for a game you built.

#### Steps
1. Write one sentence on what it stores and who uses it.
2. Draw the tables and the links between them.
3. Create them with sensible rules (`NOT NULL`, `CHECK`, foreign keys).
4. Write the SQL queries you need first and test them in DB Browser.
5. Wrap them in Python functions.
6. Add a small server or a menu on top.
7. Check the awkward cases: empty input, huge input, emoji, duplicates, missing rows.
8. Back it up.

#### Starter schema: a quiz
```sql
CREATE TABLE quiz_questions (
  id INTEGER PRIMARY KEY,
  question TEXT NOT NULL,
  answer TEXT NOT NULL
);

CREATE TABLE quiz_results (
  id INTEGER PRIMARY KEY,
  player TEXT NOT NULL CHECK (length(player) BETWEEN 1 AND 20),
  score INTEGER NOT NULL CHECK (score >= 0),
  played_on TEXT NOT NULL DEFAULT (date('now'))
);

INSERT INTO quiz_questions (question, answer) VALUES
  ('What is 3 + 4?', '7'),
  ('Capital of France?', 'paris');

SELECT player, MAX(score) AS best
FROM quiz_results
GROUP BY player
ORDER BY best DESC
LIMIT 5;
```

## Watch out
- Collecting more personal data than needed.
- Building the server before designing the tables.
- No backup.
- Testing only with tidy data.

## Try these

1. (easy) Choose a project and write one sentence about it.
2. (medium) Draw the tables for it and list the columns and keys.
3. (hard) Create the tables, add sample data, and write three queries it needs.

## Check yourself

1. Why collect less data?
2. Why design tables before coding?
3. What should never be stored in plain text?
4. What should you do with a backup?

<details><summary>Answers</summary>

1. Data you don't keep can't be leaked or misused.
2. It's much cheaper to fix a drawing than a finished system.
3. Passwords.
4. Test that you can restore from it.

</details>

---
Previous: [An API with a database](11-an-api-with-a-database.md) | [Back to the course](README.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
