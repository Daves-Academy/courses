# Lesson 1: What Git is

**Git** keeps the history of your files. Each time you save a snapshot, called a **commit**, Git remembers exactly what every file looked like at that moment. You can look back, compare, and undo mistakes. It runs on your own computer and doesn't need the internet.

**GitHub** is a website that stores Git projects online so you can back them up, share them and work with other people. Git and GitHub are different things. Git is the tool; GitHub is one place to keep what it makes.

#### Why bother
Without Git, projects end up as `essay-final`, `essay-final2` and `essay-REALLY-final`. With Git you keep one copy, and the history is stored for you.

#### The words you need
| Word | Meaning |
|---|---|
| **repository** (repo) | a project folder that Git is watching |
| **commit** | a saved snapshot, with a message saying what changed |
| **branch** | a separate line of work |
| **remote** | a copy of the repo somewhere else, such as GitHub |
| **clone** | download a copy of a repo |

#### The terminal
Git is used by typing commands. On Windows, open **PowerShell**. On a Mac, open **Terminal**. You type a command and press Enter.

#### Installing
Download Git from [git-scm.com](https://git-scm.com/downloads) and run the installer. The default choices are fine. Then check it worked:

```bash
git --version
```
You should see a version number. If you get "command not found", close the terminal and open a new one.

#### A few terminal basics
```bash
pwd          # where am I? (Windows PowerShell: pwd works too)
ls           # list files here
cd folder    # go into a folder
cd ..        # go up one folder
mkdir name   # make a folder
```

## Watch out
- Typing `git` commands in the wrong folder. Check with `pwd` first.
- Mixing up Git and GitHub.
- Not restarting the terminal after installing.
- Copying a command with a stray space or quote and getting a strange error.

## Try these

1. (easy) Install Git and run `git --version`.
2. (easy) Open your terminal and use `pwd` and `ls` to look around.
3. (medium) Make a folder called `academy-practice` and move into it with `cd`.
4. (medium) Write, in your own words, what a commit is.
5. (medium) Write what the difference is between Git and GitHub.
6. (hard) Find out what "version control" means and name two other tools that do the same job.
7. (hard) Run `git help commit` or `git commit --help` and find one option you didn't know about.
8. (hard) Explain why Git works without the internet.

## Check yourself

1. What is a commit?
2. Is GitHub the same as Git?
3. What is a repository?
4. Does Git need the internet?

<details><summary>Answers</summary>

1. A saved snapshot of your project, with a message.
2. No. Git is the tool; GitHub is a website that stores Git projects.
3. A project folder that Git is watching.
4. No, only to share with a remote like GitHub.

</details>

---
[Back to the course](README.md) | Next: [Setting up](02-setting-up.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
