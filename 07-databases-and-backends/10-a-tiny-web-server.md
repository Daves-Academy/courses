# Lesson 10: A tiny web server

A **server** is a program that waits for requests and sends answers. When you open a web page, your browser sends a **request** and the server sends back a **response**. A request has a **method** (`GET` to read, `POST` to send data) and a **path** such as `/notes`.

This server uses only Python's built-in tools. Run it, then open `http://127.0.0.1:8000/` in your browser. Stop it with `Ctrl` + `C`.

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
- `127.0.0.1` means "this computer only". Nobody else can connect. That is the safe choice while learning.
- `do_GET` runs for every GET request.
- `200` is the status code for "OK". `404` means not found. `500` means the server broke.

#### Status codes
| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | created |
| 400 | the request was bad |
| 404 | not found |
| 500 | server error |

#### Different pages for different paths
```python
from http.server import BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            text = "Home"
        elif self.path == "/about":
            text = "About this server"
        else:
            self.send_error(404)
            return
        body = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
```

#### Don't expose it
Don't change `127.0.0.1` to `0.0.0.0` or put the server on the internet until you've done the security course. This basic server has none of the protections a real one needs.

## Watch out
- Forgetting `Content-Length` or `end_headers()`.
- Changing the address to `0.0.0.0` and exposing the server to the network.
- Not stopping the old server, so the port is already in use. Close it with `Ctrl` + `C`.
- Sending text without encoding it to bytes.

## Try these

1. (easy) Run the server and open the address.
2. (easy) Change the message and restart it.
3. (medium) Add an `/about` page and a 404 for anything else.
4. (medium) Show the current time on one path.
5. (medium) Print each request path in the terminal.
6. (hard) Look at the request in your browser's Network tab (`F12`) and find the status code.
7. (hard) Explain what 404 and 500 mean.
8. (hard) Explain why `127.0.0.1` is the safe choice while learning.

## Check yourself

1. What is a request?
2. What does status code 404 mean?
3. What does `127.0.0.1` mean?
4. What is `GET` for?

<details><summary>Answers</summary>

1. A message from a client, such as your browser, asking a server for something.
2. Not found.
3. This computer only.
4. Reading data.

</details>

---
Previous: [SQL inside Python](09-sql-inside-python.md) | [Back to the course](README.md) | Next: [An API with a database](11-an-api-with-a-database.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
