# Lesson 12: Final project

Put it all together. Take a project you've made (or a new tiny one) and run it properly on GitHub.

#### The plan
1. Make a new repo with a README, a `.gitignore` and a licence.
2. Write three issues: three small things to add.
3. For each issue: make a branch, commit in small steps, open a pull request that says `fixes #n`, review it (ask a friend), then merge.
4. Keep `main` working all the time.
5. Make a tag when you're happy with a version.

#### Tags
A **tag** marks a particular commit, such as a finished version:

```bash
git tag v1.0
git push origin v1.0
```
On GitHub you can turn a tag into a **release** with notes.

#### Checklist
- [ ] README says what it is and how to run it.
- [ ] No passwords, keys or personal details anywhere in history.
- [ ] `.gitignore` is in place.
- [ ] Commit messages are short and clear.
- [ ] Every change went through a pull request.
- [ ] Someone else cloned it and got it running.

#### Show your work
Open `git log --oneline --graph --all` and talk someone through the history. You should be able to say what each branch and commit was for.

## Watch out
- Skipping the issues and pull requests because it's "just me". The habit is the point.
- Merging without testing.
- Forgetting to write the README.
- Cloning your own project and finding it doesn't run because of a missing file.

## Try these

1. (easy) Make the repo with a README, `.gitignore` and licence.
2. (medium) Write three issues and finish one with a branch and a pull request.
3. (hard) Tag a version and ask a friend to clone and run it.

## Check yourself

1. What does a tag do?
2. Why use pull requests on your own project?
3. Why have someone else clone it?
4. What should `main` always be?

<details><summary>Answers</summary>

1. Marks a particular commit, such as a version.
2. To practise the habit and review your changes before merging.
3. To prove it works on a computer that isn't yours.
4. Working.

</details>

---
Previous: [Working with other people](11-working-with-other-people.md) | [Back to the course](README.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
