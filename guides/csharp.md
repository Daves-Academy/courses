# C#: first steps

C# (say "C sharp") is used for Windows apps, websites and Unity games.

## Set up
1. Install the .NET SDK from [dotnet.microsoft.com](https://dotnet.microsoft.com/download).
2. In a terminal, run `dotnet new console -n FirstApp`, then `cd FirstApp`.
3. Replace everything in `Program.cs` with the code below, then run `dotnet run`.

## Your first program
```csharp
string name = "Sam";
int score = 7;

Console.WriteLine($"Hello, {name}!");

if (score >= 5)
{
    Console.WriteLine("Great score!");
}

for (int number = 1; number <= 3; number++)
{
    Console.WriteLine(number);
}
```

## What it does
- It stores a name and a score in **variables**.
- An **`if`** shows a message only when the score is high enough.
- A **loop** counts from 1 to 3.
- `string` holds text and `int` holds a whole number. Lines end with `;`.

## Your tasks
- **Start here:** change the name and run it again.
- **Build it:** give the player three more points and add a new message for a high score.
- **Challenge:** count down from 5 to 1, then show `Go!`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
