# Backtracking Revision Cheat Sheet

Backtracking builds an answer one choice at a time. After exploring a choice,
restore the state before trying the next one.

```text
CHOOSE → EXPLORE → UNDO → TRY NEXT CHOICE
```

```python
def backtrack(state):
    if complete(state):
        answer.append(copy_of_current_path)
        return

    for choice in choices(state):
        make(choice)       # choose
        backtrack(state)   # explore
        undo(choice)       # undo
```

Always save `path.copy()` / `path[:]`, never `path` itself: later calls mutate
the same list.

## Question map

| # | Question | Core decision | Key rule | Time |
|---|---|---|---|---|
| 1 | [78. Subsets](01-Subsets.py) | Include or exclude `nums[index]` | Every element has exactly two branches | `O(n × 2^n)` |

| 2 | [39. Combination Sum](02-Combination%20Sum.py) | Take or skip `candidates[index]` | Take keeps index; skip advances it | Exponential |

| 3 | [46. Permutations](03-Permutations.py) | Fill next position with an unused number | Swap → recurse → swap back | `O(n × n!)` |

| 4 | [90. Subsets II](04-Subsets%20II.py) | Include choices starting at `start` | Sort; skip duplicates only at same depth | `O(n × 2^n)` |

| 5 | [79. Word Search](05-Word%20Search.py) | Move to one of four neighboring cells | Mark cell → explore → restore cell | `O(rows × cols × 4^L)` |

| 6 | [131. Palindrome Partitioning](06-Palindrome%20Partitioning.py) | Try every end for the next substring | Recurse from `end + 1` only if palindrome | `O(n × 2^n)` |

| 7 | [31. Next Permutation](07-Next%20Permutation.py) | Find the smallest lexicographic increase | Pivot → swap → reverse suffix | `O(n)` |

| 8 | [3720. Lexicographically Smallest Permutation > Target](08-Lexicographically%20Smallest%20Permutation%20Greater%20Than%20Target.py) | Match target, then minimally exceed it | Match → increase → sorted suffix | `O(n)` for lowercase letters |


## 1. Subsets — include / exclude

**Question:** Return every subset of unique numbers.

At each index, decide whether the number belongs in the current subset.

```python
def dfs(index):
    if index == len(nums):
        result.append(path.copy())
        return

    path.append(nums[index])  # include
    dfs(index + 1)
    path.pop()                # undo

    dfs(index + 1)            # exclude
```

Memory hook: **Each number answers one yes/no question.** There are `2^n`
root-to-leaf paths.

## 2. Combination Sum — reuse or skip

**Question:** Find combinations that sum to target; a candidate can be reused.

```python
def dfs(index, remaining):
    if remaining == 0:
        result.append(path.copy())
        return
    if index == len(candidates) or remaining < 0:
        return

    path.append(candidates[index])
    dfs(index, remaining - candidates[index])  # same index = reuse
    path.pop()

    dfs(index + 1, remaining)                  # next index = skip
```

Memory hook: **Take stays; skip moves.** Keeping candidate indices in one
direction prevents duplicate orderings such as `[2, 3, 2]` and `[2, 2, 3]`.

## 3. Permutations — fill the next position

**Question:** Return every ordering of distinct numbers.

At `index`, every remaining value is a candidate for that exact position.

```python
def dfs(index):
    if index == len(nums):
        result.append(nums.copy())
        return

    for i in range(index, len(nums)):
        nums[index], nums[i] = nums[i], nums[index]  # choose
        dfs(index + 1)                               # explore
        nums[index], nums[i] = nums[i], nums[index]  # undo
```

Memory hook: **Swap → recurse → swap back.** Alternative: use `path` and a
`used[]` array to choose any unused number.

## 4. Subsets II — skip duplicate choices at one depth

**Question:** Return unique subsets when the input may contain duplicates.

Sort first. In loop-style backtracking, skip a duplicate only when it competes
with the previous duplicate at the same recursive depth.

```python
nums.sort()

def dfs(start):
    result.append(path.copy())

    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i - 1]:
            continue
        path.append(nums[i])
        dfs(i + 1)
        path.pop()
```

Memory hook: **Sort, then skip same-level duplicates.** Do not skip when
`i == start`, or you would lose valid subsets such as `[2, 2]`.

## 5. Word Search — DFS on a grid

**Question:** Can adjacent grid cells spell the word without reusing a cell?

```python
def dfs(row, col, index):
    if index == len(word):
        return True
    if out_of_bounds or board[row][col] != word[index]:
        return False

    saved = board[row][col]
    board[row][col] = "#"                # mark used
    found = any(dfs(row + dr, col + dc, index + 1) for dr, dc in directions)
    board[row][col] = saved               # restore, even if found
    return found
```

Memory hook: **Match → mark → try four directions → unmark.** Restore the
cell before returning so another starting path can use it.

## 6. Palindrome Partitioning — try every substring end

**Question:** Split a string into all partitions whose substrings are
palindromes.

This is different from Subsets. It is not a `take / do not take` tree. At each
start index, try every possible ending index for the next substring:

```text
start
  ├── s[start : start + 1]
  ├── s[start : start + 2]
  ├── s[start : start + 3]
  └── ...
```

```python
def dfs(start):
    if start == len(s):
        result.append(path.copy())
        return

    for end in range(start, len(s)):
        if is_palindrome(start, end):
            path.append(s[start : end + 1])  # choose
            dfs(end + 1)                     # explore
            path.pop()                       # undo
```

Memory hook: **Try end → palindrome? → choose → `end + 1` → pop.** Use
`end + 1` because `end` is the last character already used.

## 7. Next Permutation — lexicographic successor

**Question:** Transform the array in place into its next greater permutation.

```text
1. From the right, find pivot i where nums[i] < nums[i + 1].
2. From the right, find the first value greater than nums[i].
3. Swap it with nums[i].
4. Reverse the suffix after i.
```

If no pivot exists, the array is fully decreasing; reverse all of it.

Memory hook: **Find a rise → swap with just larger → reverse the rest.**

## 8. Smallest permutation greater than target — controlled backtracking

**Question:** From the characters of `s`, form the smallest permutation that
is strictly greater than `target`.

Use character counts rather than generating permutations.

```text
Match target's prefix while those characters remain.
At the first possible position, use the smallest remaining character > target[i].
Append all remaining characters in sorted order.
If no increase is possible, undo one matched prefix character and try earlier.
```

Memory hook: **Match prefix → increase minimally → sort suffix. If blocked,
undo one prefix character.** For lowercase English letters, count-array work is
`O(26 × n) = O(n)` with `O(1)` extra space.

## Fast recognition guide

| When the question says… | Think… |
|---|---|
| “all subsets” | Include / exclude |
| “each value reusable to hit target” | Take same index / skip next index |
| “all arrangements” | Fill next position with unused choice |
| “duplicates, unique answers” | Sort + skip duplicate choices at same depth |
| “path in matrix/grid, no revisits” | DFS + mark/unmark |
| “split string into valid pieces” | Try every next substring end |
| “next / smallest greater lexicographic arrangement” | Pivot or prefix-match, then smallest increase |
