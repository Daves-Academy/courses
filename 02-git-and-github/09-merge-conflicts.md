# Lesson 9: Merge conflicts

A **conflict** happens when two branches change the same lines. Git can't decide which is right, so it stops and asks you. It's normal, not a disaster.

#### Make one on purpose
```bash
echo "colour: blue" > style.txt
git add style.txt
git commit -m "add style"
git switch -c other
echo "colour: green" > style.txt
git commit -am "green"
git switch main
echo "colour: red" > style.txt
git commit -am "red"
git merge other
```
Git says `CONFLICT` and stops.

#### Read the markers
Open `style.txt`:

```text
<<<<<<< HEAD
colour: red
=======
colour: green
>>>>>>> other
```
Above `=======` is your version (from `main`). Below is the other branch's.

#### Fix it
1. Edit the file so it holds exactly what you want, such as `colour: green`.
2. Delete all three marker lines.
3. Save, then finish the merge:

```bash
git add style.txt
git commit -m "merge other, keep green"
```

#### Giving up
```bash
git merge --abort
```
That puts everything back as it was before the merge.

#### Use your editor
VS Code shows conflicts with buttons: **Accept Current**, **Accept Incoming** and **Accept Both**. Read first, then choose.

#### Avoiding conflicts
- Pull often.
- Keep branches short.
- Talk to people about who is editing which file.
- Keep commits small.

Tests after a merge are important. Git may merge text successfully and still leave code that doesn't work.

## Watch out
- Leaving the `<<<<<<<` markers in the file.
- Picking one side without reading the other.
- Merging and not testing the result.
- Fearing conflicts so much that you avoid merging.

## Try these

1. (easy) Follow the steps above to make a conflict.
2. (easy) Look at the markers and say which is `main`'s version.
3. (medium) Fix the conflict by keeping the green version and finish the merge.
4. (medium) Make the conflict again and use `git merge --abort`.
5. (medium) Make a conflict and fix it by combining both lines.
6. (hard) Make a conflict in a file with ten lines where only one line clashes, and fix just that.
7. (hard) Use VS Code's conflict buttons to resolve one.
8. (hard) Write three habits that reduce conflicts.

## Check yourself

1. Why do conflicts happen?
2. What do the `<<<<<<<` markers mean?
3. What does `git merge --abort` do?
4. Why test after resolving a conflict?

<details><summary>Answers</summary>

1. Two branches changed the same lines.
2. They mark the two competing versions of the lines.
3. Cancels the merge and returns to how things were.
4. The merged code might not work even if Git was happy.

</details>

---
Previous: [Pull requests](08-pull-requests.md) | [Back to the course](README.md) | Next: [Keeping secrets and clutter out](10-keeping-secrets-and-clutter-out.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
