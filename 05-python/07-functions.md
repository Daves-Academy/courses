# Lesson 7: Functions

## What you'll learn
- Define and call your own functions.
- Use parameters, return values and default values.
- Understand local variables.
- Write functions that do one job well.

## Learn

A **function** is a named set of instructions you can use again and again. You've already used some, such as `print` and `len`.

#### Defining and calling
```python
def say_hello():
    print("Hello!")

say_hello()
say_hello()
```
`def` defines it. Nothing runs until you **call** it with brackets.

#### Parameters
A **parameter** is an input the function receives.

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Sam")
greet("Ria")
```

#### Returning a value
`return` sends a result back so you can store or use it. A function with no `return` gives back `None`.

```python
def area(width, height):
    return width * height

room = area(4, 3)
print(room)
print(area(2, 5) + 1)
```
`print` shows something; `return` hands a value back. Most useful functions return.

#### Default values and names
```python
def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 10))
print(power(exponent=3, base=2))
```

#### Local variables
A variable made inside a function exists only inside it.

```python
def make_total(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(make_total([1, 2, 3]))
# print(total)  # this would fail: total is local
```

#### Why use them
- You write the code once and reuse it.
- Each function has one job and a clear name.
- You can test each one on its own.

A good name says what it does: `calculate_tax`, not `func1`. Add a short description called a **docstring**:

```python
def is_even(number):
    """Return True if the number is even."""
    return number % 2 == 0
```

## Common mistakes
- Forgetting the brackets when calling: `say_hello` does nothing, `say_hello()` runs it.
- Using `print` where you meant `return`, then getting `None` when you try to use the result.
- Expecting a variable made inside a function to exist outside it.
- Putting code after `return`. It never runs.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Write `say_hello()` and call it three times.
2. [S] Write `greet(name)` and greet two different people.
3. [B] Write `double(number)` that returns twice the number.
4. [B] Write `is_even(number)` that returns `True` or `False`.
5. [B] Write `average(a, b, c)` and use it on three numbers.
6. [C] Write `bigger(a, b)` that returns the larger number without using `max`.
7. [C] Write `count_vowels(text)` that returns how many vowels the text has.
8. [C] Write `is_prime(n)` and use it to print all prime numbers up to 50.

## Quick check
1. What does `return` do?
2. What does a function without `return` give back?
3. What is a parameter?
4. Can code outside a function use a variable made inside it?

<details><summary>Answers</summary>

1. Sends a value back to the code that called the function.
2. `None`
3. An input a function receives.
4. No, it is local to the function.

</details>

Next: [Dictionaries and tuples](08-dictionaries-and-tuples.md)
