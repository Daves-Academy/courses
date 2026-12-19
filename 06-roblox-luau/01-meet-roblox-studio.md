# Lesson 1: Meet Roblox Studio

**Roblox Studio** is the free tool for making Roblox games, which Roblox calls **experiences**. Download it from [create.roblox.com](https://create.roblox.com/) and sign in with your Roblox account. Roblox has its own age and safety rules, so check them and ask a parent or guardian if you're under 18.

These lessons were written from how Roblox worked when they were made, and they were **not tested inside Studio**. Roblox changes often. If something doesn't match, check [create.roblox.com/docs](https://create.roblox.com/docs) and tell us so we can fix the lesson.

#### Making a place
Open Studio and choose a **Baseplate** template. This gives you a flat grey ground to build on. A **place** is one world. An **experience** is the game that people find on Roblox, which can contain several places.

#### The windows
Open them from the **View** tab if you can't see them.

| Window | What it shows |
|---|---|
| **Explorer** | everything in your game, as a tree |
| **Properties** | the settings of whatever you've selected |
| **Output** | messages from your scripts, and errors |
| **Toolbox** | ready-made models and assets (check where they come from) |

Keep **Output** open all the time. It's where errors appear.

#### Parts
Everything in the 3D world is built from **Parts**: blocks, spheres, wedges and cylinders. In the **Home** tab, click **Part**, then use the **Move**, **Scale** and **Rotate** tools to shape it. In **Properties**, change its `Color`, `Material`, `Size` and `Anchored`.

An **Anchored** part stays still. A part that isn't anchored falls and moves with physics.

#### Testing
- **Play** runs the game in Studio, with you as a player.
- **Stop** goes back to editing. **Changes you make while playing are lost when you stop**, so always stop before you edit.

#### The tree
The Explorer lists the important services you'll use: `Workspace` (the 3D world), `Players`, `ServerScriptService`, `ReplicatedStorage`, `StarterGui`. You'll meet them one by one.

## Watch out
- Editing the game while it's running, then losing the changes.
- Forgetting to anchor a part, so it falls through the world.
- Closing the Output window.
- Adding Toolbox models without checking them. Some contain scripts you don't want.

## Try these

1. (easy) Make a Baseplate and press Play, then Stop.
2. (easy) Open Explorer, Properties and Output.
3. (medium) Add a Part, change its colour and size, and anchor it.
4. (medium) Press Play, move around, walk into your part, and explain what you notice.
5. (medium) Unanchor the part and press Play. What happens?
6. (hard) Build a small house from parts, with at least five parts.
7. (hard) Find the `Workspace` and `Players` services in the Explorer.
8. (hard) Write down two Toolbox risks and how you would check an asset.

## Check yourself

1. Where do script errors appear?
2. What does Anchored do?
3. What happens to changes you make while the game is running?
4. What is a Part?

<details><summary>Answers</summary>

1. In the Output window.
2. Keeps a part still so physics doesn't move it.
3. They are lost when you stop.
4. A basic building block of the 3D world.

</details>

---
[Back to the course](README.md) | Next: [Your first script](02-your-first-script.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
