# Lesson 7: Reacting to clicks

An **event** is something that happens, such as a click or a key press.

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
Use a real `<button>` for clicks. It works with the keyboard as well.

## Your tasks
- **Start here:** run it and click the button.
- **Build it:** add a Reset button.
- **Challenge:** change the page background when the count reaches 10.

Next: [Project: a to-do list](08-project-a-to-do-list.md)
