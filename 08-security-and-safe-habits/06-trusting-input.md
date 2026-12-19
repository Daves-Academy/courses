# Lesson 6: Trusting input

Anything that comes from outside your program is **untrusted input**: what a user types, a file, a web request, even data from another website. It might be empty, huge, in another language, or written to cause harm. Good programs check it before using it.

#### Check, then use
```python
def clean_name(text):
    name = (text or "").strip()
    if not name:
        raise ValueError("Please type a name.")
    if len(name) > 40:
        raise ValueError("That name is too long.")
    return name

for test in ["Sam", "   ", "x" * 100, "Zoe \U0001F600"]:
    try:
        print(clean_name(test))
    except ValueError as error:
        print("Rejected:", error)
```
Decide what's allowed and refuse the rest ("allow-list") rather than trying to list everything bad.

#### What to check
- **Empty or space-only**.
- **Length**: too long can crash a program or fill a disk.
- **Type**: a number really is a number (`int()` in a `try`).
- **Range**: age between 1 and 120.
- **Format**: an email contains an `@`, a date is a real date.
- **Odd characters**: emoji, accents, right-to-left text, very long unbroken words.

#### Show typed text safely
If you put typed text into a web page as HTML, someone can type `<script>...</script>`, and it runs in other people's browsers. This is **cross-site scripting** (XSS). Fix it by always showing typed text as plain text:

```html
<p id="out"></p>
<script>
  const typed = "<img src=x onerror=alert(1)>";
  document.querySelector("#out").textContent = typed;
</script>
```
`textContent` shows it as plain characters. `innerHTML` would run it.

#### Check on the server
Browser checks (such as `required`) help users, but attackers skip the browser. The **server must check everything again**.

#### Files and paths
If a user chooses a file name, they could type `../../secret.txt` to escape your folder. Don't use user text directly in file paths. Use the file's id and look up the real name yourself.

#### Test it badly
Try empty input, a 10,000-character input, emoji, quotes and angle brackets, and double-clicking the button.

## Watch out
- Checking only in the browser.
- Assuming input is the type you expect.
- Putting typed text into HTML with `innerHTML`.
- Building file paths from what a user typed.

## Try these

1. (easy) Run the `clean_name` example and read what each test does.
2. (easy) Add a test with just a tab character.
3. (medium) Also refuse names containing `<` or `>`.
4. (medium) Write `clean_age(text)` that returns a number from 1 to 120 or raises an error.
5. (medium) Write `clean_email(text)` that checks for exactly one `@` and a dot after it.
6. (hard) Show typed text safely on a page using `textContent`.
7. (hard) Explain why a "required" box in HTML isn't real protection.
8. (hard) Explain how `../` could be used against a file download feature.

## Check yourself

1. What is untrusted input?
2. Why must the server check input too?
3. What does `textContent` do that `innerHTML` doesn't?
4. What is an allow-list?

<details><summary>Answers</summary>

1. Anything that comes from outside your program.
2. Attackers can skip the browser's checks.
3. Shows text as plain characters instead of running it as HTML.
4. Deciding what is permitted and refusing everything else.

</details>

---
Previous: [Storing passwords properly](05-storing-passwords-properly.md) | [Back to the course](README.md) | Next: [SQL injection](07-sql-injection.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
