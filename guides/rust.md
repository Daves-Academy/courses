# Rust

Rust is fast, and its compiler catches many mistakes before the program runs. It can feel fussy at first. The error messages are long but they usually say how to fix the problem.

## Set up

1. Install Rust from [rust-lang.org](https://www.rust-lang.org/tools/install). On Windows, accept the C++ build tools if asked.
2. Run `cargo new practice`, then `cd practice`.
3. Replace everything in `src/main.rs` with a program from below and run `cargo run`.

## 1. Your first program

The program starts at `main`. The `!` means `println!` is a macro, which you can treat like a function for now.

```rust
fn main() {
    println!("Hello, Sam!");
    println!("{}", 2 + 3);
    println!("2 + 3");
}
```

Try it:

- Change the name and add a second line of output.
- Print a small picture made of symbols.

## 2. Variables

Variables can't change unless you write `mut`. Rust works out most types. `i32` is a whole number and `f64` has a decimal point.

```rust
fn main() {
    let name = "Sam";
    let mut score: i32 = 17;
    let price = 2.5;
    const LIVES: u32 = 3;
    score += 3;
    println!("{name} has {score} points and {LIVES} lives");
    println!("{}", score / 6);
    println!("{}", score % 6);
    println!("{}", price * 4.0);
}
```

Try it:

- Add a variable for a level and print it.
- Work out how many whole weeks and spare days are in 100 days.

## 3. Reading what someone types

Read a line into a `String`, then `parse` it. `match` makes you handle the case where it isn't a number.

```rust
fn main() {
    println!("How old is your character?");
    let mut line = String::new();
    std::io::stdin().read_line(&mut line).expect("could not read");
    match line.trim().parse::<u32>() {
        Ok(age) => println!("Next year: {}", age + 1),
        Err(_) => println!("That was not a whole number."),
    }
}
```

Try it:

- Type something that isn't a number and see what happens.
- Ask for two numbers and print the total.

## 4. Decisions

No brackets round the test. `&&` means and, `||` means or. `match` is handy for checking one value against several.

```rust
fn main() {
    let mark = 72;
    if mark >= 80 {
        println!("A");
    } else if mark >= 65 {
        println!("B");
    } else {
        println!("C");
    }
    match mark / 10 {
        7..=10 => println!("Great"),
        5 | 6 => println!("Fine"),
        _ => println!("Keep going"),
    }
}
```

Try it:

- Add a grade D.
- Say whether a number is odd or even.

## 5. Loops

`for` walks through a range. `1..=3` includes 3, while `1..3` stops at 2.

```rust
fn main() {
    for i in 1..=3 {
        println!("Round {i}");
    }
    let mut lives = 3;
    while lives > 0 {
        println!("Lives left: {lives}");
        lives -= 1;
    }
}
```

Try it:

- Print the 7 times table.
- Add up the numbers from 1 to 100.

## 6. Lists

A `Vec` can grow. The `&` in the loop borrows the list, so you can still use it afterwards.

```rust
fn main() {
    let mut games = vec!["chess", "tag"];
    games.push("maze");
    println!("{}", games[0]);
    println!("{}", games.len());
    for game in &games {
        println!("I like {game}");
    }
}
```

Try it:

- Add two more items and print the last one.
- Find the biggest number without a ready-made function.

## 7. Functions

Give a type to each input and to the result. A last line with no `;` is what the function returns.

```rust
fn area(width: u32, height: u32) -> u32 {
    width * height
}

fn greet(name: &str) {
    println!("Hello, {name}");
}

fn main() {
    println!("{}", area(4, 3));
    greet("Ria");
}
```

Try it:

- Write a function that doubles a number.
- Write one that says if a number is even.

## 8. Your own types

A `struct` holds data and `impl` adds actions. `saturating_sub` stops at zero.

```rust
struct Player {
    name: String,
    health: u32,
}

impl Player {
    fn hit(&mut self, damage: u32) {
        self.health = self.health.saturating_sub(damage);
    }
}

fn main() {
    let mut sam = Player { name: String::from("Sam"), health: 100 };
    sam.hit(30);
    println!("{} {}", sam.name, sam.health);
}
```

Try it:

- Make a second object and change only one of them.
- Stop health going below zero.

## 9. A small quiz

This uses everything above.

```rust
fn main() {
    let quiz = [("What is 2 + 3?", "5"), ("What colour is grass?", "green")];
    let mut score = 0;
    for (question, answer) in quiz {
        println!("{question}");
        let mut line = String::new();
        std::io::stdin().read_line(&mut line).expect("could not read");
        if line.trim().to_lowercase() == answer {
            score += 1;
        }
    }
    println!("You scored {score} out of {}", quiz.len());
}
```

Try it:

- Add three questions.
- Show the score as a percentage.

## When it won't run

Read the first error, not the last. Go to the line number it gives, and check that line and the one above for a missing bracket, quote or semicolon.

[Back to the courses](../README.md)
