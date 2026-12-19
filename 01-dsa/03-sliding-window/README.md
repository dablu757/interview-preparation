# Sliding Window Cheat Sheet

Use sliding window when the problem asks about a **contiguous** subarray or substring and the answer can be updated as its boundaries move.

## Pick the Pattern

| Problem asks for... | Use | Main idea |
| --- | --- | --- |
| A known window length | Fixed-size window | Add the right item; remove the left item once size is too large. |
| Longest valid subarray / substring | Variable window — maximize | Expand right; shrink only while invalid. |
| Shortest valid subarray / substring | Variable window — minimize | Expand right until valid; shrink while it remains valid. |
| Best buy before a later sell | Running minimum | Track the lowest value seen so far. |

## Core Rules

- `left` and `right` describe one contiguous window: `items[left:right + 1]`.
- On expansion, update the state for `items[right]`.
- On shrinking, undo the state for `items[left]`, then increment `left`.
- For a longest-window question, record the answer after restoring validity.
- For a shortest-window question, record the answer before shrinking a valid window.
- A frequency map plus a counter (`missing`, `matches`, or `distinct`) is usually clearer than repeatedly comparing whole maps.

## Templates

### Fixed-size window

```python
left = 0
for right, value in enumerate(items):
    add(value)

    if right - left + 1 > k:
        remove(items[left])
        left += 1

    if right - left + 1 == k:
        update_answer()
```

### Longest valid window

```python
left = 0
for right, value in enumerate(items):
    add(value)

    while window_is_invalid():
        remove(items[left])
        left += 1

    answer = max(answer, right - left + 1)
```

### Shortest valid window

```python
left = 0
for right, value in enumerate(items):
    add(value)

    while window_is_valid():
        answer = min(answer, right - left + 1)
        remove(items[left])
        left += 1
```

## Problems in This Folder

### 1. Best Time to Buy and Sell Stock

- Pattern: running minimum
- Keep the cheapest price before the current day.
- At each price, update `profit = max(profit, price - min_price)`.
- Time: `O(n)` · Space: `O(1)`

### 2. Longest Substring Without Repeating Characters

- Pattern: variable window — maximize
- Store each character's latest index.
- If a repeated character is inside the current window, move `left` just after its previous index.
- Time: `O(n)` · Space: `O(min(n, charset))`

### 3. Longest Repeating Character Replacement

- Pattern: variable window — maximize with frequency counts
- A window is valid when `window_length - most_frequent_count <= k`.
- Shrink while more than `k` replacements would be required.
- Time: `O(n)` · Space: `O(charset)`

### 4. Permutation in String

- Pattern: fixed-size frequency window
- The window length must equal `len(pattern)`.
- Compare the character requirements of the pattern with the current window.
- Time: `O(n)` · Space: `O(charset)`

### 5. Minimum Window Substring

- Pattern: variable window — minimize
- Expand until all required characters and counts are present.
- Then shrink from the left while the window stays valid.
- Time: `O(n + m)` · Space: `O(charset)`

### 6. Minimum Size Subarray Sum

- Pattern: variable window — minimize
- With positive numbers, expand the running sum and shrink while `sum >= target`.
- This approach does **not** work unchanged if negative values are allowed.
- Time: `O(n)` · Space: `O(1)`

## Common Mistakes

- Using a window when the problem is not contiguous.
- Updating the answer at the wrong time: after validity for maximums, before shrinking for minimums.
- Forgetting to remove the left element from the count or sum.
- Moving `left` backward when handling duplicates; use `left = max(left, last_seen[char] + 1)`.
- Treating a fixed-size window as valid before it reaches its required length.
- Applying the positive-number sum pattern to arrays containing negative values.

## Fast Recall

- **Longest** → expand, then shrink only if invalid.
- **Shortest** → expand until valid, then shrink as much as possible.
- **Exact length** → add right, remove left once too large.
- **Characters / distinct values** → frequency map.
- **Buy then sell later** → minimum value seen so far.
