# Lesson 12: Debugging and testing

A **bug** is a mistake in code. Finding bugs is a skill.

#### A method
1. **Reproduce** the bug the same way each time.
2. **Read** the console error: the message and the line.
3. **Narrow** it down by logging values, or by commenting out parts.
4. **Guess**, change one thing, and run again.
5. **Explain** the problem out loud.

#### Logging
```js
function total(prices) {
  let sum = 0;
  for (let i = 0; i <= prices.length; i++) {
    console.log("i", i, "price", prices[i], "sum", sum);
    sum += prices[i];
  }
  return sum;
}
console.log(total([5, 10, 15]));
```
This prints `NaN`. The log shows `price undefined` on the last round, so the loop went one step too far. The fix is `i < prices.length`.

#### Other console tools
```js
console.table([{ a: 1 }, { a: 2 }]);
console.error("Something is wrong");
console.warn("Be careful");
```

#### Breakpoints
Open the **Sources** (or **Debugger**) tab, click a line number to set a **breakpoint**, and reload. The code stops on that line, and you can step through it one line at a time while watching the variables.

#### Simple tests
```js
function isEven(n) {
  return n % 2 === 0;
}
console.assert(isEven(4) === true, "4 should be even");
console.assert(isEven(7) === false, "7 should be odd");
console.assert(isEven(0) === true, "0 should be even");
console.log("tests done");
```
`console.assert` writes an error only when the test is false. Test the awkward cases: zero, negative numbers, empty text and big values.

#### Readable code
Use clear names, small functions, and comments that explain why.

## Watch out
- Changing several things at once.
- Guessing instead of looking at the real values.
- Only testing the easy case.
- Leaving debug logs in finished code.

## Try these

1. (easy) Run the `total` example and read the logs.
2. (easy) Fix the loop bug.
3. (medium) Write three `console.assert` tests for `double(n)`.
4. (medium) Set a breakpoint in the browser and step through a loop.
5. (medium) Use `console.table` to show an array of objects.
6. (hard) Write tests for `clamp(n, low, high)` including both edges.
7. (hard) Write a function with a deliberate bug and swap it with a friend to find.
8. (hard) Write tests that would have caught thinking "divisible by 4" means a leap year.

## Check yourself

1. What is the first step of debugging?
2. What does `console.assert` do when the test is false?
3. What is a breakpoint?
4. Why test awkward cases?

<details><summary>Answers</summary>

1. Reproduce the bug reliably.
2. Writes an error message to the console.
3. A line where the code pauses so you can inspect it.
4. Bugs hide at the edges: zero, empty and large values.

</details>

---
Previous: [Fetching data](11-fetching-data.md) | [Back to the course](README.md) | Next: [Final project](13-final-project.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
