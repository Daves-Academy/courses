# Lesson 7: Objects and JSON

An **object** stores named values.

```js
const player = { name: "Sam", health: 100 };
player.health -= 20;
player.coins = 5;
console.log(player.name, player["health"]);
delete player.coins;
console.log(player);
```

#### Methods
A function stored in an object is a **method**:

```js
const pet = {
  name: "Miso",
  hunger: 5,
  feed() {
    this.hunger = Math.max(0, this.hunger - 2);
  },
};
pet.feed();
console.log(pet.hunger);
```
`this` means the object the method was called on.

#### Looping
```js
const scores = { Sam: 8, Ria: 10 };
for (const [name, score] of Object.entries(scores)) {
  console.log(name, score);
}
console.log(Object.keys(scores), Object.values(scores));
```

#### Arrays of objects
```js
const students = [
  { name: "Sam", age: 12 },
  { name: "Ria", age: 13 },
];
console.log(students.map((s) => s.name));
```

#### Safe access
```js
const user = {};
console.log(user.address?.city);
console.log(user.nickname ?? "none");
```
`?.` stops safely if something is missing. `??` gives a fallback only for `null` or `undefined`.

#### JSON
**JSON** is text that holds data in a standard way, used by almost every web service.

```js
const text = JSON.stringify({ name: "Sam", scores: [5, 9] });
console.log(text);
const back = JSON.parse(text);
console.log(back.scores[1]);
```
`JSON.parse` throws an error on invalid text, so wrap it in `try`.

## Watch out
- Reading `obj.nme` (a typo) and getting `undefined` with no error.
- Using an arrow function for a method that uses `this`.
- Expecting `JSON.parse` to accept single quotes or trailing commas.
- Putting private data in an object you then show or send.

## Try these

1. (easy) Make an object for yourself and log each property.
2. (easy) Add a property, change one and delete one.
3. (medium) Make a phrase book object and look up a word with a fallback of "not found".
4. (medium) Count how many times each word appears in a sentence using an object.
5. (medium) Turn an array of student objects into an array of names.
6. (hard) Write a `Counter` object with `add`, `reset` and a `value`.
7. (hard) Stringify an object and parse it back, then show the two are different objects.
8. (hard) Safely read `a.b.c.d` from `{ a: { b: null } }` without an error.

## Check yourself

1. How do you read a property called `name`?
2. What does `?.` do?
3. What does `JSON.stringify` do?
4. What does `this` mean inside a method?

<details><summary>Answers</summary>

1. `obj.name` or `obj["name"]`
2. Stops safely and gives `undefined` if something is missing.
3. Turns data into JSON text.
4. The object the method was called on.

</details>

---
Previous: [Arrays](06-arrays.md) | [Back to the course](README.md) | Next: [Changing the page (the DOM)](08-changing-the-page-the-dom.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
