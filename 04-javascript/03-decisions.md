# Lesson 3: Decisions

```js
const score = 72;
if (score >= 90) {
  console.log("Amazing");
} else if (score >= 50) {
  console.log("Passed");
} else {
  console.log("Try again");
}
```
JavaScript checks from the top and runs the first block whose test is true.

#### Comparing
Use `===` (strictly equal) and `!==`. Avoid `==`, which changes types first and surprises you:

```js
console.log(5 == "5");   // true  (surprising)
console.log(5 === "5");  // false (what you meant)
```

#### Combining tests
```js
const age = 14;
const hasTicket = true;
if (age >= 12 && hasTicket) console.log("Come in");
if (age < 5 || age > 65) console.log("Free");
if (!hasTicket) console.log("Buy a ticket");
```

#### Truthy and falsy
These count as false: `false`, `0`, `""`, `null`, `undefined` and `NaN`. Everything else counts as true.

```js
const name = "";
if (!name) console.log("Please type a name");
const shown = name || "Guest";
console.log(shown);
```

#### The conditional operator
```js
const age2 = 20;
console.log(age2 >= 18 ? "adult" : "child");
```

#### switch
```js
const day = "sat";
switch (day) {
  case "sat":
  case "sun":
    console.log("Weekend");
    break;
  default:
    console.log("Weekday");
}
```
Without `break`, the code falls through into the next case.

## Watch out
- Using `=` instead of `===` inside an `if`.
- Comparing numbers typed in a form (which are strings) to a number.
- Forgetting `break` in a `switch`.
- Writing `if (x === 1 || 2)`. It means "x is 1, or 2 (which is always truthy)".

## Try these

1. (easy) Change `score` to trigger each message.
2. (easy) Say whether a number is positive, negative or zero.
3. (medium) Say whether a number is odd or even.
4. (medium) Turn a mark out of 100 into a grade A, B, C or F.
5. (hard) Test whether a year is a leap year.
6. (hard) Use `switch` to turn a number 1 to 7 into a day name, with a default for anything else.

## Check yourself

1. What is the difference between `==` and `===`?
2. Is `""` truthy or falsy?
3. What does `||` do in `name || "Guest"`?
4. What happens if you forget `break` in a `switch`?

<details><summary>Answers</summary>

1. `===` compares without changing types; `==` converts first.
2. Falsy.
3. Uses `"Guest"` if `name` is falsy.
4. Execution falls into the next case.

</details>

---
Previous: [Values and variables](02-values-and-variables.md) | [Back to the course](README.md) | Next: [Loops](04-loops.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
