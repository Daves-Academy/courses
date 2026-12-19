# Lesson 1: JavaScript in a page

**JavaScript** is the language that makes web pages do things: react to clicks, change text, check forms and load data. Every browser can run it, so you need nothing to install except a text editor such as [VS Code](https://code.visualstudio.com/).

#### Your first page with a script
Save this as `index.html` and double-click it. Then press `F12` (on a Mac in Chrome, `Cmd` + `Option` + `J`) and open the **Console** tab.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>JavaScript</title>
</head>
<body>
  <h1 id="title">Hello</h1>
  <script>
    console.log("The page loaded");
    document.getElementById("title").textContent = "Hello from JavaScript";
  </script>
</body>
</html>
```
`console.log` writes a message only you can see in the console. It's your main tool for finding out what code is doing. The `<script>` tag holds the code. It sits at the bottom of the body so the heading already exists when the code runs.

#### Putting code in its own file
For bigger programs, keep code in a separate file, `app.js`, and load it:

```html
<script src="app.js" defer></script>
```
`defer` tells the browser to wait until the page is ready before running it.

#### The console as a calculator
You can also type code straight into the console. Try `2 + 3 * 4` and press Enter. Never paste code into the console that someone else gave you unless you understand it. Scammers use this to take over accounts.

#### Comments
```js
// A single-line comment
/* A comment
   over several lines */
```

#### Reading an error
```text
Uncaught ReferenceError: titel is not defined
    at index.html:12
```
The first part says the kind of problem. The last part tells you the line. Here `titel` was misspelled.

## Watch out
- Putting the script above the element it uses, so the element doesn't exist yet.
- Forgetting a closing bracket or quote.
- Misspelling a name. JavaScript treats `Title` and `title` as different names.
- Pasting code into the console without understanding it.

## Try these

1. (easy) Make the page above and find the message in the console.
2. (easy) Change the heading text from the script.
3. (medium) Log three different messages and find all of them in the console.
4. (medium) Move the script into the `<head>` (without `defer`) and read the error. Explain why it happens, then fix it with `defer`.
5. (hard) Put the script in a file called `app.js` and load it.
6. (hard) Cause a `ReferenceError` on purpose by misspelling a name, then fix it using the line number.

## Check yourself

1. Where do `console.log` messages appear?
2. What does `defer` do?
3. Why is `Title` different from `title`?
4. Should you paste code from strangers into the console?

<details><summary>Answers</summary>

1. In the browser console (`F12`).
2. Waits for the page to be ready before running the script.
3. JavaScript is case-sensitive.
4. No, not unless you fully understand it.

</details>

---
[Back to the course](README.md) | Next: [Values and variables](02-values-and-variables.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
