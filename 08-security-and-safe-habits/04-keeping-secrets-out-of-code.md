# Lesson 4: Keeping secrets out of code

A **secret** is a password, an API key or a token that gives access to something. If a secret is in your code and the code is shared, it's no longer secret. Bots scan GitHub for leaked keys continuously, and they find them within minutes. They then run up bills on your account or steal data.

#### Environment variables
Keep secrets outside the code and read them when the program runs:

```python
import os

api_key = os.environ.get("MY_API_KEY")
if not api_key:
    raise SystemExit("Set the MY_API_KEY environment variable first.")
print("Key loaded, length", len(api_key))
```
Set it in PowerShell with `$env:MY_API_KEY = "test"`, then run the program. Never print the real key.

#### A .env file
Many projects keep secrets in a file called `.env`:

```text
MY_API_KEY=abc123
```
Then add `.env` to `.gitignore` so Git never uploads it. Put a **fake** example in `.env.example` that you do commit, so others know what to fill in.

#### Not in browsers either
Anything in code that runs in a browser (JavaScript on a web page) can be read by every visitor. A secret key must stay on a **server**. The page asks your server, and your server uses the key.

#### Limit the damage
- Give each key the **smallest permissions** it needs.
- Set **spending limits** and alerts on paid services.
- Use a **different key** for testing and for the real thing.
- Rotate (replace) keys now and then.

#### If you leak one
1. **Revoke and replace the key immediately.** That is the real fix.
2. Check the account for anything you don't recognise.
3. Only then think about cleaning the Git history (deleting the file in a new commit does not remove it from history).

#### GitHub help
GitHub's **secret scanning** and **push protection** can warn you or block a push that contains a known key format. Turn them on for your repositories.

## Watch out
- Putting a key in the code "just for now".
- Committing `.env` because `.gitignore` was added too late.
- Thinking a private repo makes a secret safe forever. It can become public or be shared.
- Putting a secret into front-end JavaScript.

## Try these

1. (easy) Run the example with and without the variable set.
2. (easy) Make a `.gitignore` that lists `.env`.
3. (medium) Create a `.env` and a `.env.example` and check `git status` shows only the example.
4. (medium) Write a function that reads a setting from the environment and refuses to run if it's missing.
5. (medium) List which of these are secrets: a username, an API key, a game's public server address, a Discord bot token.
6. (hard) Explain why a secret in browser JavaScript isn't secret.
7. (hard) Write the order of steps you'd follow after leaking a key, and say why revoking comes first.
8. (hard) Find out what push protection is and turn it on for a repository of yours.

## Check yourself

1. Where should secrets live?
2. Does deleting a file in a new commit remove a leaked secret?
3. What is the first thing to do after leaking a key?
4. Can a secret safely be in browser JavaScript?

<details><summary>Answers</summary>

1. In environment variables or a git-ignored `.env`, never in the code.
2. No, it stays in the history.
3. Revoke and replace it.
4. No, every visitor can read it.

</details>

---
Previous: [Spotting scams and phishing](03-spotting-scams-and-phishing.md) | [Back to the course](README.md) | Next: [Storing passwords properly](05-storing-passwords-properly.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
