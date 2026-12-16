# Lesson 4: Making decisions

`if` runs code only when something is true. `else` runs when it isn't.

```js
let score = 8;
if (score >= 5) {
  console.log("You passed!");
} else {
  console.log("Try again.");
}
```

`>=` means "at least", and `===` means "is exactly equal to".

To ask a question, use `prompt`. It always gives you back text.

```js
let answer = prompt("What is 2 + 3?");
if (answer === "5") {
  console.log("Correct!");
} else {
  console.log("Not quite.");
}
```

## Your tasks
- **Start here:** change the score so it says "Try again."
- **Build it:** ask your own question and check the answer.
- **Challenge:** accept `Paris`, `paris` and ` PARIS ` as the same answer. Look up `trim` and `toLowerCase`.

Next: [Repeating yourself, and your quiz](05-loops-and-quiz.md)
