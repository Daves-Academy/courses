# Lesson 9: Forms and accessibility

Forms collect information. Every input needs a **label**. Labels tell screen readers what a box is for, and they make the click area bigger.

```html
<form>
  <label for="name">Your name</label>
  <input id="name" name="name" type="text" autocomplete="name" required>

  <label for="email">Email</label>
  <input id="email" name="email" type="email" autocomplete="email" required>

  <label for="msg">Message</label>
  <textarea id="msg" name="msg" rows="4" maxlength="500"></textarea>

  <fieldset>
    <legend>Pick one</legend>
    <label><input type="radio" name="size" value="s"> Small</label>
    <label><input type="radio" name="size" value="l"> Large</label>
  </fieldset>

  <label for="level">Level</label>
  <select id="level" name="level">
    <option>Beginner</option>
    <option>Improver</option>
  </select>

  <button type="submit">Send</button>
</form>
```
This form doesn't send anywhere yet. Sending needs a server (Course 7).

#### Input types
`text`, `email`, `number`, `password`, `date`, `url`, `tel`, `checkbox`, `radio`. The right type gives phones the right keyboard and gives you free checks. `required`, `min`, `max`, `minlength` and `pattern` check input before it is sent.

#### Never rely only on the browser
Browser checks help users, but anyone can bypass them. A real server must check everything again.

#### Keyboard
Press `Tab` through your page. Can you reach everything, in a sensible order? Can you see where you are? Never remove the focus outline without replacing it:

```css
:focus-visible {
  outline: 3px solid #b35c00;
  outline-offset: 2px;
}
```

#### Quick accessibility checklist
- Every image has `alt`, every input has a `label`.
- Headings are in order, and landmarks (`header`, `main`) are used.
- Colour contrast is at least 4.5 to 1.
- Everything works with only a keyboard.
- Meaning isn't conveyed by colour alone.
- The page works zoomed to 200 percent.

Browsers have a free tool: in Chrome's DevTools, **Lighthouse** gives an accessibility score and tells you what to fix.

#### Privacy
Ask only for what you need. Don't collect personal details you don't need, and tell people what you'll do with them.

## Watch out
- Using `placeholder` text instead of a label. It disappears when typing.
- Removing the focus outline.
- Relying on colour alone, such as red for errors with no text.
- Collecting more personal data than needed.

## Try these

1. (easy) Build the form and fill it in.
2. (easy) Click each label and see the input get focus.
3. (medium) Try to submit with an empty required box and read the browser message.
4. (medium) Press `Tab` through the whole form and list anything unreachable.
5. (medium) Add visible focus styles.
6. (hard) Run Lighthouse on your page and fix one issue.
7. (hard) Make an error message appear next to a box with text, not just colour.
8. (hard) Write a short privacy note for a contact form: what you collect and why.

## Check yourself

1. Why does every input need a label?
2. Why is placeholder not a replacement for a label?
3. Why can't browser checks protect a real site?
4. What is the minimum text contrast ratio?

<details><summary>Answers</summary>

1. So screen readers and people tapping small boxes know what it is for.
2. It disappears while typing and isn't reliable for screen readers.
3. Anyone can bypass them, so the server must check again.
4. 4.5 to 1.

</details>

---
Previous: [Pages that work on every screen](08-pages-that-work-on-every-screen.md) | [Back to the course](README.md) | Next: [Putting it online and the final project](10-putting-it-online-and-the-final-project.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
