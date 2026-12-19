# Lesson 10: Your first project: a quiz

Now put the pieces together. The plan, in pseudocode:

```text
make a list of questions and a list of answers
set score to 0
for each question:
    ask it
    if the reply is right: add 1 to the score
show the score
```

And the code:

```js
const questions = ["What is 2 + 3?", "What colour is grass?", "How many legs does a spider have?"];
const answers = ["5", "green", "8"];
let score = 0;

for (let i = 0; i < questions.length; i++) {
  const reply = (prompt(questions[i]) || "").trim().toLowerCase();
  if (reply === answers[i]) {
    console.log("Correct!");
    score = score + 1;
  } else {
    console.log("Not quite. The answer is " + answers[i]);
  }
}

console.log("You scored " + score + " out of " + questions.length);
```

#### How it works
- The two lists keep questions and answers in the **same order**, so `questions[i]` goes with `answers[i]`.
- `i` counts from 0 up to the last question.
- `prompt(...) || ""` means "if the person pressed Cancel, use empty text", so the program doesn't crash.
- `.trim().toLowerCase()` ignores extra spaces and capital letters.

#### Test it
Try the awkward cases: press Cancel, type nothing, type capitals, type extra spaces. A good programmer tests the strange cases, not just the normal one.

#### Make it yours
Change the questions to a topic you love: your hobby, a game, a subject at school. Keep adding to the list. Tell a friend to try it and watch where they get stuck.

## Watch out
- Putting questions and answers in different orders.
- Forgetting `.length` and writing the number by hand.
- Not testing with Cancel or empty answers.
- Making it too long before testing the first version.

## Try these

1. (easy) Run the quiz and get a score.
2. (easy) Change the questions to a topic you like.
3. (medium) Add three more questions and answers.
4. (medium) Test Cancel, empty answers, capital letters and extra spaces, and note what happens.
5. (medium) Show "Well done!" if the score is perfect.
6. (hard) Show the percentage score.
7. (hard) Add a message based on the score: under half, half to nearly all, and all.
8. (hard) Let a friend play, then write down two things they found confusing.

## Check yourself

1. Why must the questions and answers be in the same order?
2. What does `|| ""` do here?
3. Why test strange cases?
4. What should you do first when planning a program?

<details><summary>Answers</summary>

1. So `questions[i]` matches `answers[i]`.
2. Uses empty text if the person pressed Cancel.
3. Programs break at the edges, not in the normal case.
4. Write the steps in plain language (pseudocode).

</details>

---
Previous: [Making decisions and repeating](09-making-decisions-and-repeating.md) | [Back to the course](README.md) | Next: [Learning to code for real](11-learning-to-code-for-real.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
