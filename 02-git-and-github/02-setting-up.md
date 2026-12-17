# Lesson 2: Setting up

Git puts a name and email on every commit. On a public project, anyone can read them. GitHub gives you a private **no-reply** email for this. Find it at github.com/settings/emails.

```bash
git config --global user.name "Your Name"
git config --global user.email "12345+yourname@users.noreply.github.com"
git config --global init.defaultBranch main
git config --global --list
```
Replace the name and email with your own.

## Your tasks
- **Start here:** set your name and check the list.
- **Build it:** turn on "Keep my email addresses private" on GitHub.
- **Challenge:** find out where Git stores this setting file.

Next: [Your first commit](03-your-first-commit.md)
