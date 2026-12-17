# Lesson 3: Numbers and maths

## What you'll learn
- Use integers and floats.
- Use `+ - * / // % **`.
- Convert text to numbers with `int` and `float`.
- Round numbers and format them neatly.

## Learn

Python has two main kinds of number. An **integer** (`int`) is a whole number like `7` or `-3`. A **float** is a number with a point, like `3.14`.

#### The operators
```python
print(7 + 2)    # 9
print(7 - 2)    # 5
print(7 * 2)    # 14
print(7 / 2)    # 3.5  (always a float)
print(7 // 2)   # 3    (divide and drop the remainder)
print(7 % 2)    # 1    (the remainder)
print(7 ** 2)   # 49   (to the power of)
```
`%` is called **modulo**. It's useful for checking odd or even and for wrapping around, such as the hours on a clock.

#### Order of operations
Multiplication and division happen before addition and subtraction. Use brackets to be clear:

```python
print(2 + 3 * 4)     # 14
print((2 + 3) * 4)   # 20
```

#### Converting text to numbers
`input` gives text, so convert it first.

```python
text = input("How many coins? ")
coins = int(text)
print(coins + 1)
```
Or do both in one line: `coins = int(input("How many coins? "))`. Use `float` for numbers with a point. If the user types something that isn't a number, you get a `ValueError`. Lesson 9 shows how to handle that.

#### Tidying a float
```python
price = 3.14159
print(round(price, 2))
print(f"{price:.2f}")
print(0.1 + 0.2)
```
The last line shows `0.30000000000000004`. Computers store floats in a way that is slightly off. Round them when you show them.

#### Shortcuts
`score += 5` means `score = score + 5`. There are `-=`, `*=` and `/=` too.

## Common mistakes
- Doing maths on text from `input`. `"5" + "5"` is `"55"`, not `10`.
- Expecting `/` to give a whole number. It always gives a float; use `//` for a whole number.
- Forgetting brackets, so `2 + 3 * 4` gives 14 when you meant 20.
- Trusting float answers like `0.1 + 0.2` to be exact.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Run each operator example and check the results match the comments.
2. [S] Ask for two whole numbers and print their total.
3. [B] Ask for a price and a quantity, and print the total cost with two decimal places.
4. [B] Turn 200 seconds into whole minutes and leftover seconds using `//` and `%`.
5. [B] Ask for a temperature in Celsius and print it in Fahrenheit (multiply by 9, divide by 5, add 32).
6. [C] Ask for a number of days and print how many whole weeks and spare days that is.
7. [C] Find the average of three numbers typed in, rounded to one decimal place.
8. [C] A bill is split between some friends. Ask for the total and the number of people, then print what each pays, rounded up to the next whole number (look up `math.ceil`).

## Quick check
1. What is `7 // 2`?
2. What is `7 % 2`?
3. What is `"5" + "5"`?
4. How do you turn the text `"12"` into a number?

<details><summary>Answers</summary>

1. 3
2. 1
3. `"55"` (it joins text).
4. `int("12")`

</details>

Next: [Making decisions](04-making-decisions.md)
