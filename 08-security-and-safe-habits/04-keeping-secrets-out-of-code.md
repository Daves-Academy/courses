# Lesson 4: Keeping secrets out of code

A **secret** is a password, key or token. If it's in your code and you share the code, it's no longer secret. Bots scan public repositories for them within minutes.

```python
import os

api_key = os.environ.get("MY_API_KEY")
if not api_key:
    raise SystemExit("Set the MY_API_KEY environment variable first.")
print("Key loaded, length", len(api_key))
```
Keep secrets in **environment variables** or in a `.env` file that your `.gitignore` lists. If you ever publish one by mistake, change it straight away. Deleting the file isn't enough.

## Your tasks
- **Start here:** run it before and after setting the variable (in PowerShell: `$env:MY_API_KEY="test"`).
- **Build it:** add `.env` to a `.gitignore`.
- **Challenge:** find out what GitHub's **push protection** does.

Next: [Storing passwords](05-storing-passwords.md)
