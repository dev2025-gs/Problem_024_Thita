
# Guess Number Higher or Lower

## Problem Description

We are playing the **Guess Game**.
https://thita.ai/problems/guess-number-higher-or-lower

The game works as follows:

- A number is picked between **1 and n**.
- Your task is to **guess which number was picked**.

Each time you guess a number, a pre-defined API function is called:

```python
guess(num)
````

The API returns one of the following results:

* **-1** → Your guess is **higher** than the picked number (`num > pick`)
* **1** → Your guess is **lower** than the picked number (`num < pick`)
* **0** → Your guess is **correct** (`num == pick`)

Your goal is to **return the number that was picked**.

---

## Example

**Input**

```
n = 10
pick = 6
```

**Output**

```
6
```

**Explanation**

* Guess 5 → API returns `1` (the picked number is higher)
* Guess 8 → API returns `-1` (the picked number is lower)
* Guess 6 → API returns `0` (correct guess)

The function returns **6**.

---

## Approach

The optimal way to solve this problem is by using **Binary Search**.

### Key Idea

Since the number lies within a **sorted range from 1 to n**, we can repeatedly divide the search space in half.

Steps:

1. Start with two pointers:

   * `left = 1`
   * `right = n`
2. Find the middle value:

   ```
   mid = (left + right) // 2
   ```
3. Call the API:

   * If `guess(mid) == 0` → return `mid`
   * If `guess(mid) == -1` → search the **left half**
   * If `guess(mid) == 1` → search the **right half**
4. Continue until the correct number is found.

This reduces the number of guesses dramatically.

---

## Complexity Analysis

**Time Complexity:**

```
O(log n)
```

Binary search halves the search space each step.

**Space Complexity:**

```
O(1)
```

Only a few variables are used.

---

## Key Concepts

* Binary Search
* Search in a Sorted Range
* Divide and Conquer
* Efficient Guessing Strategy

---

## Summary

This problem demonstrates how **binary search can efficiently locate a value in a known range**.
Instead of guessing sequentially, we repeatedly divide the range in half, allowing us to find the correct number in **logarithmic time**.

```
```
