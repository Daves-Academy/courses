# Lesson 6: Changing the page

The **DOM** is the page as JavaScript sees it. You can find elements and change them.

```html
<h1 id="title">Hello</h1>
<p class="note">One</p>
<p class="note">Two</p>
<script>
  const title = document.querySelector("#title");
  title.textContent = "Changed!";
  title.style.color = "green";

  for (const p of document.querySelectorAll(".note")) {
    p.textContent = p.textContent + "!";
  }

  const item = document.createElement("p");
  item.textContent = "I was added by JavaScript";
  document.body.append(item);
</script>
```
Use `textContent`, not `innerHTML`, when you show text that someone typed. `innerHTML` can run harmful code.

## Your tasks
- **Start here:** change the title and its colour.
- **Build it:** add three new paragraphs from an array.
- **Challenge:** make every other paragraph bold.

Next: [Reacting to clicks](07-reacting-to-clicks.md)
