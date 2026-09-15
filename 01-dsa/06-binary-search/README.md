# Binary Search Cheat Sheet

Quick revision guide for all binary-search questions in this folder.

## 1) Binary Search
- Pattern: search in a sorted array
- Use `left`, `right`, `mid`
- If `nums[mid] == target`, return index
- Else move `left` or `right` based on comparison
- Core idea: eliminate half the array each step

## 2) Search a 2D Matrix
- Treat the matrix as one sorted virtual array
- `mid` maps to `row, col` using `divmod(mid, cols)`
- Pattern: standard binary search on flattened index space
- Key trick: the matrix is sorted row by row and column by column

## 3) Koko Eating Bananas
- Binary search on the answer, not on the array
- Search speed `k` from `1` to `max(piles)`
- Check feasibility with `ceil(pile / k)`
- If total hours `<= h`, try smaller speed
- Common mistake: using the wrong comparison for feasibility

## 4) Find Minimum in Rotated Sorted Array
- Find the pivot where the rotation happens
- If `nums[mid] > nums[right]`, minimum is on the right
- Else minimum is on the left side, including `mid`
- Important mistake: do not do `right = mid - 1` in the `else` case
- Correct: `right = mid`

## 5) Search in Rotated Sorted Array
- Find pivot first, then search in the correct sorted half
- `findPivot()` logic: if `nums[mid] > nums[right]`, move left; else move right
- After pivot, search left half or right half depending on target range
- Key idea: one half of a rotated array is always sorted

## 6) Time Based Key-Value Store
- Use `map[key] -> list of (timestamp, value)`
- Since timestamps are increasing, each list is sorted
- `get()` is a rightmost valid element binary search
- Condition: `timestamp <= target`
- Store `(timestamp, value)` not `(value, timestamp)`
- Common mistake: `append()` returns `None`, so never assign it back

## Fast Recall Template
- Sorted array? -> standard binary search
- Rotated array? -> find pivot or use sorted-half logic
- Search for answer value? -> binary search on answer
- Need largest value satisfying a condition? -> rightmost valid binary search

## Most Important Patterns
1. Standard binary search
2. Binary search on answer
3. Rightmost valid element
4. Pivot-based rotated array search

## Notes for Revision
- If the array is sorted, use normal binary search.
- If the answer is a number, search the answer space.
- If the array is rotated, first identify the sorted half.
- If the condition is `<= target`, search for the rightmost valid index.
