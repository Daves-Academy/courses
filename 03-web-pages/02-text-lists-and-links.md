# Lesson 2: Text, lists and links

#### Text with meaning
```html
<p>This is <strong>important</strong> and this is <em>stressed</em>.</p>
<p>First line<br>Second line</p>
<hr>
<blockquote>A quote from someone.</blockquote>
<p>Use <code>console.log</code> for code.</p>
```
`strong` means important (usually bold) and `em` means emphasis (usually italic). Choose them for meaning, and style them later with CSS.

#### Lists
```html
<h2>Shopping</h2>
<ul>
  <li>Milk</li>
  <li>Eggs</li>
</ul>

<h2>Steps</h2>
<ol>
  <li>Open the page</li>
  <li>Read the lesson</li>
</ol>
```
`ul` is a bullet list and `ol` is a numbered list. Every item goes inside `li`.

#### Links
```html
<p>Read more on <a href="https://developer.mozilla.org/">MDN Web Docs</a>.</p>
<p><a href="about.html">About me</a></p>
<p><a href="#contact">Jump to contact</a></p>
<h2 id="contact">Contact</h2>
```
`href` is where the link goes. A web address (`https://...`) leaves your site. A file name goes to another page in the same folder. `#name` jumps to an element with that `id`.

#### Good link text
Link text should make sense on its own: "Read the MDN guide" is better than "click here". Screen reader users often listen to a list of the links alone.

#### Opening in a new tab
`target="_blank"` opens a new tab. Add `rel="noopener"` with it. Use it sparingly, because many people don't want surprise tabs.

```html
<a href="https://example.com/" target="_blank" rel="noopener">Example (opens in a new tab)</a>
```

## Watch out
- Putting text straight inside `<ul>` without `<li>`.
- Writing "click here" as link text.
- A broken file name in `href`, such as the wrong capital letters.
- Using `<br>` many times to space things out. Use separate paragraphs and CSS.

## Try these

1. (easy) Make a bulleted list of five things you like.
2. (easy) Make a numbered list of the steps to make a drink.
3. (medium) Link to a site you like, with good link text.
4. (medium) Make a second page called `about.html` and link to it. Link back from it.
5. (medium) Use `strong` and `em` in a paragraph.
6. (hard) Make a page with sections and a menu at the top that jumps to each section with `#id` links.
7. (hard) Make a nested list: a list item that contains its own list.
8. (hard) Link to a page that doesn't exist, find what the browser does, and fix it.

## Check yourself

1. What is the difference between `ul` and `ol`?
2. What does `href` do?
3. Why is "click here" a poor link text?
4. What goes inside a `ul`?

<details><summary>Answers</summary>

1. `ul` is bullets, `ol` is numbered.
2. Says where a link goes.
3. It says nothing about where the link goes.
4. `li` items.

</details>

---
Previous: [Your first web page](01-your-first-web-page.md) | [Back to the course](README.md) | Next: [Pictures and media](03-pictures-and-media.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
