# Lesson 7: Layout with flexbox and grid

#### Flexbox
Flexbox lays items out in a line and shares space between them. Put the items inside a container and turn on flex:

```html
<div class="row">
  <div class="card">One</div>
  <div class="card">Two</div>
  <div class="card">Three</div>
</div>
```
```css
.row {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.row .card {
  flex: 1 1 14rem;
}
```
`gap` adds space between items. `flex: 1 1 14rem` means "grow, shrink, start at 14rem". `flex-wrap: wrap` lets items drop onto new lines when there isn't room.

#### Alignment
```css
.menu {
  display: flex;
  justify-content: space-between; /* along the row */
  align-items: center;            /* across the row */
}
```
To centre something both ways: `display: flex; justify-content: center; align-items: center;`.

#### Direction
`flex-direction: column;` stacks items. A common pattern is a column on phones and a row on larger screens.

#### Grid
**Grid** is for layouts in rows and columns.

```css
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(12rem, 1fr));
  gap: 1rem;
}
```
This makes as many 12rem-or-wider columns as fit, with no media queries needed.

#### Which to use
Use **flexbox** for one line of things (a menu, a row of buttons) and **grid** for a two-dimensional layout (a gallery, a page layout).

```css
.layout {
  display: grid;
  grid-template-columns: 1fr 3fr;
  gap: 1rem;
}
```
This makes a narrow sidebar and a wide main area.

#### Order and reading
Don't use CSS to change the visual order so much that it no longer matches the HTML order, because keyboard and screen reader users follow the HTML order.

## Watch out
- Putting `display: flex` on the items instead of the container.
- Forgetting `flex-wrap`, so items squash on phones.
- Mixing up `justify-content` (along) and `align-items` (across).
- Reordering items visually so the tab order feels random.

## Try these

1. (easy) Put three cards in a row with flexbox.
2. (easy) Add a `gap` between them.
3. (medium) Make a menu with the logo on the left and the links on the right.
4. (medium) Centre a box in the middle of the page, both ways.
5. (medium) Make a gallery of six items using grid with `auto-fit`.
6. (hard) Make a page layout with a header, a sidebar and a main area using grid.
7. (hard) Make cards stack in a column on small screens, and sit in a row on large ones.
8. (hard) Compare flexbox and grid and write when you would choose each.

## Check yourself

1. What does `gap` do?
2. What does `flex-wrap: wrap` do?
3. Which axis does `justify-content` control in a row?
4. When is grid better than flexbox?

<details><summary>Answers</summary>

1. Adds space between flex or grid items.
2. Lets items move onto a new line when there isn't room.
3. Along the row (horizontal).
4. For layouts with rows and columns.

</details>

---
Previous: [The box model](06-the-box-model.md) | [Back to the course](README.md) | Next: [Pages that work on every screen](08-pages-that-work-on-every-screen.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
