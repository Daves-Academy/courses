# Lesson 5: Undoing mistakes

Git lets you go back. The key habit: **commit before you try something risky.** Anything committed can nearly always be recovered. Anything you never committed can't.

#### Throw away uncommitted changes
```bash
git restore hello.txt
```
This puts the file back to how it was at the last commit. **It can't be undone**, because those edits were never saved in Git. Check `git status` and `git diff` first.

#### Unstage
```bash
git restore --staged hello.txt
```
The file stays changed, but is taken out of the next commit.

#### Fix the last commit message
```bash
git commit --amend -m "better message"
```
Only do this if you haven't pushed the commit yet.

#### Undo a commit safely
```bash
git revert HEAD
```
This makes a **new commit that does the opposite** of the last one. Nothing is deleted, and the history stays honest. It's safe even after you've shared the commit.

#### Go back and look
```bash
git switch --detach abc123
git switch main
```
This lets you look at an old state, then come back. Don't commit while detached.

#### Dangerous: reset
```bash
git reset --soft HEAD~1   # undo the commit, keep the changes staged
git reset --hard HEAD~1   # undo the commit AND throw away the changes
```
`--hard` destroys work. Never use `reset` on commits you've already shared. Use `revert` instead.

#### A safety net
`git reflog` lists everywhere HEAD has been, even after a reset, so a "lost" commit can often be found and recovered.

## Watch out
- Using `git restore` and losing work that was never committed.
- Using `git reset --hard` without a backup.
- Amending a commit that has already been pushed.
- Panicking. Stop, run `git status`, and read it.

## Try these

1. (easy) Change a file, then use `git restore` to get the old version back.
2. (easy) Stage a file, then unstage it.
3. (medium) Make a commit by mistake and cancel it with `git revert`.
4. (medium) Fix the message of your last commit with `--amend`.
5. (medium) Use `git switch --detach` to look at an older commit, then come back.
6. (hard) Use `git reset --soft HEAD~1` to undo a commit and re-commit it as two separate commits.
7. (hard) Use `git reflog` to find a commit you "lost" after a reset.
8. (hard) Write down which undo command is safe on shared work, and why.

## Check yourself

1. Which command safely undoes a commit by making a new one?
2. What does `git restore file` do to uncommitted edits?
3. Why is `reset --hard` risky?
4. What does `git reflog` do?

<details><summary>Answers</summary>

1. `git revert`
2. Throws them away, and it can't be undone.
3. It deletes commits and changes from your working folder.
4. Lists where HEAD has been, helping you recover lost commits.

</details>

---
Previous: [Looking at history and changes](04-looking-at-history-and-changes.md) | [Back to the course](README.md) | Next: [Branches](06-branches.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
