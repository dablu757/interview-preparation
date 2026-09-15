# Two Pointers Cheat Sheet

Quick revision guide for two-pointer problems.

## Core Patterns

### 1) Opposite Ends
- Use when the array is sorted and you want to find a pair or triplet.
- Move `left` or `right` based on the current sum.
- Common problems: two sum II, valid palindrome, container with most water.

### 2) Fast & Slow Pointers
- Use for in-place array operations, middle finding, or cycle detection.
- `fast` usually moves twice as fast as `slow`.
- Common problems: remove duplicates, move zeros, cycle detection.

### 3) Greedy Bottleneck
- Use when the answer depends on the smaller side.
- Common problems: container with most water, trapping rain water.
- Key idea: shrink the limiting side to improve the answer.

### 4) Three-Way Partition
- Use when you want to reorder values into multiple buckets.
- Common problem: sort colors.
- Maintain `low`, `mid`, `high` boundaries.

### 5) Dual Sequences / Merge
- Use when two arrays or sequences are both sorted.
- Compare heads and advance the one that cannot contribute.
- Common problems: merge sorted arrays, subsequence checks, interval intersections.

### 6) Floyd’s Cycle Detection
- Use when a value behaves like a pointer and you need cycle detection.
- Common problems: find duplicate number, cycle in linked list.
- Key idea: `fast` and `slow` pointers eventually meet in a cycle.

## Most Important Questions

### 1) Valid Palindrome
- Pattern: opposite ends
- Skip non-alphanumeric characters
- Compare inward until mismatch

### 2) Valid Palindrome II
- Pattern: opposite ends + one allowed deletion
- Try deleting left or right when mismatch occurs

### 3) Two Sum II
- Pattern: opposite ends on sorted array
- If sum too small, move left; if too large, move right

### 4) 3Sum
- Pattern: sort + two pointers
- Fix one element, then solve two-sum on the rest
- Skip duplicates carefully

### 5) 4Sum / k-Sum
- Pattern: generalized two-pointer approach
- Fix more elements and reduce to smaller sums

### 6) Squares of a Sorted Array
- Pattern: opposite ends backwards
- Fill result from the back

### 7) Container With Most Water
- Pattern: greedy bottleneck
- Move the shorter side because it limits the area

### 8) Trapping Rain Water
- Pattern: greedy bottleneck with prefix/suffix or two pointers
- Use left/right max arrays or two-pointer volume formula

### 9) Remove Duplicates
- Pattern: fast & slow
- `fast` explores, `slow` writes the unique boundary

### 10) Move Zeroes
- Pattern: fast & slow / partition
- Keep non-zero elements together

### 11) Sort Colors
- Pattern: three-way partition
- Use `low`, `mid`, `high`

### 12) Merge Sorted Array
- Pattern: dual pointers backwards
- Fill from the end to avoid overwriting unread data

### 13) Is Subsequence
- Pattern: dual pointers on two sequences
- Advance the pointer that is behind

### 14) Interval List Intersections
- Pattern: dual pointers on sorted intervals
- Compare current intervals and move the earliest finishing one

### 15) Backspace String Compare
- Pattern: backward dual pointers
- Simulate backspace by skipping characters

### 16) Find the Duplicate Number
- Pattern: Floyd’s cycle detection
- Treat array values as pointers

## Common Mistakes
- Forgetting to sort first for sum problems
- Not handling duplicates properly
- Moving the wrong pointer in greedy bottleneck problems
- Forgetting to skip invalid pointers in fast/slow logic
- Using the wrong boundary conditions (`<` vs `<=`)

## Fast Recall Template

### Opposite ends
```python
l, r = 0, len(nums) - 1
while l < r:
    if condition:
        l += 1
    else:
        r -= 1
```

### Fast & slow
```python
slow = fast = 0
while fast < len(nums):
    # read
    fast += 1
    # write if needed
    slow += 1
```

### Floyd cycle detection
```python
slow, fast = 0, 0
while fast < len(nums) and fast + 1 < len(nums):
    slow = nums[slow]
    fast = nums[nums[fast]]
```

## Revision Notes
- If the array is sorted, think opposite ends.
- If the answer depends on a bottleneck, use greedy two pointers.
- If you need in-place deduplication, use fast/slow.
- If you need to reorder into groups, use three-way partition.
- If there is a cycle, think Floyd’s algorithm.
