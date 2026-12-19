# Lesson 6: Branches

A **branch** is a separate line of work. You can try an idea without touching `main`, and merge it back if it works. Keep `main` as the version that always works.

```bash
git switch -c add-colours
echo "red" > colours.txt
git add colours.txt
git commit -m "add colours file"
git switch main
git merge add-colours
git branch -d add-colours
```
- `git switch -c name` makes a new branch and moves to it.
- `git switch name` moves to an existing branch.
- `git merge name` brings that branch's work into the one you're on.
- `git branch -d name` deletes a finished branch (the commits stay in history).

#### What you see
After switching back to `main`, `colours.txt` disappears from your folder until you merge, because it only exists on the other branch. Git swaps the files as you switch.

#### Listing
```bash
git branch
git branch -a
```
The `*` marks the branch you're on.

#### Naming
Use short, clear names: `add-quiz`, `fix-login`, `try-dark-mode`.

#### Fast-forward and merge commits
If `main` hasn't changed since you branched, Git just moves it forward (a **fast-forward**). If both have changed, Git makes a **merge commit** that joins them. If both changed the same lines, you get a conflict (next lessons).

#### A good workflow
1. Switch to `main` and make sure it's up to date.
2. Make a branch for the job.
3. Commit small steps.
4. Test it.
5. Merge, then delete the branch.

## Watch out
- Committing straight to `main` when you meant to be on a branch. Check with `git branch`.
- Switching branches with uncommitted changes and getting an error. Commit or stash first.
- Deleting a branch with `-D` when it hasn't been merged, and losing the work.
- Long-lived branches that drift far from `main`.

## Try these

1. (easy) Make a branch, add a file on it, and switch back to see the file vanish.
2. (easy) Merge the branch and see the file appear on `main`.
3. (medium) Make two branches with different files and merge both.
4. (medium) Use `git branch` to see which branch you're on.
5. (medium) Delete a merged branch.
6. (hard) Use `git log --graph --oneline --all` to draw your branches.
7. (hard) Make changes on both `main` and a branch, then merge, and see the merge commit.
8. (hard) Write a rule for your own projects about when to branch.

## Check yourself

1. What does `git switch -c idea` do?
2. Why does a file vanish when you switch back to `main`?
3. What does `git merge` do?
4. What is `main` usually used for?

<details><summary>Answers</summary>

1. Makes a new branch called `idea` and moves to it.
2. It only exists on the other branch.
3. Brings another branch's changes into the one you're on.
4. The version that always works.

</details>

---
Previous: [Undoing mistakes](05-undoing-mistakes.md) | [Back to the course](README.md) | Next: [Sharing on GitHub](07-sharing-on-github.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
