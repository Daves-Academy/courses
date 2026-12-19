# Lesson 7: Your first code

We'll use **JavaScript**, because every browser can run it and you need nothing to install. Open your browser, then a new blank tab, and press `F12` (Mac in Chrome: `Cmd` + `Option` + `J`). Click the **Console** tab. That's where you type code.

If nothing opens, the computer may block it. Ask whoever looks after it, or use a different computer.

#### Safety first
Never paste code into the console that someone else told you to paste unless you understand it. Scammers use this trick to take over accounts. Anything you type here, you've written yourself and know what it does.

#### Your first program
Type this and press Enter:

```js
console.log("Hello, world!");
```
`console.log` means "show this". The text goes inside quote marks and the line ends with `;`. Try more:

```js
console.log("I am learning to code.");
console.log(2 + 3);
console.log("2 + 3");
```
The last two look alike but differ. `2 + 3` is a sum, so it shows `5`. `"2 + 3"` in quotes is text, so it's shown unchanged.

#### Comments
Anything after `//` is a **comment**. The computer ignores it, and you use it to leave notes.

```js
// This line shows a greeting
console.log("Hi!"); // this comment is after code
```

#### Making an error
Mistakes are normal. Type this missing a quote on purpose:

```text
console.log("Hello);
```
The console says something like `Uncaught SyntaxError: Invalid or unexpected token`. The error tells you something is wrong with the way the code is written. Add the missing quote and run it again.

#### Writing in a file
The console forgets your code when you close the tab. To keep code, write it in a text file, such as `hello.js`, and copy it into the console. (In Course 4 you'll learn to make real web pages that run it.)

## Watch out
- Forgetting the closing quote or bracket.
- Misspelling `console`. JavaScript cares about capital letters.
- Using curly quotes copied from a document instead of straight ones.
- Pasting code you don't understand.

## Try these

1. (easy) Run `console.log("Hello, world!");` and see the output.
2. (easy) Show your nickname.
3. (medium) Show three lines about something you like.
4. (medium) Show the result of `7 * 6`, and the text `7 * 6`, and say why they differ.
5. (medium) Add a comment above each line saying what it does.
6. (hard) Make an error on purpose, read it, and fix it.
7. (hard) Print a picture of a house using several `console.log` lines.
8. (hard) Find out what `console.log(5 / 2)` and `console.log(5 % 2)` show, and what `%` does.

## Check yourself

1. What does `console.log` do?
2. What is the difference between `2 + 3` and `"2 + 3"`?
3. What does `//` start?
4. Should you paste code you don't understand into the console?

<details><summary>Answers</summary>

1. Shows something in the console.
2. The first is a sum (5); the second is text shown as it is.
3. A comment, which the computer ignores.
4. No.

</details>

---
Previous: [What code is](06-what-code-is.md) | [Back to the course](README.md) | Next: [Remembering things with variables](08-remembering-things-with-variables.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
