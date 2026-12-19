# Lesson 8: Screens and text (GUI)

A **GUI** (graphical user interface) is what's drawn on a player's screen: scores, buttons, menus.

#### Making a label
1. In Explorer, hover over **StarterGui**, click `+` and add a **ScreenGui**.
2. Inside it, add a **TextLabel**.
3. In Properties, change `Text`, `TextSize`, `Position`, `Size` and `BackgroundColor3`.

Anything in `StarterGui` is copied to each player when they join.

#### A button that does something
Inside the ScreenGui, add a **TextButton** called `HelloButton`, and a **LocalScript** inside the button:

```lua
local button = script.Parent

button.Activated:Connect(function()
	button.Text = "Clicked!"
end)
```
Use `Activated` (not `MouseButton1Click`) because it also works on touch screens and controllers.

#### Showing the player's coins
A LocalScript inside the TextLabel:

```lua
local Players = game:GetService("Players")
local label = script.Parent
local player = Players.LocalPlayer

local coins = player:WaitForChild("leaderstats"):WaitForChild("Coins")

local function update()
	label.Text = "Coins: " .. coins.Value
end

update()
coins.Changed:Connect(update)
```
`Players.LocalPlayer` is the player on this device. A LocalScript can read the score, but changing it here would only change that player's own screen.

#### Design for everyone
- Make text big enough to read on a phone.
- Use strong contrast.
- Don't rely on colour alone.
- Keep buttons large enough to tap.
- Leave room at the screen's edges.

#### Client and server
The GUI is on the **client**. Changing a score or giving an item must be asked of the **server** (next lesson), because the client can't be trusted.

## Watch out
- Putting a LocalScript somewhere it doesn't run (in `Workspace`).
- Trying to change the score from the GUI script.
- Tiny text that can't be read on a phone.
- Not testing on a small screen.

## Try these

1. (easy) Make a TextLabel that says your game's name.
2. (easy) Change its size, colour and position.
3. (medium) Make a button that changes its own text when tapped.
4. (medium) Show the player's coins on the screen and watch it change as you collect coins.
5. (medium) Test the layout in Studio's device emulator for a phone.
6. (hard) Make a message that appears for three seconds, then hides.
7. (hard) Make the label's text colour change when coins reach 10.
8. (hard) List four things that make a GUI easy to use for everyone.

## Check yourself

1. Where do GUIs for players go?
2. Which script type changes a player's own screen?
3. Why use `Activated` for buttons?
4. Can a LocalScript safely give a player coins?

<details><summary>Answers</summary>

1. In `StarterGui`, which is copied to each player.
2. A LocalScript.
3. It works with mouse, touch and controllers.
4. No, the server must do that.

</details>

---
Previous: [Tables, scores and the leaderboard](07-tables-scores-and-the-leaderboard.md) | [Back to the course](README.md) | Next: [Server, client and cheaters](09-server-client-and-cheaters.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
