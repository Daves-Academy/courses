# C++

C++ is a fast language used for game engines and software close to the hardware. It gives you a lot of control, so it also lets you make more mistakes.

These programs haven't been compiled or tested yet. If one doesn't work, please [say so](https://github.com/Daves-Academy/courses/issues).

## Set up

1. On Windows, install [Visual Studio Community](https://visualstudio.microsoft.com/) with **Desktop development with C++**.
2. Make a **Console App** and replace the code with a program from below.
3. Press `Ctrl` + `F5`.

## 1. Your first program

`#include` brings in ready-made tools. `std::cout` shows things, and `\n` ends the line.

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, Sam!\n";
    std::cout << 2 + 3 << "\n";
    std::cout << "2 + 3\n";
}
```

Try it:

- Change the name and add a second line of output.
- Print a small picture made of symbols.

## 2. Variables

`int` is a whole number, `double` has a decimal point, `bool` is true or false and `std::string` is text. `const` can't change.

```cpp
#include <iostream>
#include <string>

int main() {
    std::string name = "Sam";
    int score = 17;
    double price = 2.5;
    const int lives = 3;
    score += 3;
    std::cout << name << " has " << score << " points and " << lives << " lives\n";
    std::cout << score / 6 << "\n";
    std::cout << score % 6 << "\n";
    std::cout << price * 4 << "\n";
}
```

Try it:

- Add a variable for a level and print it.
- Work out how many whole weeks and spare days are in 100 days.

## 3. Reading what someone types

`std::cin >>` reads a value. If it isn't a number, the test is false.

```cpp
#include <iostream>

int main() {
    int age = 0;
    std::cout << "How old is your character? ";
    if (std::cin >> age) {
        std::cout << "Next year: " << age + 1 << "\n";
    } else {
        std::cout << "That was not a whole number.\n";
    }
}
```

Try it:

- Type something that isn't a number and see what happens.
- Ask for two numbers and print the total.

## 4. Decisions

`==` compares and `=` stores. `&&` means and, `||` means or.

```cpp
#include <iostream>

int main() {
    int mark = 72;
    if (mark >= 80) {
        std::cout << "A\n";
    } else if (mark >= 65) {
        std::cout << "B\n";
    } else {
        std::cout << "C\n";
    }
    if (mark > 50 && mark < 90) {
        std::cout << "Solid\n";
    }
}
```

Try it:

- Add a grade D.
- Say whether a number is odd or even.

## 5. Loops

`for` repeats a set number of times. `while` repeats as long as something is true.

```cpp
#include <iostream>

int main() {
    for (int i = 1; i <= 3; i++) {
        std::cout << "Round " << i << "\n";
    }
    int lives = 3;
    while (lives > 0) {
        std::cout << "Lives left: " << lives << "\n";
        lives--;
    }
}
```

Try it:

- Print the 7 times table.
- Add up the numbers from 1 to 100.

## 6. Lists

A `std::vector` can grow. Positions start at 0, and going past the end is a serious bug that C++ may not report.

```cpp
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> games = {"chess", "tag"};
    games.push_back("maze");
    std::cout << games[0] << "\n";
    std::cout << games.size() << "\n";
    for (const std::string& game : games) {
        std::cout << "I like " << game << "\n";
    }
}
```

Try it:

- Add two more items and print the last one.
- Find the biggest number without a ready-made function.

## 7. Functions

Write a function above `main`. `void` means it gives nothing back.

```cpp
#include <iostream>
#include <string>

int area(int width, int height) {
    return width * height;
}

void greet(const std::string& name) {
    std::cout << "Hello, " << name << "\n";
}

int main() {
    std::cout << area(4, 3) << "\n";
    greet("Ria");
}
```

Try it:

- Write a function that doubles a number.
- Write one that says if a number is even.

## 8. Your own types

A class holds data and actions. Things under `private` can only be changed by the class.

```cpp
#include <iostream>
#include <string>

class Player {
public:
    std::string name;

    explicit Player(const std::string& n) : name(n) {}

    void hit(int damage) { health_ -= damage; }

    int health() const { return health_; }

private:
    int health_ = 100;
};

int main() {
    Player sam("Sam");
    sam.hit(30);
    std::cout << sam.name << " " << sam.health() << "\n";
}
```

Try it:

- Make a second object and change only one of them.
- Stop health going below zero.

## 9. A small quiz

This uses everything above.

```cpp
#include <iostream>
#include <string>

int main() {
    const std::string questions[] = {"What is 2 + 3?", "What colour is grass?"};
    const std::string answers[] = {"5", "green"};
    int score = 0;
    for (int i = 0; i < 2; i++) {
        std::cout << questions[i] << "\n";
        std::string reply;
        std::getline(std::cin, reply);
        if (reply == answers[i]) {
            score++;
        }
    }
    std::cout << "You scored " << score << " out of 2\n";
}
```

Try it:

- Add three questions.
- Show the score as a percentage.

## When it won't run

Read the first error, not the last. Go to the line number it gives, and check that line and the one above for a missing bracket, quote or semicolon.

[Back to the courses](../README.md)
