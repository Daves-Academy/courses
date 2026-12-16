# Rust: first steps

Rust is fast and catches many mistakes before the program runs.

## Set up
1. Install Rust from [rust-lang.org](https://www.rust-lang.org/tools/install). On Windows, accept the C++ build tools if asked.
2. In a terminal, run `cargo new first_app`, then `cd first_app`.
3. Replace everything in `src/main.rs` with the code below, then run `cargo run`.

## Your first program
```rust
fn main() {
    let name = "Sam";
    let score = 7;

    println!("Hello, {name}!");

    if score >= 5 {
        println!("Great score!");
    }

    for number in 1..=3 {
        println!("{number}");
    }
}
```

## What it does
- It stores a name and a score in **variables**.
- An **`if`** shows a message only when the score is high enough.
- A **loop** counts from 1 to 3.
- Variables can't change unless you write `let mut`.

## Your tasks
- **Start here:** change the name and run it again.
- **Build it:** give the player three more points and add a new message for a high score.
- **Challenge:** count down from 5 to 1, then show `Go!`.

Stuck? Read the first error message, note its line number, and check spelling, brackets and punctuation there.
