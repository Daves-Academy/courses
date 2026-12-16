# C++: first steps

C++ is a fast language used for game engines and software close to the hardware.

## Set up
1. On Windows, install [Visual Studio Community](https://visualstudio.microsoft.com/) with **Desktop development with C++**.
2. Create a **Console App** and replace the code with the code below.
3. Press `Ctrl` + `F5` to run.

## Your first program
```cpp
#include <iostream>
#include <string>

int main() {
    std::string name = "Sam";
    int score = 7;

    std::cout << "Hello, " << name << "!\n";

    if (score >= 5) {
        std::cout << "Great score!\n";
    }

    for (int number = 1; number <= 3; number++) {
        std::cout << number << "\n";
    }
}
```

## What it does
- It stores a name and a score in **variables**.
- An **`if`** shows a message only when the score is high enough.
- A **loop** counts from 1 to 3.
- `#include` brings in ready-made tools. `std::cout` shows text.

## Your tasks
- **Start here:** change the name and run it again.
- **Build it:** give the player three more points and add a new message for a high score.
- **Challenge:** count down from 5 to 1, then show `Go!`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
