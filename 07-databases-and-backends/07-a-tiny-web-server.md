# Lesson 7: A tiny web server

A **server** waits for requests and sends back answers. This one uses only Python's built-in tools. Run it, then open `http://127.0.0.1:8000/` in your browser. Stop it with `Ctrl` + `C`.

```python server
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"Hello from my server!"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
```
`127.0.0.1` means "this computer", so only you can reach it. That is the safe choice while you learn.

## Your tasks
- **Start here:** run it and open the address.
- **Build it:** change the message.
- **Challenge:** show the current time using `datetime`.

Next: [An API with a database](08-an-api-with-a-database.md)
