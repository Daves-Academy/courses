# Lesson 4: Making decisions

## What you'll learn
- Use `if`, `elif` and `else`.
- Compare values with `==`, `!=`, `<`, `>`, `<=` and `>=`.
- Combine tests with `and`, `or` and `not`.
- Understand indentation.

## Learn

A program becomes useful when it can choose what to do. `if` runs some code only when a test is true.

```python
score = 72
if score >= 90:
    print("Amazing")
elif score >= 50:
    print("Passed")
else:
    print("Try again")
```
Python checks from the top and stops at the first true test. `elif` means "else if", and `else` catches everything left.

#### Indentation
The indented lines (four spaces) belong to the line above them. This is how Python knows where the `if` ends. Be consistent, and don't mix tabs and spaces.

#### Comparisons
| Test | Meaning |
|---|---|
| `a == b` | equal |
| `a != b` | not equal |
| `a < b`, `a > b` | less, greater |
| `a <= b`, `a >= b` | at most, at least |

One `=` stores a value. Two `==` compare. Mixing them up is the most common beginner mistake.

#### True and False
A test gives a **boolean**: `True` or `False`.

```python
print(5 > 3)
print("a" == "b")
```

#### and, or, not
```python
age = 14
has_ticket = True
if age >= 12 and has_ticket:
    print("Come in")
if age < 5 or age > 65:
    print("Free entry")
if not has_ticket:
    print("Buy a ticket")
```

#### Nesting and chained tests
```python
number = 7
if 1 <= number <= 10:
    print("Between 1 and 10")
```

#### Comparing text
Text comparison cares about capitals. Make text the same case first:

```python
answer = "Paris"
if answer.lower() == "paris":
    print("Correct")
```

## Common mistakes
- Writing `if x = 5`. Use `==` to compare.
- Forgetting the colon `:` at the end of the `if`, `elif` or `else` line.
- Inconsistent indentation. Use four spaces for each level.
- Comparing `"5"` (text) with `5` (number). They are never equal; convert first.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Change the `score` in the example to see all three messages.
2. [S] Ask for a number and say whether it is positive, negative or zero.
3. [B] Ask for a secret word. Say "Access granted" or "Wrong word". It should accept any capitals.
4. [B] Ask for an age and print "child" (under 13), "teenager" (13 to 19) or "adult".
5. [B] Say whether a number is odd or even using `%`.
6. [C] Ask for three numbers and print the biggest, without using `max`.
7. [C] A leap year is divisible by 4, but not by 100 unless it is also divisible by 400. Write a program that tests a year.
8. [C] Make a ticket price calculator: under 5 is free, 5 to 15 costs 6, 16 to 64 costs 10, and 65 or over costs 7.

## Quick check
1. What is the difference between `=` and `==`?
2. What does `elif` mean?
3. What is `not True`?
4. What do the indented lines after an `if` do?

<details><summary>Answers</summary>

1. `=` stores a value; `==` compares two values.
2. Else if: another test, tried only if earlier ones failed.
3. `False`
4. They run only when the test is true.

</details>

Next: [Loops](05-loops.md)
