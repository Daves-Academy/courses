# Lesson 3: Building it

#### The loop
Repeat for each step:

1. Pick the next step from your list.
2. Write the smallest code that does it.
3. **Run it.**
4. Fix what's wrong.
5. Commit.

Never write a lot of code before running it. A bug is easy to find when you've changed five lines, and horrible when you've changed 500.

#### Commit
After each working step, commit with a short message that says what you did: `ask one question`, `add score`, `fix empty answer`.

```bash
git add .
git commit -m "add score"
```

#### Keep code readable
- Use clear names (`score`, not `x`).
- Make small functions that each do one job.
- Add a comment when the reason isn't obvious.
- Delete code you don't use.

#### When you're stuck
1. Read the error message properly.
2. Check spelling, capitals, brackets and quotes.
3. Print values to see what's really happening.
4. Shrink the problem: remove code until it works.
5. Explain it out loud.
6. Take a break.
7. Ask a clear question: what you wanted, what happened, what you tried.

A bug that survives for more than an hour is a sign to take a break, not to push harder.

#### Don't go off track
You'll think of new ideas. Write them on your "later" list and carry on. Adding features before finishing version 1 is the main way projects die.

#### Keep notes
A short log of what you did each day and what you learned is useful when you come back and when you write the README.

#### Backing up
Push to GitHub regularly so a broken laptop doesn't take your project with it. Don't push secrets.

## Watch out
- Writing lots of code without running it.
- Giant commits with the message "stuff".
- Adding features before finishing version 1.
- Copying code you don't understand.

## Try these

1. (easy) Build the first step and run it.
2. (easy) Commit it with a clear message.
3. (medium) Finish all the must-have steps, committing after each.
4. (medium) Write down one bug and how you found it.
5. (medium) Rename one unclear variable or function.
6. (hard) Push your repository to GitHub and check it's there.
7. (hard) Add three ideas to a "later" list instead of building them.
8. (hard) Write a daily log for three days.

## Check yourself

1. What should you do after writing each small piece of code?
2. What makes a good commit message?
3. What should you do with new feature ideas mid-project?
4. What's a good rule for a bug that survives an hour?

<details><summary>Answers</summary>

1. Run it.
2. A short description of what you did.
3. Put them on a "later" list.
4. Take a break.

</details>

---
Previous: [Planning](02-planning.md) | [Back to the course](README.md) | Next: [Testing and improving](04-testing-and-improving.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
