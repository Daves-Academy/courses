# Lesson 2: Values and variables

Use `const` for values that don't change and `let` for ones that do.

```js
const name = "Sam";
let score = 10;
score = score + 5;
const isWinner = score > 12;

console.log(name, score, isWinner);
console.log(typeof score, typeof name, typeof isWinner);
console.log(`${name} has ${score} points`);
console.log("5" + 5, "5" * 5);
```
Text, numbers and true/false are different **types**. The back-tick text can hold `${...}` values.

## Your tasks
- **Start here:** change the numbers and predict the output.
- **Build it:** store your age and print how old you will be in 10 years.
- **Challenge:** explain why `"5" + 5` and `"5" * 5` give different answers.

Next: [Decisions and loops](03-decisions-and-loops.md)
