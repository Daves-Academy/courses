# Lesson 11: Working with other people

#### Issues
An **issue** is a note about a bug, idea or task. Use a clear title and say what happens, what you expected, and how to repeat it. In a commit or PR, write `fixes #12` to close issue 12 automatically when merged.

#### Contributing to someone else's project
You can't push straight to a project you don't own. Instead you **fork** it, which makes your own copy on GitHub.

1. Click **Fork** on their repository.
2. Clone **your fork**:

```bash
git clone https://github.com/YOUR-NAME/their-project.git
cd their-project
git remote add upstream https://github.com/THEIR-NAME/their-project.git
```
3. Make a branch, change things, commit and push to your fork.
4. Open a pull request from your fork to their repository.

#### Keeping a fork up to date
```bash
git fetch upstream
git switch main
git merge upstream/main
git push
```

#### Read the rules first
Look for `README.md`, `CONTRIBUTING.md` and a code of conduct. Projects say how they want help. Start small, with a typo or documentation fix.

#### Working in a team
- Agree on how you'll use branches.
- Pull often.
- Review each other's work.
- Write down decisions in issues.
- Be patient. People are busy and learning too.

#### Projects and labels
GitHub **Projects** give a board of cards (To do, Doing, Done). **Labels** mark issues as `bug` or `good first issue`.

## Watch out
- Opening a pull request without reading the contributing rules.
- Pushing to the wrong remote.
- Writing issues like "doesn't work" with no detail.
- Expecting an instant reply.

## Try these

1. (easy) Open an issue on your own repo with a clear title and steps.
2. (easy) Use `fixes #1` in a pull request and see the issue close on merge.
3. (medium) Fork a repo (a friend's or a practice one) and clone your fork.
4. (medium) Add an `upstream` remote and fetch from it.
5. (medium) Make a change on a branch in your fork and open a pull request to the original.
6. (hard) Write a `CONTRIBUTING.md` for one of your own repos.
7. (hard) Set up a Projects board with three columns for a school project.
8. (hard) Write a bug report for a made-up bug that someone else could follow.

## Check yourself

1. What is a fork?
2. What does `fixes #12` do in a pull request?
3. Why add an `upstream` remote?
4. What should you read before contributing?

<details><summary>Answers</summary>

1. Your own copy of someone else's repository on GitHub.
2. Closes issue 12 when the PR is merged.
3. To pull in updates from the original repository.
4. The README and contributing rules.

</details>

---
Previous: [Keeping secrets and clutter out](10-keeping-secrets-and-clutter-out.md) | [Back to the course](README.md) | Next: [Final project](12-final-project.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
