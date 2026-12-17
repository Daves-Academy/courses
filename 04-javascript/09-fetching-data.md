# Lesson 9: Fetching data

Pages can ask a server for data. `fetch` does it, and `await` waits for the answer.

```js
async function loadJoke() {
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
loadJoke();
```
Always handle failure. Networks go down. Only call servers you trust, and never put secret keys in code a browser can read.

## Your tasks
- **Start here:** run it and read the message in the console.
- **Build it:** replace the address with one from a free public data service you find.
- **Challenge:** show the result on the page instead of the console.

Next: [Finding and fixing bugs](10-finding-and-fixing-bugs.md)
