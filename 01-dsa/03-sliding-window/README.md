# Sliding Window Cheat Sheet

Quick revision guide for sliding-window problems.

## Core Patterns

### 1) Fixed Window Size
- Use when the window length is known in advance.
- Common problems: permutation in string, anagrams, fixed-size substring checks.
- Maintain counts and slide one step at a time.
- Key idea: window size stays constant, only contents change.

### 2) Dynamic Window (Maximize)
- Use when you want the longest valid window.
- Expand `right`, then shrink `left` only when needed.
- Common problems: longest substring without repeating characters, longest repeating character replacement, max consecutive ones.
- Key idea: keep the window valid and grow it as much as possible.

### 3) Dynamic Window (Minimize)
- Use when you want the shortest valid window.
- Expand `right` until valid, then shrink `left` while still valid.
- Common problems: minimum window substring, minimum size subarray sum.
- Key idea: find the smallest window that satisfies the condition.

### 4) At Most / Exactly K Distinct
- Use counters for distinct elements and a sliding window.
- Track how many elements are in the window.
- Common problems: subarray product less than K, subarrays with K different integers.
- Key idea: maintain validity with a frequency map.

### 5) Monotonic Deque
- Use when you need max/min in every window.
- Common problem: sliding window maximum.
- Keep deque in increasing/decreasing order.
- Pop out-of-range indices and useless values.

## Most Important Questions

### 1) Best Time to Buy and Sell Stock
- Pattern: running min / two pointers
- Track minimum price so far
- Profit = current price - min price

### 2) Longest Substring Without Repeating Characters
- Pattern: dynamic window maximize
- Use a map of last seen index
- If duplicate appears in current window, move `left`

### 3) Longest Repeating Character Replacement
- Pattern: dynamic window with max frequency
- Valid if `window_len - max_freq <= k`
- Expand right, shrink left when needed

### 4) Permutation in String
- Pattern: fixed window size
- Compare window frequency with pattern frequency

### 5) Find All Anagrams in a String
- Pattern: fixed window size
- Collect every index where window frequency matches pattern

### 6) Minimum Window Substring
- Pattern: dynamic window minimize
- Expand until window contains all needed characters
- Then shrink while still valid

### 7) Minimum Size Subarray Sum
- Pattern: dynamic window minimize
- Maintain running sum
- While sum >= target, try shrinking from left

### 8) Max Consecutive Ones III
- Pattern: dynamic window with at most k zeros
- Expand right, shrink left when zeros > k

### 9) Subarray Product Less Than K
- Pattern: at most / counting valid subarrays
- Use prefix-style counting with sliding window

### 10) Sliding Window Maximum
- Pattern: monotonic deque
- Keep indices in decreasing order of values

### 11) Subarrays with K Different Integers
- Pattern: exact K = atMost(K) - atMost(K-1)
- Use two sliding-window runs

## Common Mistakes
- Forgetting to shrink the window when it becomes invalid
- Using `left` and `right` incorrectly
- Not updating counts when moving `left` or `right`
- Confusing fixed-window and variable-window problems
- For monotonic deque, forgetting to remove out-of-range indices

## Fast Recall Template

### Dynamic maximize
```python
while invalid:
    left += 1
right += 1
```

### Dynamic minimize
```python
while valid:
    update answer
    left += 1
right += 1
```

### Fixed window
```python
window = arr[left:right+1]
# maintain counts, then slide
```

### Monotonic deque
```python
while deque and deque[-1] < current:
    deque.pop()
deque.append(index)
```

## Revision Notes
- If the window length is fixed, use a fixed-size pattern.
- If you are maximizing length, use dynamic window expansion.
- If you are minimizing length, expand first, then shrink.
- If you need max/min in each window, use a monotonic deque.
- If the question is about counts or frequencies, think in terms of valid/invalid windows.
