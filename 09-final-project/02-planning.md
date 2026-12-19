# Lesson 2: Planning

#### Break it down
List every step, as small as you can. A good step takes under an hour. "Make the quiz" is too big. These are good steps:

1. Store the questions in a list.
2. Ask one question and read the answer.
3. Check the answer.
4. Loop through all the questions.
5. Count the score.
6. Show the result.

#### Order
Build the **simplest working version first**, even if it's ugly. Then improve it. This is called an **iterative** approach. You always have something that works.

#### Make a plan table
| # | Step | Must/nice | Done? |
|---|---|---|---|
| 1 | Store questions | must | |
| 2 | Ask and check one | must | |
| 3 | Loop and score | must | |
| 4 | Save best score | nice | |

#### Set up the project
- Make a folder with a clear name.
- Start a Git repository (`git init`), or a repository on GitHub.
- Add a `README.md` with your one-sentence description.
- Add a `.gitignore`.
- Commit the first version.

#### A sketch
Draw what the user will see on paper: the screens, the buttons, the messages. For a game, draw the map. A sketch finds problems before you've written any code.

#### What does done mean?
Write 3 to 5 **acceptance tests**: things that must be true when it works.

- "I can finish the whole quiz without errors."
- "Typing capital letters or extra spaces still counts as correct."
- "The score at the end is right."

#### Time
Guess how long each step will take and add half again. Everything takes longer than you think.

## Watch out
- Steps that are too big to finish in an evening.
- Skipping the sketch.
- Not writing what "done" means, so the project never ends.
- Starting with the hardest part.

## Try these

1. (easy) Break your project into at least eight small steps.
2. (easy) Mark each step must or nice.
3. (medium) Put the steps in the order you'll build them.
4. (medium) Make the folder, repository and README, with a first commit.
5. (medium) Sketch the screens or the map on paper.
6. (hard) Write four acceptance tests.
7. (hard) Guess the time for each step and add half again.
8. (hard) Find the three riskiest steps and plan how you'd test them early.

## Check yourself

1. Why build the simplest version first?
2. What size should a step be?
3. What is an acceptance test?
4. Why sketch before coding?

<details><summary>Answers</summary>

1. You always have something that works to improve.
2. Small enough to finish in about an hour.
3. A statement that must be true when the project works.
4. It finds problems early.

</details>

---
Previous: [Choosing a project](01-choosing-a-project.md) | [Back to the course](README.md) | Next: [Building it](03-building-it.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
