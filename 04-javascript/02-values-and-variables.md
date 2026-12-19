# Lesson 2: Values and variables

A **variable** is a named place to keep a value. Use `const` for things that won't be reassigned and `let` for things that will.

```js
const name = "Sam";
let score = 10;
score = score + 5;
console.log(name, score);
```
Trying to change a `const` is an error, which protects you from mistakes. Avoid the old `var`.

#### Types
```js
console.log(typeof 42);        // "number"
console.log(typeof "hi");      // "string"
console.log(typeof true);      // "boolean"
console.log(typeof undefined); // "undefined"
console.log(typeof null);      // "object" (a famous quirk)
```
JavaScript has one number type for whole and decimal numbers.

#### Strings
```js
const first = "Sam";
const last = 'Smith';
console.log(`${first} ${last} is ${10 + 2}`);
console.log(first.length, first.toUpperCase());
console.log("a-b-c".split("-"));
```
Template literals (with back-ticks) let you put values inside `${ }`.

#### Converting types
```js
console.log("5" + 5);        // "55"
console.log("5" * 5);        // 25
console.log(Number("42"));   // 42
console.log(Number("abc"));  // NaN
console.log(String(99));     // "99"
console.log(parseInt("12px")); // 12
```
`NaN` means "not a number". `undefined` means "no value yet", for example a variable with nothing in it.

#### Naming
Use `camelCase` for variables: `playerName`, `highScore`. Names can't start with a number or contain spaces.

## Watch out
- Using `+` with text and numbers and getting joined text instead of a sum.
- Trying to change a `const`.
- Forgetting that `NaN` is not equal to itself. Use `Number.isNaN(x)` to check.
- Using `var` out of habit.

## Try these

1. (easy) Make variables for your name and age and log them in a sentence.
2. (easy) Log the `typeof` of five different values.
3. (medium) Store a price and a quantity and log the total using a template literal.
4. (medium) Convert the string `"42"` to a number, add 8, and log it.
5. (hard) Explain, in a comment, why `"5" + 5` and `"5" * 5` differ.
6. (hard) Write code that turns the text `"  Sam smith  "` into `"SAM SMITH"`.

## Check yourself

1. When should you use `const`?
2. What does `Number("abc")` give?
3. What does `${ }` do in a back-tick string?
4. What does `typeof 42` return?

<details><summary>Answers</summary>

1. For values that won't be reassigned.
2. `NaN`
3. Puts a value or calculation inside the text.
4. `"number"`

</details>

---
Previous: [JavaScript in a page](01-javascript-in-a-page.md) | [Back to the course](README.md) | Next: [Decisions](03-decisions.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
