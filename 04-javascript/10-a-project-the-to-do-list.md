# Lesson 10: A project: the to-do list

This lesson puts everything together. Your list stays after a refresh because it is saved in **localStorage**.

```html
<h1>To-do</h1>
<form id="form">
  <label for="task">New task</label>
  <input id="task" required>
  <button>Add</button>
</form>
<ul id="list"></ul>
<script>
  let tasks = [];
  try {
    tasks = JSON.parse(localStorage.getItem("tasks") || "[]");
  } catch {
    tasks = [];
  }
  const list = document.querySelector("#list");

  function save() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
    show();
  }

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

#### How it works
1. `tasks` is an array loaded from storage when the page opens. `try`/`catch` protects against damaged data.
2. `show()` rebuilds the list from the array, so the page always matches the data.
3. `save()` writes the array and redraws.
4. The form ignores empty or space-only text.

Don't save passwords or private details in `localStorage`. Anyone using the same browser can read it.

## Watch out
- Changing the page but not the saved data, so a refresh loses it.
- Trusting stored data blindly. Always handle bad or missing data.
- Using `innerHTML` for task text.
- Not trimming input, which lets space-only tasks in.

## Try these

1. (easy) Add tasks, refresh the page and check they remain.
2. (easy) Try adding an empty task and a space-only task.
3. (medium) Add a "Clear all" button.
4. (medium) Stop the same task being added twice.
5. (hard) Let each task be ticked as done instead of removed, and save that state too.
6. (hard) Show how many tasks are left, updated each time.

## Check yourself

1. Where is `localStorage` data kept?
2. Why does `show()` rebuild the whole list?
3. Why `try`/`catch` around `JSON.parse`?
4. Should you keep passwords in `localStorage`?

<details><summary>Answers</summary>

1. In the user's browser, on their computer.
2. So the page always matches the saved data.
3. The stored text might be damaged.
4. No, others using the browser can read it.

</details>

---
Previous: [Events](09-events.md) | [Back to the course](README.md) | Next: [Fetching data](11-fetching-data.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
