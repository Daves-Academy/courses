# Lesson 15: Final project

## What you'll learn
- Plan a program in small steps.
- Combine functions, lists, dictionaries, files and errors.
- Test it on someone else.
- Share it properly.

## Learn

You now know enough to build real programs. Pick one project and build it in stages. A small finished project beats a big unfinished one.

#### Ideas
- **Quiz game:** questions in a list of dictionaries, a score, and a high score saved to a file.
- **To-do manager:** add, list, finish and delete tasks, saved in a JSON file.
- **Text adventure:** rooms stored in a dictionary, with choices that lead to other rooms.
- **Budget tracker:** record spending, show totals by category.

#### Step by step
1. Write one sentence: what does it do, and for whom?
2. List the smallest steps. Mark which are must-have and which are nice-to-have.
3. Build the first step and run it. Then the next.
4. Put the main work in functions with clear names.
5. Handle bad input and missing files.
6. Test the awkward cases (lesson 14).

#### A starter skeleton
```python
import json
import random

QUESTIONS = [
    {"q": "What is 3 + 4?", "a": "7"},
    {"q": "What is the capital of France?", "a": "paris"},
]

def ask(question):
    reply = input(question["q"] + " ").strip().lower()
    return reply == question["a"]

def play():
    score = 0
    questions = QUESTIONS[:]
    random.shuffle(questions)
    for question in questions:
        if ask(question):
            print("Correct!")
            score += 1
        else:
            print("Not quite.")
    print(f"You scored {score} out of {len(questions)}")
    return score

if __name__ == "__main__":
    play()
```
The last two lines mean "only start the game when this file is run directly". That lets other files import your functions without starting it.

#### Checklist before you share
- It runs without errors from a fresh start.
- It doesn't crash on empty, odd or very long input.
- No passwords, keys or other people's personal details are in it.
- It has a `README.md` that explains what it is and how to run it.
- Someone else has tried it, and you didn't help them.

## Common mistakes
- Starting too big. Cut features until the plan fits in a few weeks.
- Writing everything before running anything. Run after every small step.
- Saving data without handling a missing or damaged file.
- Sharing code with secrets or real personal details inside it.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Choose a project and write one sentence about it.
2. [B] List at least eight small steps, with must-haves marked.
3. [C] Build the first three steps and show them to someone.

## Quick check
1. Why build in small steps?
2. What does `if __name__ == "__main__":` do?
3. What should you do before sharing your code?
4. Who should test your project?

<details><summary>Answers</summary>

1. You find mistakes early and always have something working.
2. Runs the code only when the file is run directly, not imported.
3. Check for secrets and personal details, test it, and write a README.
4. Someone else, without your help.

</details>

Well done, you've finished Python.
