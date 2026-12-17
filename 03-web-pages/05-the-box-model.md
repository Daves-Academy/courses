# Lesson 5: The box model

Every element is a box: **content**, then **padding**, **border** and **margin**.

```css
.card {
  max-width: 24rem;
  padding: 1rem;
  border: 2px solid #1f5c3d;
  border-radius: 0.5rem;
  margin: 1rem auto;
}
```
Use it in HTML as `<div class="card">...</div>`. A `.` before a name picks everything with that class.

## Your tasks
- **Start here:** make a card with a heading and a paragraph in it.
- **Build it:** make three cards.
- **Challenge:** add `box-sizing: border-box;` to `*` and see what changes.

Next: [Layout with flexbox](06-layout-with-flexbox.md)
