# Lesson 8: Pages that work on every screen

People use phones, tablets, laptops and big monitors, with different text sizes and colour settings. A good page copes with all of them.

#### The viewport tag
Put this line in `<head>`. Without it phones show a tiny zoomed-out page:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

#### Fluid by default
Use relative units (`rem`, `%`, `fr`) and `max-width`, and let items wrap. Most layouts then work with no special code.

#### Media queries
Add rules that apply only at certain sizes. Start with the phone layout, and add changes for larger screens:

```css
.layout {
  display: grid;
  gap: 1rem;
}

@media (min-width: 45rem) {
  .layout {
    grid-template-columns: 1fr 3fr;
  }
}
```
This is called **mobile first**.

#### Dark mode
```css
:root {
  --bg: #ffffff;
  --text: #1c1c1c;
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg: #101418;
    --text: #f1f1f1;
  }
}

body {
  background: var(--bg);
  color: var(--text);
}
```
`--bg` is a **custom property** (a CSS variable). Changing it in one place changes the whole site.

#### Reduced motion
If you add animation, respect people who turn it off:

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation: none !important;
    transition: none !important;
  }
}
```

#### Big text and zoom
Don't block zooming. Check that the page works at 200 percent zoom and with the browser's text size increased.

#### Testing
Press `F12`, click the phone icon (device toolbar), and try different sizes. Also try on a real phone if you can.

## Watch out
- Fixed widths that cause sideways scrolling on phones.
- Forgetting the viewport tag.
- Tiny tap targets. Make buttons at least about 44 pixels high.
- Blocking zoom with `user-scalable=no`.

## Try these

1. (easy) Open your page in the device toolbar at phone width.
2. (easy) Check there is no sideways scrolling at 320 pixels wide.
3. (medium) Make a two-column layout that stacks on phones with a media query.
4. (medium) Add dark mode using custom properties.
5. (medium) Zoom to 200 percent and fix anything that breaks.
6. (hard) Make the menu links big enough to tap easily.
7. (hard) Add a `prefers-reduced-motion` rule for a simple animation.
8. (hard) Test your page at three widths and write down one problem at each.

## Check yourself

1. What does `min-width` in a media query mean?
2. What does "mobile first" mean?
3. What is a CSS custom property?
4. Why not block zoom?

<details><summary>Answers</summary>

1. The rules apply at that width and wider.
2. Write the phone layout first, then add changes for larger screens.
3. A variable, written `--name` and used with `var(--name)`.
4. Many people need to enlarge the page to read it.

</details>

---
Previous: [Layout with flexbox and grid](07-layout-with-flexbox-and-grid.md) | [Back to the course](README.md) | Next: [Forms and accessibility](09-forms-and-accessibility.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
