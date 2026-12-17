# Lesson 13: Classes and objects

## What you'll learn
- Make your own types with classes.
- Use `__init__`, attributes and methods.
- Create several objects from one class.
- Understand inheritance.

## Learn

A **class** is a plan for making **objects**. Each object keeps its own data (**attributes**) and can do things (**methods**).

```python
class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5

    def feed(self):
        self.hunger = max(0, self.hunger - 2)

    def describe(self):
        return f"{self.name} has hunger {self.hunger}"

cat = Pet("Miso")
dog = Pet("Rex")
cat.feed()
print(cat.describe())
print(dog.describe())
```
`__init__` runs when you make an object. `self` means "this object". Every method needs it as its first parameter.

#### Protecting your data
A method can check a change before it happens:

```python
class BankAccount:
    def __init__(self):
        self.balance = 0

    def add(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount

    def take(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

account = BankAccount()
account.add(10)
print(account.take(20), account.balance)
```

#### Printing objects
Add `__str__` to say how an object should look when printed:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

print(Point(3, 4))
```

#### Inheritance
A class can build on another:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof"

print(Dog("Rex").speak())
```
`Dog` gets everything from `Animal` and replaces `speak`.

#### When to use classes
Use one when you have several things with the same kind of data and actions, like players, pets or accounts. For small scripts, functions are enough.

## Common mistakes
- Forgetting `self` as the first parameter of a method.
- Forgetting `self.` before an attribute, so you make a local variable instead.
- Writing `Pet` (the class) when you meant `Pet("Miso")` (an object).
- Making a huge class for a job a function could do.

## Practice
Do them in order. [S] is start here, [B] is build it and [C] is challenge. Try each one yourself before you look for help.

1. [S] Make a second pet and feed only one. Print both.
2. [S] Add a `play` method to `Pet` that raises hunger by 1.
3. [B] Write a `Rectangle` class with `width`, `height` and an `area` method.
4. [B] Write a `Counter` class with `add` and `reset` methods.
5. [B] Add a `__str__` method to `Pet`, then print a pet directly.
6. [C] Write a `Player` class with health. A `hit(damage)` method lowers health but never below 0, and `is_alive()` returns a boolean.
7. [C] Make a `Cat` class that inherits from `Animal` and says "Meow".
8. [C] Write a `Stack` class with `push`, `pop` and `is_empty` methods, using a list inside it.

## Quick check
1. What is a class?
2. What does `self` mean?
3. What does `__init__` do?
4. What does inheritance let a class do?

<details><summary>Answers</summary>

1. A plan for making objects.
2. The object the method is working on.
3. Runs when an object is created, to set it up.
4. Reuse and change everything from another class.

</details>

Next: [Debugging and testing](14-debugging-and-testing.md)
