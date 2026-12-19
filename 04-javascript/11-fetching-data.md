# Lesson 11: Fetching data

Web pages can ask other computers for data. The request goes over the network, so it takes time. JavaScript doesn't stop and wait. It uses **promises** and `async`/`await` to carry on and come back when the answer arrives.

```js
async function loadData() {
  try {
    const response = await fetch("https://example.com/data.json");
    if (!response.ok) {
      throw new Error("Server said " + response.status);
    }
    const data = await response.json();
    console.log(data);
  } catch (error) {
    console.log("Could not load:", error.message);
  }
}
loadData();
```
- `fetch` starts the request.
- `await` pauses *this function* until the answer arrives.
- `response.ok` is false for errors like 404.
- `catch` handles network failure and thrown errors.

#### Showing it on the page
```html
<ul id="out"></ul>
<script>
  async function show() {
    try {
      const response = await fetch("data.json");
      const items = await response.json();
      for (const item of items) {
        const li = document.createElement("li");
        li.textContent = item.name;
        document.querySelector("#out").append(li);
      }
    } catch {
      document.querySelector("#out").textContent = "Could not load the list.";
    }
  }
  show();
</script>
```
Opening a page by double-clicking can block `fetch` of local files. Run a tiny server instead: `python -m http.server` in the folder, then open `http://localhost:8000`.

#### Safety
- Only call servers you trust.
- Never put a secret key in code that runs in the browser. Everyone can read it.
- Treat data from a server as untrusted too: show it with `textContent`.
- Show the user something when it fails. Networks go down.

#### Waiting
```js
function wait(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
async function demo() {
  console.log("start");
  await wait(500);
  console.log("half a second later");
}
demo();
```

## Watch out
- Forgetting `await`, so you get a promise instead of data.
- Not checking `response.ok`.
- Having no `catch`, so failure is silent.
- Putting a secret API key in browser code.

## Try these

1. (easy) Run the `wait` example and watch the console.
2. (easy) Make a `data.json` file with a list of names, and fetch it.
3. (medium) Show the names from `data.json` on the page as a list.
4. (medium) Show a "Loading..." message first, then replace it with the data.
5. (hard) Show an error message when the file is missing.
6. (hard) Explain why a secret key can't safely live in browser code.

## Check yourself

1. What does `await` do?
2. What does `response.ok` tell you?
3. Why use `catch` with `fetch`?
4. Can you hide a key in browser code?

<details><summary>Answers</summary>

1. Pauses that function until the promise has an answer.
2. Whether the server answered with a success status.
3. To handle network failures and errors.
4. No, anyone can read it.

</details>

---
Previous: [A project: the to-do list](10-a-project-the-to-do-list.md) | [Back to the course](README.md) | Next: [Debugging and testing](12-debugging-and-testing.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
