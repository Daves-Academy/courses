# Lesson 10: Finding and fixing bugs

Debugging means finding why code doesn't do what you meant.

```js
function total(prices) {
  let sum = 0;
  for (let i = 0; i <= prices.length; i++) {
    sum += prices[i];
  }
  return sum;
}
console.log(total([5, 10, 15]));
```
This prints `NaN`. Read the code, then use `console.log(i, prices[i])` inside the loop to see what happens. The bug is `<=`; it should be `<`.

## Your tasks
- **Start here:** run the code and see `NaN`.
- **Build it:** fix it.
- **Challenge:** write a function with a bug on purpose, and swap with a friend to fix.

Well done, you've finished JavaScript.
