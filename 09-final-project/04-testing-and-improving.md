# Lesson 4: Testing and improving

#### Test the happy path
Use it the way it's meant to be used. Does it do what the one-sentence description says? Check every acceptance test.

#### Test the awkward cases
Most bugs live at the edges. Try:

- empty input, or only spaces,
- very long input,
- emoji, accents and other languages,
- clicking or pressing a button twice quickly,
- the back button halfway through,
- no internet (if it uses it),
- a small phone screen, big text, and dark mode (for web projects),
- using only a keyboard,
- doing things in the wrong order.

Write down each thing you try and what happened.

#### Fix and re-test
Fix one bug at a time, run your tests again, and commit. A fix can break something else, so re-test the other things.

#### Let someone else use it
This is the most valuable test. Watch them without helping. Don't explain. Notice where they pause, click the wrong thing or look confused. That's where the design needs work, not the person.

Ask afterwards:
- What did you expect to happen?
- What was confusing?
- What would you change?

#### Accessibility
- Images have `alt` text, inputs have labels.
- Text has enough contrast.
- Everything works with only a keyboard.
- Meaning isn't carried by colour alone.
- Nothing flashes quickly.

#### Safety
- No passwords, keys or personal details in the code or the history.
- Every input is checked.
- Typed text is shown safely.
- It collects as little data as it can.

#### Be honest about what's left
Write a list of known problems. It's better to say "this doesn't work on very old phones" than to hide it.

## Watch out
- Only testing the way you expect people to use it.
- Helping the tester so you never find the problem.
- Fixing three things at once.
- Hiding known bugs.

## Try these

1. (easy) Run every acceptance test and write down the results.
2. (easy) Try three awkward inputs and note what happens.
3. (medium) Fix a bug you found and commit the fix.
4. (medium) Watch someone use your project without helping and write down three observations.
5. (medium) Ask the three feedback questions afterwards.
6. (hard) Run the accessibility checklist on your project.
7. (hard) Run the safety checklist on your project.
8. (hard) Write a "known problems" list.

## Check yourself

1. Where do most bugs hide?
2. Why not help your tester?
3. What should you do after fixing a bug?
4. Why write a list of known problems?

<details><summary>Answers</summary>

1. At the edges: empty, huge, odd or unexpected input.
2. You'll only learn what's confusing if you watch them struggle.
3. Re-test, since a fix can break something else.
4. Being honest helps users and your future self.

</details>

---
Previous: [Building it](03-building-it.md) | [Back to the course](README.md) | Next: [Sharing it](05-sharing-it.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
