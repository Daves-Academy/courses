# Lesson 8: Forms

Forms collect information. Every input needs a **label**, so screen readers and people tapping small boxes know what it is for.

```html
<form>
  <label for="name">Your name</label>
  <input id="name" name="name" type="text" required>

  <label for="msg">Message</label>
  <textarea id="msg" name="msg" rows="4"></textarea>

  <button type="submit">Send</button>
</form>
```
This form doesn't send anywhere yet. Sending needs a server, which you'll meet in the databases course. Ask only for what you need. Don't collect personal details you don't need.

## Your tasks
- **Start here:** make the form and fill it in.
- **Build it:** add an email box with `type="email"`.
- **Challenge:** try pressing `Tab` through the whole form. Can you reach everything?

Next: [Putting it online](09-putting-it-online.md)
