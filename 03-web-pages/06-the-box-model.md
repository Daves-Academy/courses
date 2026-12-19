# Lesson 6: The box model

Every element is a rectangle with layers, from the inside out: **content**, **padding** (space inside), **border**, and **margin** (space outside).

```css
.card {
  max-width: 24rem;
  padding: 1rem;
  border: 2px solid #1f5c3d;
  border-radius: 0.5rem;
  margin: 1rem auto;
}
```
Use it in HTML as `<div class="card">...</div>`.

#### Shorthand
```css
.box {
  margin: 1rem;           /* all four sides */
  margin: 1rem 2rem;      /* top and bottom, then left and right */
  margin: 1rem 2rem 3rem 4rem; /* top, right, bottom, left (clockwise) */
  padding-left: 1rem;     /* one side */
}
```

#### Width, and the border-box fix
By default, padding and border are *added* to the width, which makes sums awkward. Fix it for the whole site:

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```
Now `width` includes the padding and border.

#### Centring a block
A block with a width and `margin: 0 auto` is centred horizontally.

#### max-width, not width
```css
img {
  max-width: 100%;
  height: auto;
}
.page {
  max-width: 40rem;
  margin: 0 auto;
  padding: 0 1rem;
}
```
`max-width` lets the box shrink on small screens, while `width` can force sideways scrolling.

#### Inspecting
Right-click any element and choose **Inspect**. The browser shows the box model diagram for it. This is the best way to find out why something is the size it is.

## Watch out
- Forgetting that padding adds to the width without `border-box`.
- Using a fixed `width` that is bigger than a phone screen.
- Not realising vertical margins between blocks can merge.
- Putting `margin: auto` on an element with no width.

## Try these

1. (easy) Make a `.card` and use it on one paragraph.
2. (easy) Use the browser's Inspect tool to read the padding and margin of the card.
3. (medium) Make three cards with different borders.
4. (medium) Add `box-sizing: border-box` and see what changes.
5. (medium) Make a `.page` wrapper that is 40rem wide at most and centred.
6. (hard) Make a button-style link with padding, a border radius and a background.
7. (hard) Make an image that never overflows its container.
8. (hard) Explain in your own words the difference between padding and margin.

## Check yourself

1. What are the box layers from the inside out?
2. What does `box-sizing: border-box` do?
3. Why prefer `max-width` to `width`?
4. How do you centre a block horizontally?

<details><summary>Answers</summary>

1. Content, padding, border, margin.
2. Makes the width include the padding and border.
3. The box can shrink on small screens.
4. Give it a width and use `margin: 0 auto`.

</details>

---
Previous: [Your first CSS](05-your-first-css.md) | [Back to the course](README.md) | Next: [Layout with flexbox and grid](07-layout-with-flexbox-and-grid.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
