# Lesson 1: Your first web page

A web page is just a text file. **HTML** (HyperText Markup Language) describes what is on the page: headings, paragraphs, pictures and links. It doesn't decide how things look (that's CSS) or make things happen (that's JavaScript).

#### What you need
A **plain text editor** such as [VS Code](https://code.visualstudio.com/) and a browser. Don't use a word processor like Word, because it adds hidden formatting.

#### The basic page
Create a folder called `mysite`. Inside it, make a file called `index.html` with this inside, then double-click it to open it in your browser.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My first page</title>
</head>
<body>
  <h1>Hello, web!</h1>
  <p>This is my first page.</p>
</body>
</html>
```
- `<!DOCTYPE html>` tells the browser this is modern HTML.
- `<html lang="en">` wraps everything, and says the language (this helps screen readers).
- `<head>` holds information about the page. `<title>` is the text on the browser tab.
- `<meta charset="utf-8">` lets the page show accents and emoji correctly.
- The `viewport` line makes the page behave on phones.
- `<body>` is everything you can see.

#### Tags and elements
Most things use an **opening tag** `<p>` and a **closing tag** `</p>`. Together with what's inside, they're called an **element**. Some elements have no closing tag, such as `<img>` and `<br>`.

#### Headings and paragraphs
`<h1>` is the main heading. Use one `h1` per page, then `h2` for sections and `h3` inside those. Pick headings for their meaning, not their size.

#### Comments
```html
<!-- This is a note to myself. The browser ignores it. -->
```

#### Refreshing
After each change, save the file and refresh the browser (`F5`).

## Watch out
- Saving the file as `index.html.txt`. Turn on file extensions to check.
- Forgetting a closing tag, so the rest of the page looks wrong.
- Using headings to make text big, instead of to show structure.
- Leaving out `<meta charset>`, which can turn accents into odd symbols.

## Try these

1. (easy) Make the page and open it in your browser.
2. (easy) Change the heading and the paragraph, save, and refresh.
3. (medium) Add three paragraphs about something you like, with an `h2` heading above each.
4. (medium) Add a comment above one paragraph, and check you can't see it on the page.
5. (hard) Delete one `</p>` and see what happens. Put it back.
6. (hard) Change `lang="en"` to another language and `<title>`, and find out where the title shows.

## Check yourself

1. What does HTML describe?
2. What does `<title>` do?
3. How many `h1` headings should a page have?
4. Which tag needs no closing tag?

<details><summary>Answers</summary>

1. What is on a page, such as headings, text, pictures and links.
2. Sets the text shown on the browser tab.
3. One.
4. For example `<img>` or `<br>`.

</details>

---
[Back to the course](README.md) | Next: [Text, lists and links](02-text-lists-and-links.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
