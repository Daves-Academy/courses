# Lesson 14: Debugging and testing

## What you'll learn
- Find bugs methodically.
- Use `print` and the debugger.
- Write simple tests with `assert`.
- Write code others can read.

## Learn

A **bug** is a mistake in code. Finding it is a skill you can learn.

#### A method for finding bugs
1. **Reproduce it.** Make it happen on purpose, the same way each time.
2. **Read the error.** The last line and the line number tell you most of it.
3. **Narrow it down.** Print values, or comment out code, until you find the first place things go wrong.
4. **Form a guess**, change one thing, and run it again.
5. **Explain it out loud.** Describing the problem to someone (or a rubber duck) often shows the answer.

#### Print debugging
```python
def total(prices):
    result = 0
    for i in range(len(prices)):
        print("i =", i, "price =", prices[i], "result =", result)
        result += prices[i]
    return result

print(total([5, 10, 15]))
```
Remove the debug prints once it works.

#### Testing with assert
`assert` stops the program with an error if something isn't true. Write tests for your functions:

```python
def is_even(n):
    return n % 2 == 0

assert is_even(4) is True
assert is_even(7) is False
assert is_even(0) is True
print("All tests passed")
```
Test normal cases, then the awkward ones: zero, negative numbers, empty text, very large values.

#### The debugger
IDLE has one: **Debug**, then **Debugger**. It lets you step through code one line at a time and watch the variables.

#### Readable code
- Use clear names, and small functions that do one job.
- Add a comment when the reason isn't obvious.
- Keep lines short and use blank lines between ideas.

## Common mistakes
- Changing several things at once, so you don't know which fixed it.
- Guessing instead of looking at the real values.
- Testing only the easy case.
- Leaving debug `print` lines in finished code.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Add a debug `print` to a loop of your own and read what it shows.
2. [S] Write three `assert` lines to test `double(n)`.
3. [B] Write tests for `is_prime(n)`: cases `0`, `1`, `2`, `9` and `13`.
4. [B] Here is a bug: `for i in range(1, len(items)): print(items[i])` should print every item. Find and fix it.
5. [B] Write a function `clamp(n, low, high)` and test it with five cases.
6. [C] Write `reverse_words(sentence)` and test it with an empty string, one word and extra spaces.
7. [C] Write tests that would have caught the leap-year mistake of thinking "divisible by 4" is enough.
8. [C] Take any program you wrote earlier, add three `assert` tests and fix anything they find.

## Quick check
1. What is the first step of debugging?
2. What does `assert` do when the test is false?
3. Why test awkward cases?
4. Why change one thing at a time?

<details><summary>Answers</summary>

1. Reproduce the bug reliably.
2. Stops the program with an error.
3. Bugs hide at the edges, like zero, empty text and big values.
4. So you know which change fixed or broke it.

</details>

Next: [Final project](15-final-project.md)
