# Lesson 8: Pull requests

A **pull request** (PR) asks for your branch to be merged into `main`. It shows exactly what changed, lets others comment, and is where checks run. Even on your own projects it's a good habit.

#### Make one
```bash
git switch -c fix-typo
# edit a file
git add .
git commit -m "fix typo in the intro"
git push -u origin fix-typo
```
On GitHub you'll see a yellow banner: **Compare & pull request**. Click it, write a title and a short description (what you changed and why), then **Create pull request**.

#### What to write
- Title: what it does, such as "Fix the typo in the intro".
- Description: why, and how to check it works.
- Keep it small. A PR that changes ten things is hard to review.

#### Review
Others can read the **Files changed** tab, comment on lines, and **Approve** or **Request changes**.

When giving feedback:
- Be kind and specific. Say what's good too.
- Ask questions rather than giving orders.
- Comment on the code, never the person.

#### Merging
Click **Merge pull request**. GitHub offers a few kinds:

| Kind | What it does |
|---|---|
| Merge commit | keeps all commits and adds a merge commit |
| Squash and merge | squashes all the PR's commits into one |
| Rebase and merge | replays the commits onto `main` |

Squash is a good default for small changes. Afterwards click **Delete branch**, and update your own computer:

```bash
git switch main
git pull
git branch -d fix-typo
```

#### Closing a PR without merging
If the idea isn't needed, just close it. Nothing is lost.

## Watch out
- Making huge pull requests that nobody can review.
- Writing "fixed stuff" as the description.
- Forgetting to pull `main` afterwards, so your computer is out of date.
- Being harsh in review comments.

## Try these

1. (easy) Make a branch, push it and open a pull request.
2. (easy) Merge it on GitHub, then run `git pull` on `main`.
3. (medium) Write a good title and description for a small change.
4. (medium) Ask a friend to leave one comment on your PR, and reply.
5. (medium) Close a pull request without merging it.
6. (hard) Try "Squash and merge" with a branch of three commits and compare the history.
7. (hard) Review someone else's PR with one compliment and one question.
8. (hard) Write a short guide for your team: how big should a PR be?

## Check yourself

1. What is a pull request?
2. Where do you see exactly what changed?
3. What does squash and merge do?
4. What should review feedback be?

<details><summary>Answers</summary>

1. A request to merge a branch, with a place to review the changes.
2. The "Files changed" tab.
3. Combines all the PR's commits into one.
4. Kind, specific, and about the code.

</details>

---
Previous: [Sharing on GitHub](07-sharing-on-github.md) | [Back to the course](README.md) | Next: [Merge conflicts](09-merge-conflicts.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
