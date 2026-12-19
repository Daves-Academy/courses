# Lesson 4: Loops

```js
for (let i = 1; i <= 3; i++) {
  console.log("Round", i);
}
```
A `for` loop has three parts: where to start, when to keep going, and what to do after each round.

#### while
```js
let lives = 3;
while (lives > 0) {
  console.log("Lives left:", lives);
  lives--;
}
```
Something inside must make the test false, or the page freezes. If that happens, close the tab.

#### break and continue
```js
for (let n = 1; n < 10; n++) {
  if (n === 3) continue;
  if (n === 6) break;
  console.log(n);
}
```

#### Totals
```js
let total = 0;
for (let n = 1; n <= 100; n++) {
  total += n;
}
console.log(total);
```

#### for...of
Loop over the items of an array directly:

```js
for (const game of ["chess", "tag"]) {
  console.log(game);
}
```

#### Nested loops
```js
for (let row = 1; row <= 3; row++) {
  let line = "";
  for (let col = 1; col <= 3; col++) {
    line += row * col + " ";
  }
  console.log(line);
}
```

## Watch out
- Using `<=` where you meant `<`, which runs one time too many.
- A `while` loop that never changes what it tests.
- Declaring the total inside the loop so it resets.
- Using `var` in loops, which leaks the variable out.

## Try these

1. (easy) Log the numbers 1 to 10.
2. (easy) Log the 7 times table.
3. (medium) Add up the numbers 1 to 100.
4. (medium) Count down from 10 to 1, then log "Lift off!".
5. (hard) Log a triangle of stars, five rows tall.
6. (hard) Log the first ten Fibonacci numbers.

## Check yourself

1. What are the three parts of a `for` loop?
2. What does `continue` do?
3. What makes a `while` loop endless?
4. Which loop goes through the items of an array?

<details><summary>Answers</summary>

1. Start, condition, and step.
2. Skips to the next round.
3. The test never becomes false.
4. `for...of`

</details>

---
Previous: [Decisions](03-decisions.md) | [Back to the course](README.md) | Next: [Functions](05-functions.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
