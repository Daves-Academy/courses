# Lesson 7: Works on phones

Many people use phones. The `viewport` line in your HTML already helps. Use `rem` and `max-width` instead of fixed pixels, and `@media` for extra rules on small screens.

```css
img {
  max-width: 100%;
  height: auto;
}

@media (max-width: 40rem) {
  .row {
    flex-direction: column;
  }
}

@media (prefers-color-scheme: dark) {
  body { background: #101418; color: #f1f1f1; }
}
```

## Your tasks
- **Start here:** make your browser window narrow and watch the page.
- **Build it:** add dark mode and switch your computer to dark mode.
- **Challenge:** test in your browser's phone view (press `F12` and click the phone icon).

Next: [Forms](08-forms.md)
