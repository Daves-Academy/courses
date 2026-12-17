# Lesson 1: JavaScript in a page

**JavaScript** makes web pages do things. It goes in a `<script>` tag, or in a separate file. Save this as `index.html` and open it.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>JavaScript</title>
</head>
<body>
  <h1 id="title">Hello</h1>
  <script>
    console.log("The page loaded");
    document.getElementById("title").textContent = "Hello from JavaScript";
  </script>
</body>
</html>
```
Open the console with `F12` and look at the **Console** tab to see `console.log` messages and errors.

## Your tasks
- **Start here:** change the heading text from the script.
- **Build it:** log three messages.
- **Challenge:** move the script above the `<h1>` and see the error. Why does it happen?

Next: [Values and variables](02-values-and-variables.md)
