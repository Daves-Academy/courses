# Lesson 8: An API with a database

An **API** is a way for programs to talk to your server. This one sends JSON, which is a common data format, and reads from a database.

```python server
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT)")
db.execute("INSERT INTO notes (text) VALUES (?)", ("Hello",))
db.commit()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/notes":
            self.send_error(404)
            return
        rows = db.execute("SELECT id, text FROM notes").fetchall()
        body = json.dumps([{"id": r[0], "text": r[1]} for r in rows]).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
```
Open `http://127.0.0.1:8000/notes`.

## Your tasks
- **Start here:** run it and read the JSON.
- **Build it:** add a second note in the code.
- **Challenge:** look up how to read data sent in a `POST` request, then plan how you would add notes.

Next: [Keeping data safe](09-keeping-data-safe.md)
