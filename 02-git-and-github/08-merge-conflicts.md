# Lesson 8: Merge conflicts

A **conflict** happens when two branches change the same line. Git can't choose, so it asks you.

```text
<<<<<<< HEAD
favourite colour: blue
=======
favourite colour: green
>>>>>>> other-branch
```
Edit the file so it holds the one you want, delete the three marker lines, then run `git add` and `git commit`.

## Your tasks
- **Start here:** change the same line on two branches and merge them to make a conflict.
- **Build it:** fix it by hand.
- **Challenge:** find out what `git merge --abort` does.

Next: [Good habits](09-good-habits.md)
