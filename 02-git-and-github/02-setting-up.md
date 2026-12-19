# Lesson 2: Setting up

Every commit has a name and email on it. On a public project, anyone can read them, so don't use your real email address. GitHub gives you a private **no-reply** address for this. Find it at github.com/settings/emails and tick **Keep my email addresses private**. It looks like `12345+yourname@users.noreply.github.com`.

```bash
git config --global user.name "Your Name"
git config --global user.email "12345+yourname@users.noreply.github.com"
git config --global init.defaultBranch main
git config --global --list
```
Replace the name and email with your own. Use a name you're happy for the world to see, which could be a nickname.

#### What `--global` means
It saves the setting for your whole computer. Without it, a setting applies to one repository only (`git config user.name "Other"` inside a repo).

#### A better terminal prompt and editor
Git sometimes opens a text editor, for example for long commit messages. If you get stuck in a strange editor, set one you know:

```bash
git config --global core.editor "code --wait"
```
That one uses VS Code, if you have it.

#### Check everything
`git config --global --list` shows what you've set. If a name or email is wrong, run the command again with the right one.

#### A word on safety
Whatever you put in a commit can be read by everyone if the repo is public, including the name and email. It can't easily be removed later.

## Watch out
- Using your real email on public commits.
- Typos in the email, so commits aren't linked to your GitHub account.
- Forgetting quote marks around a name with spaces.
- Setting config inside a repository when you meant `--global`.

## Try these

1. (easy) Set your name, email and default branch.
2. (easy) Run `git config --global --list` and check each value.
3. (medium) Turn on "Keep my email addresses private" on GitHub and copy your no-reply address.
4. (medium) Change your name to a nickname and check it changed.
5. (medium) Find where Git stores the global settings file (hint: `git config --global --edit` opens it).
6. (hard) Set a different email for just one repository, without `--global`.
7. (hard) Explain why a commit email matters on a public project.
8. (hard) Find the setting that makes Git use a different editor.

## Check yourself

1. Why use the GitHub no-reply email?
2. What does `--global` do?
3. How do you check your settings?
4. Can you easily remove an email from old public commits?

<details><summary>Answers</summary>

1. So your real email isn't published in public commits.
2. Applies the setting to all repositories on your computer.
3. `git config --global --list`
4. No, it's very hard.

</details>

---
Previous: [What Git is](01-what-git-is.md) | [Back to the course](README.md) | Next: [Your first commit](03-your-first-commit.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
