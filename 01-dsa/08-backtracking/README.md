# Backtracking Questions

Store one problem note per file. Link it from the tracker and schedule its reviews.

## The pattern to memorize

Do not memorize an entire solution. Memorize this backtracking shape:

```python
for i in range(n):
    if used[i]:
        continue

    # Choose
    curr.append(nums[i])
    used[i] = True

    # Explore
    backtrack(curr)

    # Undo
    curr.pop()
    used[i] = False
```

```text
CHOOSE
  ↓
EXPLORE
  ↓
UNDO
  ↓
TRY NEXT CHOICE
```

The undo step restores the state so the next choice starts from a clean,
correct path.

## Compare the problems

| Problem | Decision at each step | Mental model |
|---|---|---|
| Subsets | Take or do not take each number | “Should this number be in the subset?” |
| Combination Sum | Take (same index) or do not take (next index) | “Can this number help reach the target again?” |
| Permutations | Try every unused number | “Which unused number fills the next position?” |

For permutations, always think: **I have to fill the next position. Which
unused number should I put here?**

## Permutations: swap-based pseudocode

Use this when the recursion fixes one position at a time. At `index`, try every
remaining number in that position; then swap back to restore the array.

```text
getPermutations(nums, index, answer):
    if index == len(nums):                 # base case
        answer.append(copy of nums)
        return

    for i from index to len(nums) - 1:
        swap(nums[index], nums[i])         # choose a number for this position

        getPermutations(nums, index + 1, answer)  # explore next position

        swap(nums[index], nums[i])         # undo / backtrack
```

Memory hook: **swap → recurse → swap back**.

`index` is the position currently being filled. Everything before `index` is
already fixed; the loop tries every unused value from `index` onward.
