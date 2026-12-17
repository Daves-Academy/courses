# Lesson 6: Trusting input

Anything a user types is **untrusted input**. It could be empty, huge, in another language, or written to cause harm.

```python
def clean_name(text):
    name = (text or "").strip()
    if not name:
        raise ValueError("Please type a name.")
    if len(name) > 40:
        raise ValueError("That name is too long.")
    return name

for test in ["Sam", "   ", "x" * 100, "Zoë 😀"]:
    try:
        print(clean_name(test))
    except ValueError as error:
        print("Rejected:", error)
```
Check length, check it isn't empty, and decide what is allowed. Test with strange input: emoji, right-to-left text and very long text.

## Your tasks
- **Start here:** run it and read the results.
- **Build it:** also refuse names with `<` or `>` in them.
- **Challenge:** add a check for a number between 1 and 120 for an age.

Next: [SQL injection](07-sql-injection.md)
