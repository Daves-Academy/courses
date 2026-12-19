# Lesson 2: Variables and input

A **variable** is a name for a value, like a labelled box. You create one with `=`, which means "store this".

```python
name = "Sam"
age = 12
print(name)
print(age)
```
The value can change later:

```python
score = 0
score = score + 10
print(score)
```
Python works out the right side first (`0 + 10`), then stores the result in `score`.

#### Naming
Names use letters, numbers and `_`. They can't start with a number or contain spaces. Python is case-sensitive, so `Score` and `score` are different. Use clear lowercase names with underscores: `player_name`, not `x` or `PlayerName`.

#### input
`input` shows a question, waits, and gives back what was typed.

```python
name = input("What is your name? ")
print("Nice to meet you,", name)
```

#### f-strings
An **f-string** puts values inside text. Put `f` before the quote and write the variable in `{ }`.

```python
name = "Sam"
colour = "green"
print(f"Hi {name}, {colour} is a great colour.")
print(f"{name} will be {12 + 1} next year.")
```

#### input is always text
Even if the user types `12`, Python gives you the text `"12"`. You can't do maths with it until you convert it. Lesson 3 shows how.

#### Tidying text
Strings have **methods**, which are built-in actions. They don't change the original, they return a new string.

```python
text = "  sam smith  "
print(text.strip())
print(text.strip().title())
print(text.upper())
print(len("hello"))
```

## Watch out
- Writing `5 = x`. The name goes on the left: `x = 5`.
- Forgetting the quotes round text: `name = Sam` makes Python look for a variable called Sam.
- Using a name with a space, like `my name`. Use `my_name`.
- Expecting `text.strip()` to change `text`. It gives back a new value, so store it: `text = text.strip()`.

## Try these

1. (easy) Make variables for your name and age, then print them.
2. (easy) Ask the user their name and greet them using an f-string.
3. (medium) Ask for an animal and a food. Print a silly sentence that uses both.
4. (medium) Ask for a name, then print it three ways: as typed, in capitals and with `len` to show how many characters it has.
5. (medium) Use `strip` and `title` so that typing `  mARy  ` shows `Mary`.
6. (hard) Make a variable called `lives` set to 3. Reduce it by one, three times in separate lines, printing it after each.
7. (hard) Print a "name tag": the name inside a box made of `-` and `|`, using `len` and `"-" * number` so the box fits any name.
8. (hard) Swap two variables `a` and `b` so `a` holds b's value and the reverse. Try it using a third variable.

## Check yourself

1. What does `x = 5` do?
2. What type of value does `input` return?
3. Why does `name = Sam` cause an error?
4. Does `"hi".upper()` change the original?

<details><summary>Answers</summary>

1. Stores the value 5 in a variable called x.
2. Text (a string).
3. Without quotes, Python thinks Sam is a variable name.
4. No, it gives back a new string.

</details>

---
Previous: [Hello, Python](01-hello-python.md) | [Back to the course](README.md) | Next: [Numbers and maths](03-numbers-and-maths.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
