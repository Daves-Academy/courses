# Lesson 6: Layout with flexbox

**Flexbox** puts items in a row and lets them share space.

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
Put your cards inside `<div class="row">`. They wrap onto new lines when the screen is narrow.

## Your tasks
- **Start here:** put your three cards in a row.
- **Build it:** add a header with a menu of links.
- **Challenge:** centre something in the middle of the page.

Next: [Works on phones](07-works-on-phones.md)
