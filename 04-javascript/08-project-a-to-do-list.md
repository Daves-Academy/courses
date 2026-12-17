# Lesson 8: Project: a to-do list

Put it together. The list stays after a refresh, because it is saved in **localStorage**.

```html
<h1>To-do</h1>
<form id="form">
  <label for="task">New task</label>
  <input id="task" required>
  <button>Add</button>
</form>
<ul id="list"></ul>
<script>
  let tasks = JSON.parse(localStorage.getItem("tasks") || "[]");
  const list = document.querySelector("#list");

  function show() {
    list.textContent = "";
    tasks.forEach((text, i) => {
      const li = document.createElement("li");
      li.textContent = text + " ";
      const done = document.createElement("button");
      done.textContent = "Done";
      done.addEventListener("click", () => {
        tasks.splice(i, 1);
        save();
      });
      li.append(done);
      list.append(li);
    });
  }

  function save() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
    show();
  }

  document.querySelector("#form").addEventListener("submit", (event) => {
    event.preventDefault();
    const input = document.querySelector("#task");
    const text = input.value.trim();
    if (text) {
      tasks.push(text);
      input.value = "";
      save();
    }
  });
  show();
</script>
```
Don't save passwords or private details in localStorage.

## Your tasks
- **Start here:** add some tasks, refresh the page and check they are still there.
- **Build it:** stop empty or space-only tasks (it already does, so test it).
- **Challenge:** add a "Clear all" button.

Next: [Fetching data](09-fetching-data.md)
