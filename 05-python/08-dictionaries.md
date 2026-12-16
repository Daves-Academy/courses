# Lesson 8: Dictionaries

A **dictionary** stores pairs of a key and a value, so you can look things up by name.

```python
player = {"name": "Sam", "health": 100}
player["health"] -= 20
player["coins"] = 5
for key, value in player.items():
    print(key, value)
```

## Your tasks
- **Start here:** add a `level`.
- **Build it:** make a phrase book of five words and their meanings, then look one up.
- **Challenge:** count how many times each letter appears in `banana`.

Next: [Fixing errors](09-errors.md)
