# Java: first steps

Java is used for Android apps, business software and Minecraft Java Edition mods.

## Set up
1. Install a JDK from [adoptium.net](https://adoptium.net/).
2. Save the code below as `Main.java` in a new folder.
3. Open a terminal in that folder and run `java Main.java`.

## Your first program
```java
public class Main {
    public static void main(String[] args) {
        String name = "Sam";
        int score = 7;

        System.out.println("Hello, " + name + "!");

        if (score >= 5) {
            System.out.println("Great score!");
        }

        for (int number = 1; number <= 3; number++) {
            System.out.println(number);
        }
    }
}
```

## What it does
- It stores a name and a score in **variables**.
- An **`if`** shows a message only when the score is high enough.
- A **loop** counts from 1 to 3.
- Java code lives in a **class**, and the program starts at `main`.

## Your tasks
- **Start here:** change the name and run it again.
- **Build it:** give the player three more points and add a new message for a high score.
- **Challenge:** count down from 5 to 1, then show `Go!`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
