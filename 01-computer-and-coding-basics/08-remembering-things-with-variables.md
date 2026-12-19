# Lesson 8: Remembering things with variables

A **variable** is a name for a value, like a labelled box.

```js
let pet = "cat";
let age = 3;
console.log("My " + pet + " is " + age);
age = age + 1;
console.log("Next year: " + age);
```
- `let` makes a variable that can change.
- `const` makes one that can't, so it's safer for things that stay fixed.
- `=` means "store this", not "equals".
- `+` joins text, and also adds numbers.

#### Better text
Back-ticks let you put values inside text with `${ }`:

```js
const name = "Sam";
const score = 9;
console.log(`${name} scored ${score} out of 10`);
```

#### Choosing names
Use clear names with no spaces: `playerName`, `score`, `lives`. Start with a letter. Capital letters matter, so `Score` and `score` are different.

#### Asking questions
`prompt` shows a box asking the user to type something. It always gives back text.

```js
const answer = prompt("What is your name?");
console.log("Hello, " + answer);
```
To use the answer as a number, convert it: `Number(answer)`.

#### Types
```js
console.log(typeof 42);
console.log(typeof "hi");
console.log(typeof true);
console.log("5" + 5);
console.log("5" * 5);
```
Text, numbers and true or false are different **types**. `"5" + 5` joins text and gives `"55"`, while `"5" * 5` does maths and gives `25`.

#### If the console complains
If it says a name "has already been declared", reload the page and try again, because the console remembers earlier lines.

## Watch out
- Using `=` and thinking it means "equal to".
- Forgetting that `prompt` gives text, not a number.
- Using a name with a space in it.
- Re-declaring the same `let` in the console.

## Try these

1. (easy) Change the pet and the age and run it again.
2. (easy) Use a template literal to print a sentence with your name and age.
3. (medium) Make variables for a game character's name and health, take 10 off the health and show it.
4. (medium) Ask the user for their name with `prompt`, then greet them.
5. (medium) Store a price and a quantity and show the total cost.
6. (hard) Ask for two numbers and show their total (remember the conversion).
7. (hard) Swap the values of two variables.
8. (hard) Explain why `"5" + 5` and `"5" * 5` differ.

## Check yourself

1. What does `=` do in code?
2. What is the difference between `let` and `const`?
3. What type does `prompt` return?
4. What is `"5" + 5`?

<details><summary>Answers</summary>

1. Stores a value in a variable.
2. `let` can change later; `const` cannot.
3. Text.
4. `"55"`, joined text.

</details>

---
Previous: [Your first code](07-your-first-code.md) | [Back to the course](README.md) | Next: [Making decisions and repeating](09-making-decisions-and-repeating.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
