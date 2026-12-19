# Lesson 5: Your first CSS

**CSS** (Cascading Style Sheets) controls how a page looks. Save this as `style.css` in the same folder as `index.html`, and add this line inside `<head>`:

```html
<link rel="stylesheet" href="style.css">
```

```css
body {
  font-family: system-ui, sans-serif;
  line-height: 1.5;
  color: #1c1c1c;
  background: #ffffff;
}

h1 {
  color: #1f5c3d;
}
```
Each **rule** has a **selector** (what to change) and **declarations** (`property: value;`) inside `{ }`.

#### Selectors
```css
p { margin-bottom: 1rem; }        /* all paragraphs */
.note { background: #fff8d6; }    /* class="note" */
#intro { font-size: 1.25rem; }    /* id="intro" */
nav a { text-decoration: none; }  /* links inside nav */
a:hover { text-decoration: underline; }
```
Use a **class** for things you reuse, and an `id` for one-off targets. Classes are the everyday tool.

#### Colours and units
Colours: names (`tomato`), hex (`#1f5c3d`) or `rgb()` and `hsl()`.

Sizes: `px` is a fixed number of pixels. `rem` scales with the user's text size, so prefer it for text and spacing. `%` is a share of the parent.

#### Text
```css
h1 {
  font-size: 2.5rem;
  text-align: center;
  letter-spacing: 0.02em;
}
```

#### Contrast
Text needs enough contrast against its background, or many people can't read it. Aim for a ratio of at least 4.5 to 1 for normal text. Dark grey on white works. Light grey on white does not. Test with a contrast checker website.

#### Cascade and specificity
When rules clash, the more specific selector wins, then the later one. Keep selectors simple (mostly classes) so you aren't fighting it.

#### Comments
```css
/* A CSS comment */
```

## Watch out
- Forgetting the semicolon at the end of a declaration.
- Misspelling a property, which makes it silently ignored.
- Light text on a light background.
- Fixing font sizes in `px`, so users who set bigger text can't enlarge it.

## Try these

1. (easy) Link a stylesheet and change the heading colour.
2. (easy) Change the page background and text colour, keeping them easy to read.
3. (medium) Give a class `note` a pale background and use it on two paragraphs.
4. (medium) Remove the underline from links, then add it back on hover.
5. (medium) Centre the main heading and change its font size using `rem`.
6. (hard) Test your colours with a contrast checker and write down the ratio.
7. (hard) Make a rule that applies only to links inside the `nav`.
8. (hard) Cause two rules to clash, then find out which wins and why.

## Check yourself

1. What are the two parts of a CSS rule?
2. Why use `rem` for text?
3. What minimum contrast ratio should normal text have?
4. What symbol marks a class selector?

<details><summary>Answers</summary>

1. A selector and the declarations in `{ }`.
2. It scales with the user's chosen text size.
3. 4.5 to 1.
4. A full stop, as in `.note`.

</details>

---
Previous: [Page structure](04-page-structure.md) | [Back to the course](README.md) | Next: [The box model](06-the-box-model.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
