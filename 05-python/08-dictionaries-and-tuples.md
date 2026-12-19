# Lesson 8: Dictionaries and tuples

A **dictionary** stores pairs. You look things up by a **key** instead of a position.

```python
player = {"name": "Sam", "health": 100}
print(player["name"])
player["health"] -= 20
player["coins"] = 5
print(player)
```
Keys are usually text or numbers. Asking for a key that isn't there gives a `KeyError`, so use `get`:

```python
print(player.get("level", 1))
print("coins" in player)
del player["coins"]
```

#### Looping
```python
scores = {"Sam": 8, "Ria": 10, "Leo": 7}
for name in scores:
    print(name, scores[name])

for name, score in scores.items():
    print(f"{name} scored {score}")

print(list(scores.keys()))
print(sum(scores.values()))
```

#### Counting with a dictionary
```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

#### Dictionaries of lists, lists of dictionaries
```python
students = [
    {"name": "Sam", "age": 12},
    {"name": "Ria", "age": 13},
]
for s in students:
    print(s["name"], s["age"])
```

#### Tuples and sets
A **tuple** is a list you can't change: `point = (3, 4)`. A **set** holds each value once and has no order: `{1, 2, 2, 3}` becomes `{1, 2, 3}`.

```python
point = (3, 4)
x, y = point
print(x, y)

unique = set([3, 1, 3, 2, 1])
print(unique)
```

## Watch out
- Using a key that isn't in the dictionary. Use `.get(key)` or check `key in d`.
- Relying on position to find things in a dictionary. Use keys.
- Writing `{}` and expecting a set. It makes an empty dictionary; use `set()`.
- Trying to change a tuple. They can't be changed.

## Try these

1. (easy) Make a dictionary for yourself with a name and age, and print each value.
2. (easy) Add a `level` key and change the age.
3. (medium) Make a phrase book of five words and their meanings. Ask for a word and print its meaning, or "Not found".
4. (medium) Given scores for three people, print the name of the highest scorer.
5. (medium) Count how many times each word appears in a sentence.
6. (hard) Make a list of three student dictionaries and print the average age.
7. (hard) Use a set to print the unique letters in a word, in alphabetical order.
8. (hard) Invert a dictionary: given `{"a": 1, "b": 2}`, make `{1: "a", 2: "b"}`.

## Check yourself

1. What is the difference between a list and a dictionary?
2. How do you avoid a `KeyError`?
3. What does a set do with duplicates?
4. Can you change a tuple?

<details><summary>Answers</summary>

1. A list is found by position; a dictionary is found by key.
2. Use `.get(key)` or check `key in dictionary`.
3. Keeps each value only once.
4. No.

</details>

---
Previous: [Functions](07-functions.md) | [Back to the course](README.md) | Next: [Working with text](09-working-with-text.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
