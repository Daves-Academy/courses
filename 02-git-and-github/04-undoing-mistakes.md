# Lesson 4: Undoing mistakes

Git lets you go back. Save your work in a commit before you try anything risky.

```bash
git restore hello.txt
git restore --staged hello.txt
git revert HEAD
```
- `git restore file` throws away changes you haven't committed. This can't be undone.
- `git restore --staged file` takes a file back out of the `add` step.
- `git revert HEAD` makes a new commit that cancels the last one, so nothing is lost.

## Your tasks
- **Start here:** change `hello.txt`, then use `git restore` to get the old version back.
- **Build it:** make a commit by mistake and cancel it with `git revert`.
- **Challenge:** find out how `git revert` differs from `git reset`, and why `reset` is riskier.

Next: [Branches](05-branches.md)
