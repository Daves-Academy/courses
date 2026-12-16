# Lesson 12: Classes and objects

A **class** is a plan for making **objects**. Each object keeps its own data, and its functions are called **methods**. `self` means this object.

```python
class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5

    def feed(self):
        self.hunger = max(0, self.hunger - 2)

cat = Pet("Miso")
cat.feed()
print(cat.name, cat.hunger)
```

## Your tasks
- **Start here:** make a second pet.
- **Build it:** add a `play` method that raises hunger.
- **Challenge:** make a `BankAccount` class that refuses to go below zero.

Next: [Final project](13-final-project.md)
