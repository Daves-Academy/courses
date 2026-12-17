# Lesson 5: Arrays and objects

An **array** is an ordered list. An **object** stores named values.

```js
const games = ["chess", "tag"];
games.push("maze");

const player = { name: "Sam", health: 100 };
player.health -= 20;

const upper = games.map((g) => g.toUpperCase());
const long = games.filter((g) => g.length > 3);

console.log(games.length, player, upper, long);
for (const game of games) {
  console.log(game);
}
```

## Your tasks
- **Start here:** add your own game and print the array.
- **Build it:** make an object for a pet with a name and an age.
- **Challenge:** find the biggest number in `[4, 19, 7]` without `Math.max`.

Next: [Changing the page](06-changing-the-page.md)
