# Lesson 10: Keeping secrets and clutter out

#### .gitignore
A file called `.gitignore` lists files Git should skip. Put it in the root of your repo.

```text
.env
node_modules/
*.log
__pycache__/
.DS_Store
```
- A name ignores that file.
- `folder/` ignores a whole folder.
- `*.log` ignores every file ending in `.log`.

Add `.gitignore` **before** the first commit of those files. A file that is already tracked stays tracked.

```bash
git status
git rm --cached .env
```
`git rm --cached` stops tracking a file without deleting it from your computer.

#### Secrets
A **secret** is a password, API key or token. If you commit one, assume it's stolen. Bots scan GitHub for them within minutes.

- Keep secrets in a `.env` file that `.gitignore` lists, or in your host's secret settings.
- Deleting the file in a later commit **doesn't remove it from history**.
- If you pushed a secret: **change it straight away**. That is the real fix. Cleaning history is a second step.
- GitHub's **push protection** can block a push that contains a known kind of secret. Turn it on.

#### README and licence
A `README.md` is the front page of your repo. Say what it is, how to run it, and how to help.

```text
# My Quiz
A small quiz game in Python.

## Run it
python quiz.py
```
A **licence** says what others may do with your code. [choosealicense.com](https://choosealicense.com/) helps you pick one. Without one, nobody else is allowed to reuse your code.

#### Large and generated files
Don't commit big files, build output or things you can recreate. They slow the repo down.

## Watch out
- Committing a `.env` file because `.gitignore` was added too late.
- Thinking deleting a secret in a new commit makes it safe.
- Committing a whole `node_modules` folder.
- No README, so nobody knows what the project is.

## Try these

1. (easy) Make a `.gitignore` with `.env` and `*.log` in it.
2. (easy) Create a `.env` file and check `git status` ignores it.
3. (medium) Make a file called `secret.txt`, commit it by mistake, then stop tracking it with `git rm --cached`.
4. (medium) Write a short README for a project of yours.
5. (medium) Choose a licence and explain why.
6. (hard) Find out what GitHub's push protection does and turn it on for a repo.
7. (hard) Write a checklist you'll run before every push.
8. (hard) Find out how to remove a file from the whole history, and why it's a last resort.

## Check yourself

1. What is `.gitignore` for?
2. If you commit a password, what must you do first?
3. Does deleting a file in a new commit remove it from history?
4. What does a licence do?

<details><summary>Answers</summary>

1. Listing files Git should not track.
2. Change the password straight away.
3. No.
4. Says what others may do with your code.

</details>

---
Previous: [Merge conflicts](09-merge-conflicts.md) | [Back to the course](README.md) | Next: [Working with other people](11-working-with-other-people.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
