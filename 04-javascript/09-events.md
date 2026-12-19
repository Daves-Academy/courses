# Lesson 9: Events

An **event** is something that happens: a click, a key press, a form being submitted. You attach a **listener** that runs when it does.

```html
<button id="add">Add one</button>
<p>Count: <span id="count">0</span></p>
<script>
  let count = 0;
  const label = document.querySelector("#count");
  document.querySelector("#add").addEventListener("click", () => {
    count++;
    label.textContent = count;
  });
</script>
```

#### The event object
```html
<input id="box" aria-label="Type here">
<p id="out"></p>
<script>
  document.querySelector("#box").addEventListener("input", (event) => {
    document.querySelector("#out").textContent = event.target.value.toUpperCase();
  });
</script>
```
`event.target` is the element that was used.

#### Forms
```html
<form id="form">
  <label for="name">Name</label>
  <input id="name">
  <button>Send</button>
</form>
<p id="msg"></p>
<script>
  document.querySelector("#form").addEventListener("submit", (event) => {
    event.preventDefault();
    const name = document.querySelector("#name").value.trim();
    document.querySelector("#msg").textContent = name ? `Hi ${name}` : "Please type a name";
  });
</script>
```
`preventDefault()` stops the page reloading.

#### Keys
```html
<script>
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") console.log("Escape pressed");
  });
</script>
```

#### Accessibility
Use real `<button>` and `<a>` elements. They work with the keyboard and screen readers for free. A clickable `<div>` doesn't.

## Watch out
- Calling the function (`onclick(handler())`) instead of passing it.
- Forgetting `preventDefault()` on forms, so the page reloads.
- Using clickable `<div>` elements that keyboard users can't reach.
- Reading `.value` as a number. It's always text.

## Try these

1. (easy) Make the counter and add a Reset button.
2. (easy) Show what the user types in a paragraph as they type it.
3. (medium) Make a form that greets the user, and shows a message if the box is empty.
4. (medium) Change the page background to a random colour when a button is clicked.
5. (medium) Log which key is pressed.
6. (hard) Make a click counter that turns red when it reaches 10.
7. (hard) Make a character counter for a text area, showing "12 / 100".
8. (hard) Make a tab-through-friendly toggle button that shows and hides a paragraph.

## Check yourself

1. What does `preventDefault()` do on a form?
2. What type is `input.value`?
3. Why use a `<button>` rather than a clickable `<div>`?
4. What is `event.target`?

<details><summary>Answers</summary>

1. Stops the page from reloading.
2. Text (a string).
3. It works with the keyboard and screen readers.
4. The element the event happened on.

</details>

---
Previous: [Changing the page (the DOM)](08-changing-the-page-the-dom.md) | [Back to the course](README.md) | Next: [A project: the to-do list](10-a-project-the-to-do-list.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
