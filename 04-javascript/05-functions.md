# Lesson 5: Functions

```js
function greet(name) {
  return `Hello, ${name}!`;
}
console.log(greet("Sam"));
```
A function packages code you can reuse. `return` sends a value back; without it the function gives back `undefined`.

#### Arrow functions
```js
const double = (n) => n * 2;
const add = (a, b) => a + b;
console.log(double(21), add(2, 3));
```

#### Default values
```js
function power(base, exponent = 2) {
  return base ** exponent;
}
console.log(power(5), power(2, 10));
```

#### Scope
A variable made with `let` or `const` inside `{ }` only exists in there.

```js
function total(numbers) {
  let sum = 0;
  for (const n of numbers) sum += n;
  return sum;
}
console.log(total([1, 2, 3]));
```

#### Functions as values
Functions can be stored in variables and passed around. This is how events and array tools work.

```js
function repeat(times, action) {
  for (let i = 0; i < times; i++) action(i);
}
repeat(3, (i) => console.log("Step", i));
```

## Watch out
- Forgetting `return`, so the result is `undefined`.
- Calling `greet` without brackets, which gives the function itself.
- Expecting a variable made inside a function to exist outside.
- Writing a function that does five jobs.

## Try these

1. (easy) Write `greet(name)` and use it twice.
2. (easy) Write `double(n)` as an arrow function.
3. (medium) Write `isEven(n)` returning a boolean.
4. (medium) Write `average(a, b, c)`.
5. (hard) Write `countVowels(text)`.
6. (hard) Write `repeat(times, action)` and use it to log three lines.

## Check yourself

1. What does a function return if it has no `return`?
2. What is an arrow function?
3. What is a default value?
4. Where does a `let` made inside a function exist?

<details><summary>Answers</summary>

1. `undefined`
2. A shorter way to write a function using `=>`.
3. A value used when no argument is given.
4. Only inside that function.

</details>

---
Previous: [Loops](04-loops.md) | [Back to the course](README.md) | Next: [Arrays](06-arrays.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
