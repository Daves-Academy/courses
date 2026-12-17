# Lesson 5: Branches

A **branch** is a separate line of work. You can try an idea without touching `main`.

```bash
git switch -c add-colours
echo "red" > colours.txt
git add colours.txt
git commit -m "Add colours"
git switch main
git merge add-colours
git branch -d add-colours
```

## Your tasks
- **Start here:** make a branch, commit a file on it, then merge it.
- **Build it:** make two branches and merge them both.
- **Challenge:** after switching back to `main`, check that the new file is missing until you merge.

Next: [Putting it on GitHub](06-putting-it-on-github.md)
