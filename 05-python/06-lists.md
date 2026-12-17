# Lesson 6: Lists

## What you'll learn
- Store many values in a list.
- Read, change, add and remove items.
- Loop through a list.
- Use slices and common list tools.

## Learn

A **list** holds several values in order, in square brackets.

```python
games = ["chess", "tag", "snake"]
print(games)
print(len(games))
```

#### Position (index)
Each item has a number, starting at **0**. A negative number counts from the end.

```python
print(games[0])    # chess
print(games[2])    # snake
print(games[-1])   # snake (the last one)
```
Asking for a position that doesn't exist gives an `IndexError`.

#### Changing a list
```python
games.append("maze")        # add to the end
games.insert(0, "go")       # add at a position
games[1] = "checkers"       # replace
games.remove("tag")         # remove by value
last = games.pop()          # remove and give back the last one
print(games, last)
```

#### Looping through a list
```python
for game in games:
    print(f"I like {game}")

for number, game in enumerate(games, 1):
    print(number, game)
```

#### Slices and tools
```python
numbers = [5, 3, 9, 1]
print(numbers[1:3])         # [3, 9]
print(sum(numbers), min(numbers), max(numbers))
print(sorted(numbers))      # a new, sorted list
numbers.sort()              # sorts the list itself
print(3 in numbers)         # True
```
A slice `[1:3]` starts at 1 and stops before 3.

#### Making lists
```python
squares = [n * n for n in range(1, 6)]
print(squares)
```
This is called a **list comprehension**. It builds a list in one line.

## Common mistakes
- Counting from 1 instead of 0. The first item is `[0]`.
- Using `games[len(games)]`. That is one past the end; use `[-1]`.
- Removing items from a list while looping over it, which skips items.
- Assuming `sorted(x)` changes `x`. It gives a new list. `x.sort()` changes it.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Make a list of five foods and print the first and the last.
2. [S] Add a food to the end and print how many there are now.
3. [B] Ask for three names, store them in a list and print each one on its own line.
4. [B] Print the biggest and smallest number in `[4, 19, 7, 2]`, without `max` or `min`.
5. [B] Take a list of numbers and print only the ones above 10.
6. [C] Reverse a list without using `reverse` or `[::-1]`.
7. [C] Given `[3, 1, 3, 2, 1, 3]`, build a new list with the duplicates removed, keeping the order.
8. [C] Make a list of the squares of the even numbers from 1 to 20, using a list comprehension.

## Quick check
1. What is the position of the first item?
2. What does `games[-1]` give?
3. What is the difference between `sorted(x)` and `x.sort()`?
4. What does `numbers[1:3]` give?

<details><summary>Answers</summary>

1. 0
2. The last item.
3. `sorted` gives a new list; `sort` changes the original.
4. The items at positions 1 and 2.

</details>

Next: [Functions](07-functions.md)
