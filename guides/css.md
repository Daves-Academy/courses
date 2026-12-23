# CSS: first steps

This is the short version. The [web pages course](../03-web-pages/README.md) goes much further.

CSS controls how a web page looks: colours, sizes and layout. Do the [HTML guide](html.md) first.

## Set up
1. In the same folder as `index.html`, save the code below as `style.css`.
2. Refresh the page in your browser.

## Your first program
```css
body {
  font-family: system-ui, sans-serif;
  max-width: 40rem;
  margin: 2rem auto;
  padding: 0 1rem;
  color: #1c1c1c;
  background: #ffffff;
}

h1 {
  color: #1f5c3d;
}

a:focus-visible {
  outline: 3px solid #b35c00;
}
```

## What it does
- Each rule picks something on the page, then sets how it looks.
- `max-width` keeps lines short enough to read.
- `focus-visible` shows keyboard users where they are.

## Your tasks
- **Start here:** change the heading colour, keeping it easy to read.
- **Build it:** style the list and the links.
- **Challenge:** add a dark mode with `@media (prefers-color-scheme: dark)`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
