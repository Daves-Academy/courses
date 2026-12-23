# HTML: first steps

This is the short version. The [web pages course](../03-web-pages/README.md) goes much further.

HTML describes what is on a web page, such as headings, text, links and pictures. It isn't a programming language.

## Set up
1. Open a plain text editor, such as Notepad or [VS Code](https://code.visualstudio.com/).
2. Save the code below as `index.html`.
3. Double-click the file to open it in your browser. Refresh after each change.

## Your first program
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My first page</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Hello, I'm Sam</h1>
  <p>I am learning to build web pages.</p>
  <ul>
    <li>Games</li>
    <li>Music</li>
  </ul>
  <a href="https://developer.mozilla.org/">Learn more about the web</a>
</body>
</html>
```

## What it does
- Words in `< >` are **tags**. Most come in pairs that open and close.
- `h1` is the main heading, `p` is a paragraph and `ul` is a list.
- It looks for `style.css`, which you make in the CSS guide.

## Your tasks
- **Start here:** change the name and add one list item.
- **Build it:** add a picture with `<img>`, with `alt` text that describes it.
- **Challenge:** make a second page and link the two.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
