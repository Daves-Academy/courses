# Lesson 4: Page structure

Pages are easier to read, to style and to use with a screen reader when their parts say what they are.

```html
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header>
    <h1>Dave's Hobby Page</h1>
    <nav aria-label="Main">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
    </nav>
  </header>
  <main id="main">
    <section>
      <h2>Gaming</h2>
      <p>I like building worlds.</p>
    </section>
    <article>
      <h2>Latest post</h2>
      <p>This week I built a castle.</p>
    </article>
  </main>
  <footer>
    <p>Made by Sam.</p>
  </footer>
</body>
```
| Element | Use |
|---|---|
| `header` | the top of the page or section |
| `nav` | a group of links |
| `main` | the main content (once per page) |
| `section` | a themed group, with its own heading |
| `article` | a standalone piece, like a post |
| `aside` | related extra content |
| `footer` | the bottom |

#### Block and inline
**Block** elements (`p`, `h1`, `div`) start on a new line and take the full width. **Inline** elements (`a`, `strong`, `span`) sit within a line of text.

#### div and span
Use `div` (block) and `span` (inline) only when nothing more meaningful fits. They are for grouping and styling.

#### A skip link
Keyboard users would otherwise tab through the whole menu on every page. A "skip to content" link at the top lets them jump straight to `main`. Hide it visually until it is focused (you'll do that in the CSS lessons).

#### Check the outline
Headings should make a clear outline: one `h1`, then `h2` for sections, `h3` inside those. Don't skip levels.

## Watch out
- Using `div` for everything.
- Having more than one `main`.
- Skipping heading levels, such as `h1` then `h4`.
- Using headings for size instead of for structure.

## Try these

1. (easy) Add a `header`, `main` and `footer` to your page.
2. (easy) Put your links in a `nav`.
3. (medium) Group content into two `section` elements, each with a heading.
4. (medium) Add a "skip to content" link at the top.
5. (medium) Write down the heading outline of your page and check no levels are skipped.
6. (hard) Make a blog-style page with three `article` elements.
7. (hard) Use an `aside` for a "Did you know?" box.
8. (hard) Explain, in two sentences, why `nav` is better than a `div` of links.

## Check yourself

1. How many `main` elements should a page have?
2. What does a skip link do?
3. What is the difference between block and inline?
4. When should you use `div`?

<details><summary>Answers</summary>

1. One.
2. Lets keyboard users jump past the menu to the main content.
3. Block elements start a new line; inline sit inside a line of text.
4. When no more meaningful element fits.

</details>

---
Previous: [Pictures and media](03-pictures-and-media.md) | [Back to the course](README.md) | Next: [Your first CSS](05-your-first-css.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
