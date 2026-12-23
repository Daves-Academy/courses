# C#

C# (say "C sharp") is used for Windows apps, websites and Unity games. Like Java, it checks your types before the program runs.

## Set up

1. Install the .NET SDK from [dotnet.microsoft.com](https://dotnet.microsoft.com/download).
2. In a terminal, run `dotnet new console -n Practice`, then `cd Practice`.
3. Replace everything in `Program.cs` with a program from below and run `dotnet run`.

## 1. Your first program

Each statement ends with `;`. `Console.WriteLine` shows a line.

```csharp
using System;
using System.Collections.Generic;

Console.WriteLine("Hello, Sam!");
Console.WriteLine(2 + 3);
Console.WriteLine("2 + 3");
```

Try it:

- Change the name and add a second line of output.
- Print a small picture made of symbols.

## 2. Variables

`int` is a whole number, `double` has a decimal point, `bool` is true or false and `string` is text. `const` can't change. A `$` before the quote lets you put values in `{ }`.

```csharp
using System;
using System.Collections.Generic;

string name = "Sam";
int score = 17;
double price = 2.5;
const int Lives = 3;
score += 3;
Console.WriteLine($"{name} has {score} points and {Lives} lives");
Console.WriteLine(score / 6);
Console.WriteLine(score % 6);
Console.WriteLine(price * 4);
```

Try it:

- Add a variable for a level and print it.
- Work out how many whole weeks and spare days are in 100 days.

## 3. Reading what someone types

`Console.ReadLine` gives text. `int.TryParse` turns it into a number and tells you if it couldn't.

```csharp
using System;
using System.Collections.Generic;

Console.Write("How old is your character? ");
string text = Console.ReadLine() ?? "";
if (int.TryParse(text, out int age))
{
    Console.WriteLine($"Next year: {age + 1}");
}
else
{
    Console.WriteLine("That was not a whole number.");
}
```

Try it:

- Type something that isn't a number and see what happens.
- Ask for two numbers and print the total.

## 4. Decisions

`==` compares, and works for text too. `&&` means and, `||` means or.

```csharp
using System;
using System.Collections.Generic;

int mark = 72;
string word = "yes";
if (mark >= 80)
{
    Console.WriteLine("A");
}
else if (mark >= 65)
{
    Console.WriteLine("B");
}
else
{
    Console.WriteLine("C");
}
if (word == "yes" && mark > 50)
{
    Console.WriteLine("Passed and happy");
}
```

Try it:

- Add a grade D.
- Say whether a number is odd or even.

## 5. Loops

`for` repeats a set number of times. `while` repeats as long as something is true.

```csharp
using System;
using System.Collections.Generic;

for (int i = 1; i <= 3; i++)
{
    Console.WriteLine($"Round {i}");
}
int lives = 3;
while (lives > 0)
{
    Console.WriteLine($"Lives left: {lives}");
    lives--;
}
```

Try it:

- Print the 7 times table.
- Add up the numbers from 1 to 100.

## 6. Lists

A `List` can grow. Positions start at 0.

```csharp
using System;
using System.Collections.Generic;

var games = new List<string> { "chess", "tag" };
games.Add("maze");
Console.WriteLine(games[0]);
Console.WriteLine(games.Count);
foreach (string game in games)
{
    Console.WriteLine($"I like {game}");
}
```

Try it:

- Add two more items and print the last one.
- Find the biggest number without a ready-made function.

## 7. Functions

A method is a named job with typed inputs and an output. `void` means it gives nothing back.

```csharp
using System;
using System.Collections.Generic;

Console.WriteLine(Area(4, 3));
Greet("Ria");

static int Area(int width, int height)
{
    return width * height;
}

static void Greet(string name)
{
    Console.WriteLine($"Hello, {name}");
}
```

Try it:

- Write a function that doubles a number.
- Write one that says if a number is even.

## 8. Your own types

A class holds data and actions. `private set` means only the class can change the value.

```csharp
using System;
using System.Collections.Generic;

var sam = new Player("Sam");
sam.Hit(30);
Console.WriteLine($"{sam.Name} {sam.Health}");

class Player
{
    public string Name { get; }
    public int Health { get; private set; } = 100;

    public Player(string name)
    {
        Name = name;
    }

    public void Hit(int damage)
    {
        Health -= damage;
    }
}
```

Try it:

- Make a second object and change only one of them.
- Stop health going below zero.

## 9. A small quiz

This uses everything above. `?? ""` covers the case where there's no input at all.

```csharp
using System;
using System.Collections.Generic;

string[] questions = { "What is 2 + 3?", "What colour is grass?" };
string[] answers = { "5", "green" };
int score = 0;
for (int i = 0; i < questions.Length; i++)
{
    Console.WriteLine(questions[i]);
    string reply = (Console.ReadLine() ?? "").Trim().ToLower();
    if (reply == answers[i])
    {
        score++;
    }
}
Console.WriteLine($"You scored {score} out of {questions.Length}");
```

Try it:

- Add three questions.
- Show the score as a percentage.

## When it won't run

Read the first error, not the last. Go to the line number it gives, and check that line and the one above for a missing bracket, quote or semicolon.

[Back to the courses](../README.md)
