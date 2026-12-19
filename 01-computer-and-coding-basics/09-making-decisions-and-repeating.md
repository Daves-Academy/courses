# Lesson 9: Making decisions and repeating

#### Decisions
`if` runs code only when something is true.

```js
let score = 72;
if (score >= 90) {
  console.log("Amazing");
} else if (score >= 50) {
  console.log("Passed");
} else {
  console.log("Try again");
}
```
The computer checks each test from the top and runs the first one that's true. `>=` means "at least". `===` means "is exactly equal to". Use `&&` for "and" and `||` for "or".

```js
const age = 14;
if (age >= 12 && age <= 17) {
  console.log("teenager");
}
```

#### Asking and checking
```js
const answer = prompt("What is 2 + 3?");
if (answer === "5") {
  console.log("Correct!");
} else {
  console.log("Not quite.");
}
```
`prompt` gives text, so we compare with `"5"` in quotes.

#### Loops
A **loop** repeats code.

```js
for (let i = 1; i <= 3; i++) {
  console.log("Round " + i);
}
```
This has three parts: where to start (`let i = 1`), when to keep going (`i <= 3`), and what to do after each round (`i++` means add 1).

#### Lists
A **list** (an array) holds several values.

```js
const games = ["chess", "tag", "snake"];
console.log(games[0]);
console.log(games.length);
for (const game of games) {
  console.log("I like " + game);
}
```
Counting starts at **0**, so the first item is `games[0]`.

#### Loops that never end
If a loop never stops, the page freezes. Close the tab and open a new one. Be careful that something inside the loop changes so that it can finish.

## Watch out
- Writing `=` instead of `===` in an `if`.
- Forgetting the curly brackets.
- Counting from 1 in a list.
- A loop whose test never becomes false.

## Try these

1. (easy) Change the score to see each of the three messages.
2. (easy) Run the loop and change it to count to 5.
3. (medium) Ask a question of your own and check the answer.
4. (medium) Print the 7 times table with a loop.
5. (medium) Make a list of five foods and print each one in a sentence.
6. (hard) Say whether a number typed in is odd or even.
7. (hard) Add up the numbers from 1 to 100 with a loop.
8. (hard) Make the answer check accept `Paris`, `paris` and ` PARIS ` (look up `trim` and `toLowerCase`).

## Check yourself

1. What does `===` mean?
2. What are the three parts of a `for` loop?
3. Why does `games[0]` give the first item?
4. What type is a `prompt` answer when comparing?

<details><summary>Answers</summary>

1. Is exactly equal to.
2. Start, when to keep going, and what to do after each round.
3. Lists start counting at 0.
4. Text, so compare with a quoted value.

</details>

---
Previous: [Remembering things with variables](08-remembering-things-with-variables.md) | [Back to the course](README.md) | Next: [Your first project: a quiz](10-your-first-project-a-quiz.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
