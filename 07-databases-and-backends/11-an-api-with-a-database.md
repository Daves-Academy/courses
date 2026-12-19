# Lesson 11: An API with a database

An **API** is a way for programs to talk to your server. It usually sends and receives **JSON**. This one reads notes from a database.

```python server
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
db.execute("INSERT INTO notes (text) VALUES (?)", ("Hello",))
db.commit()

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/notes":
            self.reply(404, {"error": "not found"})
            return
        rows = db.execute("SELECT id, text FROM notes ORDER BY id").fetchall()
        self.reply(200, [{"id": r[0], "text": r[1]} for r in rows])

    def do_POST(self):
        if self.path != "/notes":
            self.reply(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        if length > 1000:
            self.reply(400, {"error": "too big"})
            return
        try:
            data = json.loads(self.rfile.read(length))
            text = str(data["text"]).strip()
        except (ValueError, KeyError, TypeError):
            self.reply(400, {"error": "send JSON like {\"text\": \"hi\"}"})
            return
        if not text or len(text) > 200:
            self.reply(400, {"error": "text must be 1 to 200 characters"})
            return
        db.execute("INSERT INTO notes (text) VALUES (?)", (text,))
        db.commit()
        self.reply(201, {"ok": True})

HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
```
Open `http://127.0.0.1:8000/notes` for the notes, in JSON.

#### Sending a POST
From a second terminal (PowerShell):

```text
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/notes -ContentType "application/json" -Body '{"text":"Learn APIs"}'
```
Or from a web page you wrote with `fetch` (Course 4). Then open `/notes` again.

#### What the server checks
- The path is one it knows.
- The body isn't huge.
- The JSON is valid and has a `text`.
- The text isn't empty or too long.
- The database command uses a placeholder.

**Never trust what arrives.** Each check turns a possible crash or attack into a clear error.

#### Where the data goes
Because this uses `:memory:`, notes vanish when the server stops. Use a file such as `notes.db` to keep them.

## Watch out
- Trusting the size or shape of the request.
- Returning 200 for errors, so clients can't tell something failed.
- Forgetting that browsers on other websites could try to send requests to a local server.
- Storing data without limits.

## Try these

1. (easy) Run the server and open `/notes`.
2. (easy) Send a POST and look at `/notes` again.
3. (medium) Try sending an empty note and read the error.
4. (medium) Try sending a note of 500 characters and read the error.
5. (medium) Change `:memory:` to a file name and check the notes survive a restart.
6. (hard) Add a `DELETE /notes/1` route that removes a note (check the id is a number first).
7. (hard) Add a limit of 50 notes in total.
8. (hard) Write down every check this server does and why.

## Check yourself

1. What does status 201 mean?
2. Why check the length of a POST body?
3. Why return 400 for bad input?
4. Why use a placeholder in the `INSERT`?

<details><summary>Answers</summary>

1. Created.
2. A huge body could use up memory and crash the server.
3. So the client knows the request was wrong, not the server.
4. So typed text can't change the SQL command.

</details>

---
Previous: [A tiny web server](10-a-tiny-web-server.md) | [Back to the course](README.md) | Next: [Keeping data safe, and your final project](12-keeping-data-safe-and-your-final-project.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
