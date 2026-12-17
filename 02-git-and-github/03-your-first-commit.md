# Lesson 3: Your first commit

A **repository** is a folder Git is watching. Making a commit takes two steps: `add` picks what to save and `commit` saves it.

```bash
mkdir my-first-repo
cd my-first-repo
git init
echo "Hello Git" > hello.txt
git status
git add hello.txt
git commit -m "Add hello file"
git log --oneline
```
`git status` shows what has changed. Run it often.

## Your tasks
- **Start here:** follow the steps and read what `git status` says each time.
- **Build it:** add a second file and make a second commit.
- **Challenge:** change `hello.txt`, then run `git diff` before you add it. What does it show?

Next: [Undoing mistakes](04-undoing-mistakes.md)
