# Lesson 7: Sharing on GitHub

A **remote** is a copy of your repository somewhere else, usually GitHub. `push` sends your commits up, and `pull` brings others down.

#### Make a repo on GitHub
On GitHub, click **New repository**. Give it a name. Choose **Public** (everyone can see it) or **Private** (only you and people you invite). If you already have a local project, leave "Add a README" **off**.

#### Connect and push
GitHub shows commands like these. Use your own address:

```bash
git remote add origin https://github.com/YOUR-NAME/my-first-repo.git
git branch -M main
git push -u origin main
```
- `origin` is the usual name for the main remote.
- `-u` remembers it, so later you can just type `git push`.

#### Signing in
The first time, a window asks you to sign in to GitHub in your browser. Never type your password into any program you don't trust, and use two-factor authentication on your account. Git for Windows stores the sign-in for you.

#### Day to day
```bash
git pull      # download others' work and merge it
git push      # upload your commits
git status    # are we ahead or behind the remote?
```
Pull before you start working, and push when you finish.

#### Clone
To get someone else's repo (or yours onto another computer):

```bash
git clone https://github.com/YOUR-NAME/my-first-repo.git
cd my-first-repo
```
This downloads everything, including the history, and sets up the remote for you.

#### Public means public
Everything in a public repo is visible forever, including old commits. Check before you push that there are no passwords, keys, or personal details in any file.

## Watch out
- Adding a README on GitHub and a local commit, so the two histories clash when you push.
- Pushing secrets to a public repo.
- Forgetting to pull before working, and then getting conflicts.
- Using a password where GitHub wants a browser sign-in or a token.

## Try these

1. (easy) Make a repository on GitHub and push your local project to it.
2. (easy) Look at your commits on the GitHub page.
3. (medium) Change a file, commit, and push again.
4. (medium) Edit a file on GitHub's website, then `git pull` the change down.
5. (medium) Clone your repository into a new folder.
6. (hard) Make the repository private, then public again, and write down what changes for visitors.
7. (hard) Run `git status` after a commit and read what it says about the remote.
8. (hard) Check your project for secrets before you push, and list what you looked for.

## Check yourself

1. What does `git push` do?
2. What does `git clone` do?
3. What does `origin` mean?
4. Is a public repo's history visible?

<details><summary>Answers</summary>

1. Sends your commits to the remote.
2. Downloads a copy of a repository with its history.
3. The usual name of the main remote.
4. Yes, all of it, including old commits.

</details>

---
Previous: [Branches](06-branches.md) | [Back to the course](README.md) | Next: [Pull requests](08-pull-requests.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
