# Lesson 3: Decisions and loops

```js
const score = 72;

if (score >= 90) {
  console.log("Amazing");
} else if (score >= 50) {
  console.log("Passed");
} else {
  console.log("Try again");
}

for (let i = 1; i <= 3; i++) {
  console.log("Round", i);
}

let lives = 3;
while (lives > 0) {
  lives--;
}
console.log("Lives left:", lives);
```
Use `===` to compare. Avoid `==`, because it converts types in surprising ways.

## Your tasks
- **Start here:** change the score to see each message.
- **Build it:** print the 7 times table.
- **Challenge:** add up the numbers from 1 to 100.

Next: [Functions](04-functions.md)
