# Lesson 3: Your first commit

A **repository** is a folder Git is watching. Making a commit takes two steps. `git add` picks what goes into the next snapshot, and `git commit` saves it.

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

#### What happens
1. `git init` starts a repo in the folder. It makes a hidden `.git` folder where the history lives. Never delete it.
2. You make or change a file.
3. `git status` shows what changed. Run it all the time.
4. `git add hello.txt` puts the file in the **staging area**, a waiting room for the next commit.
5. `git commit -m "message"` saves the snapshot.

#### Why a staging area
You can change many files but commit only some of them, so each commit does one thing. `git add .` stages everything in the folder. Use it carefully and check with `git status` first.

#### Good commit messages
Say what the commit does, in plain words, short:

- `fix typo in the intro`
- `add the quiz page`
- `stop the score going below zero`

Not `update`, `stuff` or `asdf`.

#### The three places
| Place | What it is |
|---|---|
| working folder | the files you edit |
| staging area | what's lined up for the next commit |
| repository | the saved history |

## Watch out
- Running `git commit` before `git add`, and being told there is nothing to commit.
- Running `git init` inside another repo, which makes a repo inside a repo.
- Writing useless commit messages like `update`.
- Using `git add .` without looking, and committing files you meant to leave out.

## Try these

1. (easy) Follow the steps above and read what `git status` says at each point.
2. (easy) Look at your history with `git log --oneline`.
3. (medium) Add a second file and make a second commit with a good message.
4. (medium) Change `hello.txt` and use `git status` to see it marked as modified.
5. (medium) Stage a file, then make a change, and use `git status` to see the same file in both lists.
6. (hard) Make three files, but commit only two of them in one commit, and the third in another.
7. (hard) Find where `.git` lives and look at what's inside without changing anything.
8. (hard) Write three bad commit messages and rewrite each as a good one.

## Check yourself

1. What does `git init` do?
2. What does `git add` do?
3. Why does Git have a staging area?
4. What makes a good commit message?

<details><summary>Answers</summary>

1. Starts a repository in the current folder.
2. Puts changes in the staging area for the next commit.
3. So you can commit only some changes, one thing at a time.
4. A short, plain description of what the commit does.

</details>

---
Previous: [Setting up](02-setting-up.md) | [Back to the course](README.md) | Next: [Looking at history and changes](04-looking-at-history-and-changes.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
