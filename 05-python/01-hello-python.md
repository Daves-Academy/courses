# Lesson 1: Hello, Python

**Python** is a programming language. A **program** is a list of instructions that the computer follows from top to bottom, one at a time, exactly as written. Python is popular because it reads almost like English, so it's a good first language. It's used for games, websites, data and automation.

#### Setting up
1. Get Python 3 from [python.org](https://www.python.org/downloads/). On Windows this now installs the **Python install manager** (also in the Microsoft Store). Follow its questions, and say yes if it offers to add Python to your PATH. Older installers have an **Add python.exe to PATH** box: tick it. IDLE comes with Python.
2. Open **IDLE**, which came with it. Choose **File**, then **New File**, and save it as `lesson1.py`.
3. Type your code, then press `F5` to run it. The result appears in the other window, called the **shell**.

#### print
`print` shows something on the screen. The text inside the brackets goes in quote marks.

```python
print("Hello, world!")
print("I am learning Python.")
print(2 + 3)
print("2 + 3")
```
The last two lines look alike but behave differently. `2 + 3` without quotes is a sum, so Python works it out. `"2 + 3"` with quotes is text, so Python shows it unchanged. This difference matters in every lesson that follows.

You can print several things with commas, which puts a space between them:

```python
print("Score:", 10)
print("Tom", "and", "Ria")
```

#### Comments
A line starting with `#` is a **comment**. Python ignores it. Use comments to explain why, not to repeat what the code says.

```python
# Show a greeting
print("Hi!")  # a comment can also go after code
```

#### Special characters
Inside text, `\n` starts a new line and `\t` adds a tab. A quote mark inside text needs care: use the other kind of quote around it, or put `\` in front.

```python
print("Line one\nLine two")
print('She said "hello"')
print("It's fine")
print("A backslash: \\")
```

#### Reading an error
When something is wrong, Python stops and writes an error. Read the **last line** first. It names the problem, and the line above it shows where.

```text
  File "lesson1.py", line 1
    print("Hello)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```
This one says the text was never closed. You forgot the second quote mark.

## Watch out
- Forgetting the closing quote or bracket. Every opening one needs a partner.
- Writing `Print` with a capital letter. Python cares about capitals: it must be `print`.
- Using curly "smart" quotes from a document. Use straight quotes `"`.

## Try these

1. (easy) Run the first example. Then change the text and run it again.
2. (easy) Print your nickname and your favourite food on two lines.
3. (medium) Print a small picture using at least five `print` lines (a house or a face made of symbols).
4. (medium) Print `5 * 4` as a sum, and print `"5 * 4"` as text. Write one sentence on why they differ.
5. (medium) Print one sentence that contains both a double quote and an apostrophe, such as: She said "it's mine".
6. (hard) Use a single `print` and `\n` to show three lines.
7. (hard) Make an error on purpose by deleting a closing bracket. Read the message, then fix it.
8. (hard) Find out what `print("a", "b", sep="-")` does, then use `end=""` to print two `print` calls on the same line.

## Check yourself

1. What does `print(3 + 4)` show?
2. What does `print("3 + 4")` show?
3. Which character starts a comment?
4. Which line of an error message do you read first?

<details><summary>Answers</summary>

1. `7`
2. `3 + 4`
3. `#`
4. The last line.

</details>

---
[Back to the course](README.md) | Next: [Variables and input](02-variables-and-input.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
