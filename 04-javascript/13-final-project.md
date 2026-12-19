# Lesson 13: Final project

Build something real and small. Ideas:
- **Quiz:** questions in an array, a score, a best score in `localStorage`.
- **Flashcards:** show a question, reveal the answer, mark it known.
- **Habit tracker:** tick days off and show a streak.
- **Weather or facts viewer:** fetch from a free public service and show it, with a loading and error state.

#### Steps
1. Write one sentence: what does it do, and for whom?
2. List the smallest steps, and mark the must-haves.
3. Make the HTML and CSS first, with no JavaScript.
4. Add behaviour one step at a time, testing each.
5. Save data and handle bad data.
6. Test awkward cases: empty input, huge input, emoji, double clicks, no internet, a small screen, keyboard-only.
7. Put it online with GitHub Pages (Course 3).

#### Starter: a quiz
```html
<h1>Quiz</h1>
<p id="question"></p>
<form id="form">
  <label for="answer">Answer</label>
  <input id="answer" required>
  <button>Check</button>
</form>
<p id="result" role="status"></p>
<script>
  const questions = [
    { q: "What is 3 + 4?", a: "7" },
    { q: "Capital of France?", a: "paris" },
  ];
  let index = 0;
  let score = 0;

  function showQuestion() {
    document.querySelector("#question").textContent = questions[index].q;
  }

  document.querySelector("#form").addEventListener("submit", (event) => {
    event.preventDefault();
    if (index >= questions.length) return;  // the quiz is over
    const input = document.querySelector("#answer");
    const reply = input.value.trim().toLowerCase();
    if (reply === questions[index].a) score++;
    input.value = "";
    index++;
    if (index < questions.length) {
      showQuestion();
    } else {
      document.querySelector("#result").textContent = `You scored ${score} out of ${questions.length}`;
    }
  });
  showQuestion();
</script>
```

#### Before you share it
- It works without errors from a fresh start.
- No keys, passwords or personal details are in it.
- Every image has `alt` text, every input a label, and the whole thing works with a keyboard.
- Someone else has used it without your help.

## Watch out
- Starting too big.
- Writing all the code before testing any of it.
- Showing nothing when something fails.
- Publishing with secrets in the code.

## Try these

1. (easy) Choose a project and write one sentence about it.
2. (medium) List at least eight steps, must-haves marked.
3. (hard) Build the first three steps and let someone try them.

## Check yourself

1. Why build the HTML and CSS first?
2. Where can a secret key safely live?
3. What should you check before publishing?
4. Why let someone else test it?

<details><summary>Answers</summary>

1. You see the page working before adding behaviour, which makes bugs easier to find.
2. On a server you control, never in browser code.
3. Secrets, personal details, accessibility and that someone else can use it.
4. They find problems you can't see.

</details>

---
Previous: [Debugging and testing](12-debugging-and-testing.md) | [Back to the course](README.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
