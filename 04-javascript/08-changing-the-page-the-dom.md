# Lesson 8: Changing the page (the DOM)

The **DOM** (Document Object Model) is the page as JavaScript sees it: a tree of elements you can read and change.

```html
<h1 id="title">Hello</h1>
<p class="note">One</p>
<p class="note">Two</p>
<script>
  const title = document.querySelector("#title");
  title.textContent = "Changed!";

  for (const p of document.querySelectorAll(".note")) {
    p.textContent = p.textContent + "!";
  }
</script>
```
`querySelector` finds the first match using the same selectors as CSS. `querySelectorAll` finds them all.

#### Styles and classes
Prefer toggling a CSS class over setting styles one by one:

```html
<style>.done { text-decoration: line-through; color: gray; }</style>
<p id="task">Wash up</p>
<script>
  const task = document.querySelector("#task");
  task.classList.add("done");
  task.classList.toggle("done");
</script>
```

#### Making elements
```html
<ul id="list"></ul>
<script>
  const list = document.querySelector("#list");
  for (const text of ["milk", "eggs"]) {
    const li = document.createElement("li");
    li.textContent = text;
    list.append(li);
  }
</script>
```
`remove()` deletes an element.

#### Safe text
`textContent` treats everything as plain text. `innerHTML` reads text as HTML, which means a name like `<img src=x onerror=...>` can run harmful code. **Never put typed text in `innerHTML`.**

#### Attributes
```html
<img id="pic" src="a.png" alt="A cat">
<script>
  const pic = document.querySelector("#pic");
  pic.setAttribute("alt", "A sleeping cat");
  console.log(pic.getAttribute("alt"));
</script>
```

## Watch out
- Running the script before the elements exist.
- Using `innerHTML` with text a user typed.
- Forgetting `querySelector` returns `null` when nothing matches.
- Mixing up `#id` and `.class` in selectors.

## Try these

1. (easy) Change the title and its colour.
2. (easy) Change every `.note` paragraph.
3. (medium) Add three list items from an array.
4. (medium) Toggle a class that strikes through a paragraph.
5. (hard) Build a table of the 1 to 5 times tables using `createElement`.
6. (hard) Explain why `innerHTML` with typed text is risky.

## Check yourself

1. What does `querySelector("#a")` find?
2. Which is safer for typed text, `textContent` or `innerHTML`?
3. What does `classList.toggle` do?
4. What does `querySelector` return if there's no match?

<details><summary>Answers</summary>

1. The first element with id `a`.
2. `textContent`
3. Adds the class if it's missing, removes it if it's there.
4. `null`

</details>

---
Previous: [Objects and JSON](07-objects-and-json.md) | [Back to the course](README.md) | Next: [Events](09-events.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
