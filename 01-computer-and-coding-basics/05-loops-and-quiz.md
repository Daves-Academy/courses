# Lesson 5: Repeating yourself, and your quiz

A **loop** repeats code. A **list** holds several values in order.

```js
let questions = ["What is 2 + 3?", "What colour is grass?"];
let answers = ["5", "green"];
let score = 0;

for (let i = 0; i < questions.length; i++) {
  let reply = prompt(questions[i]) || "";
  if (reply.trim().toLowerCase() === answers[i]) {
    score = score + 1;
  }
}

console.log("You scored " + score + " out of " + questions.length);
```

The list starts counting at 0. `|| ""` uses empty text if someone presses Cancel.

Write longer code in a text file called `quiz.js`, then copy it into the console.

## Your tasks
- **Start here:** run the quiz.
- **Build it:** add three questions of your own. Keep the answers in the same order, in small letters.
- **Challenge:** after each question, say whether the reply was right.

Well done, you've finished course 1.
