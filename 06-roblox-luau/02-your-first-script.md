# Lesson 2: Your first script

Scripts are written in **Luau**, a language based on Lua. They make your game do things.

#### Adding a script
In the Explorer, hover over **ServerScriptService**, click the `+`, and choose **Script**. A script opens with `print("Hello world!")` in it. Change it:

```lua
print("Hello, Roblox!")
warn("This is a warning")
```
Press **Play** and look in **Output**. `print` shows normal text, and `warn` shows a yellow warning.

#### The kinds of script
| Kind | Runs where | Put it in |
|---|---|---|
| **Script** | on the server | `ServerScriptService` or inside a part |
| **LocalScript** | on one player's device | `StarterPlayerScripts`, `StarterGui`, etc. |
| **ModuleScript** | where it's required | shared code you load with `require` |

A normal **Script** runs on the **server**, the computer that runs the game for everyone. You'll use that for most of this course.

#### Comments
```lua
-- this is a comment
--[[ this is a
     longer comment ]]
```

#### Errors
```text
ServerScriptService.Script:2: attempt to call a nil value
```
The message names the script and the line number. Click it in Output to jump to the line.

## Watch out
- Putting a Script somewhere it doesn't run, such as in `Lighting`.
- Not looking at the Output window.
- Editing the script while playing and losing changes.
- Misspelling `print` (capital letters matter).

## Try these

1. (easy) Make the script above and find its message in Output.
2. (easy) Change the message and run it again.
3. (medium) Print three lines about your game idea.
4. (medium) Make a `warn` and compare how it looks.
5. (medium) Add a comment above each line.
6. (hard) Make an error on purpose (misspell `print`), then read it and fix it.
7. (hard) Find out what a LocalScript is for, and write one sentence about it.
8. (hard) Explain why a normal Script is "on the server".

## Check yourself

1. Where do you put most scripts you write at first?
2. What does `warn` do?
3. What runs on the server, a Script or a LocalScript?
4. How do you start a comment?

<details><summary>Answers</summary>

1. `ServerScriptService`.
2. Shows a yellow warning in Output.
3. A Script.
4. With two dashes: `--`.

</details>

---
Previous: [Meet Roblox Studio](01-meet-roblox-studio.md) | [Back to the course](README.md) | Next: [Variables and decisions](03-variables-and-decisions.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
