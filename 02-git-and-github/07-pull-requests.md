# Lesson 7: Pull requests

A **pull request** (PR) asks for your branch to be merged. Others can read your changes and comment first.

```bash
git switch -c fix-typo
git add .
git commit -m "Fix typo"
git push -u origin fix-typo
```
Then open the repository on GitHub, click **Compare and pull request**, describe what you changed, and create it.

## Your tasks
- **Start here:** open a pull request from a branch.
- **Build it:** ask a friend to read it and leave one comment.
- **Challenge:** merge it on GitHub, then run `git pull` on `main`.

Next: [Merge conflicts](08-merge-conflicts.md)
