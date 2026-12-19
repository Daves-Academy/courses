# Lesson 6: Arrays

```js
const games = ["chess", "tag"];
games.push("maze");
console.log(games[0], games.length);
```
Counting starts at 0. `games.at(-1)` gives the last one.

#### Changing
```js
const games = ["chess", "tag"];
games.unshift("go");      // add at the start
const last = games.pop(); // remove the last
games.splice(1, 1);       // remove 1 item at position 1
console.log(games, last);
```

#### Searching
```js
const nums = [5, 3, 9, 1];
console.log(nums.includes(9), nums.indexOf(9));
console.log(nums.find((n) => n > 4));
```

#### Transforming
```js
const nums = [5, 3, 9, 1];
const doubled = nums.map((n) => n * 2);
const big = nums.filter((n) => n > 3);
const sum = nums.reduce((total, n) => total + n, 0);
console.log(doubled, big, sum);
```
`map` makes a new array of results, `filter` keeps some items, and `reduce` combines everything into one value.

#### Sorting
```js
const nums = [5, 3, 9, 1];
console.log([...nums].sort((a, b) => a - b));
```
Without a compare function, `sort` sorts as text, so `10` comes before `9`. Copy first with `[...nums]` because `sort` changes the array itself.

#### Going through
```js
const nums = [5, 3, 9, 1];
nums.forEach((n, i) => console.log(i, n));
```

## Watch out
- Sorting numbers without a compare function.
- Thinking `const` stops an array changing. It only stops reassigning.
- Using `=` to copy an array. Both names point to the same one; use `[...array]`.
- Forgetting `reduce` needs a starting value.

## Try these

1. (easy) Make an array of five foods and log the first and the last.
2. (easy) Add and remove items and log the array each time.
3. (medium) Log only the numbers above 10 from `[4, 19, 7, 12]`.
4. (medium) Use `map` to turn names into uppercase.
5. (medium) Find the biggest number without `Math.max`.
6. (hard) Use `reduce` to sum an array of prices, then find the average.
7. (hard) Sort `[10, 9, 100, 1]` correctly.
8. (hard) Remove duplicates from `[3, 1, 3, 2, 1]`.

## Check yourself

1. What does `filter` return?
2. Why does `[10, 9, 1].sort()` give a surprising order?
3. How do you copy an array?
4. What does `reduce` do?

<details><summary>Answers</summary>

1. A new array of the items that passed the test.
2. It sorts as text unless you give a compare function.
3. `[...array]`
4. Combines all the items into one value.

</details>

---
Previous: [Functions](05-functions.md) | [Back to the course](README.md) | Next: [Objects and JSON](07-objects-and-json.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
