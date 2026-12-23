# Java

Java runs Android apps, a lot of business software and Minecraft Java Edition mods. It's strict: you say what type everything is, and it checks before the program runs.

## Set up

1. Install a JDK from [adoptium.net](https://adoptium.net/).
2. Make a folder and save each program as `Main.java`.
3. Open a terminal in that folder and run `java Main.java`.

## 1. Your first program

Code goes in a **class**, and the program starts at `main`. Every statement ends with `;`.

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Sam!");
        System.out.println(2 + 3);
        System.out.println("2 + 3");
    }
}
```

Try it:

- Change the name and add a second line of output.
- Print a small picture made of symbols.

## 2. Variables

`int` is a whole number, `double` has a decimal point, `boolean` is true or false and `String` is text. `final` means it can't change. Dividing two `int`s drops the remainder, and `%` gives it.

```java
public class Main {
    public static void main(String[] args) {
        String name = "Sam";
        int score = 17;
        double price = 2.5;
        final int LIVES = 3;
        score = score + 3;
        System.out.println(name + " has " + score + " points and " + LIVES + " lives");
        System.out.println(score / 6);
        System.out.println(score % 6);
        System.out.println(price * 4);
    }
}
```

Try it:

- Add a variable for a level and print it.
- Work out how many whole weeks and spare days are in 100 days.

## 3. Reading what someone types

A `Scanner` reads the keyboard. Text has to be turned into a number with `Integer.parseInt`, which fails if it isn't one, so catch that.

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("How old is your character? ");
        try {
            int age = Integer.parseInt(in.nextLine().trim());
            System.out.println("Next year: " + (age + 1));
        } catch (NumberFormatException e) {
            System.out.println("That was not a whole number.");
        }
    }
}
```

Try it:

- Type something that isn't a number and see what happens.
- Ask for two numbers and print the total.

## 4. Decisions

Compare numbers with `==`, `<`, `>=` and so on. Compare text with `.equals`, not `==`. `&&` means and, `||` means or.

```java
public class Main {
    public static void main(String[] args) {
        int mark = 72;
        String word = "yes";
        if (mark >= 80) {
            System.out.println("A");
        } else if (mark >= 65) {
            System.out.println("B");
        } else {
            System.out.println("C");
        }
        if (word.equals("yes") && mark > 50) {
            System.out.println("Passed and happy");
        }
    }
}
```

Try it:

- Add a grade D.
- Say whether a number is odd or even.

## 5. Loops

`for` repeats a set number of times. `while` repeats as long as something is true, so something inside has to change.

```java
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println("Round " + i);
        }
        int lives = 3;
        while (lives > 0) {
            System.out.println("Lives left: " + lives);
            lives--;
        }
    }
}
```

Try it:

- Print the 7 times table.
- Add up the numbers from 1 to 100.

## 6. Lists

An `ArrayList` can grow. Positions start at 0.

```java
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> games = new ArrayList<>();
        games.add("chess");
        games.add("tag");
        System.out.println(games.get(0));
        System.out.println(games.size());
        for (String game : games) {
            System.out.println("I like " + game);
        }
    }
}
```

Try it:

- Add two more items and print the last one.
- Find the biggest number without a ready-made function.

## 7. Functions

A method is a named job. Say what type it takes and what type it gives back.

```java
public class Main {
    static int area(int width, int height) {
        return width * height;
    }

    static void greet(String name) {
        System.out.println("Hello, " + name);
    }

    public static void main(String[] args) {
        System.out.println(area(4, 3));
        greet("Ria");
    }
}
```

Try it:

- Write a function that doubles a number.
- Write one that says if a number is even.

## 8. Your own types

A class of your own holds data and the things you can do with it. `private` stops other code changing it by accident.

```java
public class Main {
    static class Player {
        final String name;
        private int health = 100;

        Player(String name) {
            this.name = name;
        }

        void hit(int damage) {
            health -= damage;
        }

        int health() {
            return health;
        }
    }

    public static void main(String[] args) {
        Player sam = new Player("Sam");
        sam.hit(30);
        System.out.println(sam.name + " " + sam.health());
    }
}
```

Try it:

- Make a second object and change only one of them.
- Stop health going below zero.

## 9. A small quiz

This uses everything above. `hasNextLine` stops it crashing if the input ends.

```java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        String[] questions = {"What is 2 + 3?", "What colour is grass?"};
        String[] answers = {"5", "green"};
        Scanner in = new Scanner(System.in);
        int score = 0;
        for (int i = 0; i < questions.length; i++) {
            System.out.println(questions[i]);
            String reply = in.hasNextLine() ? in.nextLine().trim() : "";
            if (reply.equalsIgnoreCase(answers[i])) {
                score++;
            }
        }
        System.out.println("You scored " + score + " out of " + questions.length);
    }
}
```

Try it:

- Add three questions.
- Show the score as a percentage.

## When it won't run

Read the first error, not the last. Go to the line number it gives, and check that line and the one above for a missing bracket, quote or semicolon.

[Back to the courses](../README.md)
