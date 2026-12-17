# Lesson 9: Working with text

## What you'll learn
- Slice and search strings.
- Split, join and replace text.
- Check what kind of characters a string holds.
- Format output neatly.

## Learn

A string is a sequence of characters, so many list ideas work on it.

#### Positions and slices
```python
word = "Python"
print(word[0], word[-1])
print(word[1:4])      # yth
print(word[::-1])     # nohtyP (reversed)
print(len(word))
```
Strings **can't be changed** once made. Every method gives a new string.

#### Searching and testing
```python
text = "Learn Python the fun way"
print("Python" in text)
print(text.find("fun"))
print(text.startswith("Learn"))
print(text.count("n"))
print("123".isdigit(), "abc".isalpha())
```
`find` gives `-1` if the text isn't there.

#### Splitting and joining
```python
words = "one two three".split()
print(words)
print("-".join(words))
print("a,b,c".split(","))
```

#### Replacing
```python
print("I like cats".replace("cats", "dogs"))
```

#### Formatting
```python
name = "Sam"
score = 9.5
print(f"{name:>10}|{score:6.2f}|")
print(f"{1000000:,}")
```
`>10` pads to ten characters on the right-hand side. `:,` adds commas.

#### Going through letters
```python
for letter in "hi!":
    print(letter)
```

## Common mistakes
- Trying to change one letter: `word[0] = "J"` is an error. Build a new string.
- Forgetting `find` returns `-1` for "not found", which is also a valid-looking number.
- Confusing `split()` (a list out) with `join` (a string out).
- Forgetting that capitals matter when searching.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Print the first and last letter of your name.
2. [S] Print your name backwards.
3. [B] Ask for a sentence and print how many words it has.
4. [B] Ask for a word and say whether it is a palindrome (reads the same both ways).
5. [B] Replace every space in a sentence with a dash.
6. [C] Count the vowels and consonants in a sentence.
7. [C] Write a function that turns `hello world` into `Hello World` without using `.title()`.
8. [C] Write a simple Caesar cipher that shifts each letter forward by 3, wrapping `z` round to `c`, and leaves other characters alone.

## Quick check
1. What does `"Python"[1:4]` give?
2. Can you change one letter of a string in place?
3. What does `"a b".split()` give?
4. What does `find` give when the text isn't there?

<details><summary>Answers</summary>

1. `yth`
2. No, strings can't be changed.
3. `["a", "b"]`
4. `-1`

</details>

Next: [Handling errors](10-handling-errors.md)
