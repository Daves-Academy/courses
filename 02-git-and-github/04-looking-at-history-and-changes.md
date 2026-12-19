# Lesson 4: Looking at history and changes

The history is only useful if you can read it.

#### The log
```bash
git log
git log --oneline
git log --oneline --graph --all
git log -3
git log --stat
git log -- hello.txt
```
- `--oneline` gives one short line per commit.
- `--graph --all` draws the branches.
- `-3` shows only the last three.
- `--stat` shows which files changed.
- `-- hello.txt` shows only commits that touched that file.

Press `q` to leave the log viewer if it fills the screen.

#### What changed: diff
```bash
git diff                # changes not yet staged
git diff --staged       # changes staged for the next commit
git diff abc123 def456  # between two commits
```
A diff shows lines starting with `-` (removed) and `+` (added). Always run `git diff` before you commit. It's the best way to catch a mistake.

#### Look at an old version
```bash
git show abc123               # what one commit changed
git show abc123:hello.txt     # a file as it was then
```
The code `abc123` is the start of the commit's ID, which you can see in `git log --oneline`.

#### Who changed this line
```bash
git blame hello.txt
```
Shows who last changed each line, and in which commit. It's for understanding, not blaming people.

#### Searching the history
```bash
git log --grep="typo"
git log -S"score" --oneline
```
The first finds commits whose message mentions "typo". The second finds commits that added or removed the word "score".

## Watch out
- Forgetting to press `q` and thinking the terminal has frozen.
- Committing without looking at `git diff` first.
- Confusing `git diff` with `git diff --staged`.
- Using a commit ID that is too short or mistyped.

## Try these

1. (easy) Run `git log --oneline` in a repo with three commits.
2. (easy) Change a file and run `git diff` to read the change.
3. (medium) Stage the change and run `git diff --staged`.
4. (medium) Use `git show` on one commit and describe what it changed.
5. (medium) See an old version of a file with `git show commit:file`.
6. (hard) Draw the branch graph of a repo with `--graph --all`.
7. (hard) Use `git log --grep` to find a commit from its message.
8. (hard) Use `git blame` on a file and find who changed one line.

## Check yourself

1. Which command shows changes you haven't staged yet?
2. What does `git log --oneline` show?
3. How do you leave the log viewer?
4. What does `git blame` show?

<details><summary>Answers</summary>

1. `git diff`
2. One short line per commit.
3. Press `q`.
4. Who last changed each line, and in which commit.

</details>

---
Previous: [Your first commit](03-your-first-commit.md) | [Back to the course](README.md) | Next: [Undoing mistakes](05-undoing-mistakes.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
