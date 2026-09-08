**# Two Pointers — Complete Interview Mastery Sheet**

A battle-tested, high-yield interview revision guide for ****Two Pointers****. Covers all 19 of the most frequently asked two-pointer questions across Big Tech interviews (Google, Meta, Amazon, Apple, Microsoft), structured across the 6 foundational two-pointer paradigms.

## Quick Revision Rules

- **Sorted + target:** move `l`/`r` based on whether the sum is too small or too large.
- **Palindrome:** compare from both ends; branch only when a mismatch is allowed.
- **Bottleneck problems:** move the side that limits the answer.
- **Read/write problems:** `fast` scans, `slow` marks the valid write boundary.
- **Three-way partition:** maintain explicit regions with `low`, `mid`, `high`.
- **Two sorted sequences:** compare current elements and advance the pointer that can no longer contribute.
- **In-place merge:** fill from the back when the front contains unread data.
- **Cycle detection:** treat values as next pointers and use Floyd's algorithm.


---

**## 📌 Pattern Recognition & Paradigm Taxonomy**

Two Pointers optimizes search space from $O(n^2)$ to $O(n)$ or $O(n \log n)$ by eliminating redundant states using monotonicity, sorted order, or boundary invariants.

```text

                               ┌── 1. Opposite Ends (Convergent) ── [LC 125, 680, 167, 15, 16, 18, 977, 881]

                               ├── 2. Greedy Bottleneck Area    ── [LC 11, 42]

                               ├── 3. Fast & Slow (Read/Write)  ── [LC 26, 80, 283]

TWO POINTER PARADIGMS ─────────┼── 4. Three-Way Partition       ── [LC 75]

                               ├── 5. Dual Sequence / Merge     ── [LC 88, 392, 986, 844]

                               └── 6. Cycle Detection (Floyd's) ── [LC 141, 142, 287]

```

**### Pattern Recognition Matrix**

\| If you see... | Paradigm | Why it works |

\| :--- | :--- | :--- |

\| ****Sorted array + Pair/Triplet sum target**** | ****Opposite Ends**** | Monotonic sum: \`l++\` increases sum, \`r--\` decreases sum. |

\| ****Palindrome with tolerance (delete $\le 1$)**** | ****Opposite Ends + Branch**** | On first mismatch, test \`[l+1, r]\` or \`[l, r-1]\`. |

\| ****Container area / Trapping water**** | ****Greedy Bottleneck**** | Shorter wall dictates bounded volume; shrink the bottleneck. |

\| ****In-place array overwrite / deduplication**** | ****Fast & Slow (Read/Write)**** | \`fast\` explores; \`slow\` holds the clean write boundary. |

\| ****Three distinct buckets (0, 1, 2) in-place**** | ****Three-Way Partition**** | \`low\`, \`mid\`, \`high\` maintain 3 invariant sections. |

\| ****Merge sorted streams / find overlaps**** | ****Dual Sequence Pointers**** | Compare heads, consume the smaller/leading interval. |

\| ****Right-to-left fill without extra space**** | ****Backwards Two Pointers**** | Prevents overwriting valid unread data at the front. |

\| ****Duplicate number / cycle without extra space**** | ****Floyd's Tortoise & Hare**** | Values act as pointers; phase 1 detects loop, phase 2 finds entry. |

---

**## 🗺️ Master Question Map**

\| # | Problem | Frequency / Company | Paradigm | Time | Space |

\|---|---|---|---|---|---|

\| 1 | ****[LC 125. Valid Palindrome](**#1-lc-125-valid-palindrome**)**** | Meta, Amazon | Opposite Ends | $O(n)$ | $O(1)$ |

\| 2 | ****[LC 680. Valid Palindrome II](**#2-lc-680-valid-palindrome-ii**)**** | Meta (Top 5) | Opposite Ends + 1-Skip | $O(n)$ | $O(1)$ |

\| 3 | ****[LC 167. Two Sum II (Sorted)](**#3-lc-167-two-sum-ii---input-array-is-sorted**)**** | Amazon, Google | Opposite Ends | $O(n)$ | $O(1)$ |

\| 4 | ****[LC 15. 3Sum](**#4-lc-15-3sum**)**** | Meta, Amazon, MSFT | Sort + Two Sum II | $O(n^2)$ | $O(1)$* |

\| 5 | ****[LC 16. 3Sum Closest](**#5-lc-16-3sum-closest**)**** | Amazon, Bloomberg | Sort + Two Sum II | $O(n^2)$ | $O(1)$* |

\| 6 | ****[LC 18. 4Sum ($k$-Sum Template)](**#6-lc-18-4sum--generalized-k-sum**)**** | Google, Apple | Generalized $k$-Sum | $O(n^{k-1})$ | $O(k)$ |

\| 7 | ****[LC 977. Squares of a Sorted Array](**#7-lc-977-squares-of-a-sorted-array**)**** | Google, Meta | Opposite Ends (Backwards) | $O(n)$ | $O(1)$* |

\| 8 | ****[LC 881. Boats to Save People](**#8-lc-881-boats-to-save-people**)**** | Amazon, Google | Greedy Opposite Ends | $O(n \log n)$ | $O(1)$ |

\| 9 | ****[LC 11. Container With Most Water](**#9-lc-11-container-with-most-water**)**** | Meta, Amazon, Google | Greedy Bottleneck | $O(n)$ | $O(1)$ |

\| 10 | ****[LC 42. Trapping Rain Water](**#10-lc-42-trapping-rain-water--deep-dive**)**** | Google, Meta, Amazon | Convergent Bottleneck | $O(n)$ | $O(1)$ |

\| 11 | ****[LC 26. Remove Duplicates (Sorted)](**#11-lc-26-remove-duplicates-from-sorted-array**)**** | Meta, MSFT | Fast & Slow | $O(n)$ | $O(1)$ |

\| 12 | ****[LC 80. Remove Duplicates II ($k$ Dups)](**#12-lc-80-remove-duplicates-from-sorted-array-ii**)**** | Meta, Amazon | Fast & Slow ($k$-lookback) | $O(n)$ | $O(1)$ |

\| 13 | ****[LC 283. Move Zeroes](**#13-lc-283-move-zeroes**)**** | Meta, Apple | Fast & Slow / Partition | $O(n)$ | $O(1)$ |

\| 14 | ****[LC 75. Sort Colors (Dutch Flag)](**#14-lc-75-sort-colors-dutch-national-flag**)**** | Meta, MSFT, Amazon | 3-Way Partition | $O(n)$ | $O(1)$ |

\| 15 | ****[LC 88. Merge Sorted Array](**#15-lc-88-merge-sorted-array**)**** | Meta, Bloomberg | Dual Pointers (Backwards) | $O(m + n)$ | $O(1)$ |

\| 16 | ****[LC 392. Is Subsequence](**#16-lc-392-is-subsequence**)**** | Google, Amazon | Dual Pointers | $O(n)$ | $O(1)$ |

\| 17 | ****[LC 986. Interval List Intersections](**#17-lc-986-interval-list-intersections**)**** | Meta (Top Ask) | Dual Pointers | $O(m + n)$ | $O(1)$ |

\| 18 | ****[LC 844. Backspace String Compare](**#18-lc-844-backspace-string-compare**)**** | Google | Backwards Dual Pointers | $O(m + n)$ | $O(1)$ |

\| 19 | ****[LC 287. Find the Duplicate Number](**#19-lc-287-find-the-duplicate-number**)**** | Amazon, Google | Floyd's Cycle Detection | $O(n)$ | $O(1)$ |

**\\*Excluding output array or language sorting stack ($O(\log n)$).**

---

**# Paradigm 1: Opposite Ends (Convergent)**

---

**### 1. LC 125: Valid Palindrome**

\- ****Interview Pitch:**** "Advance two pointers inward from the boundaries, skipping non-alphanumeric characters. Compare characters in lowercase. If they mismatch, return \`False\`. Runs in $O(n)$ time and $O(1)$ space."

\- ****Optimal Code:****

```python

def isPalindrome(s: str) -> bool:

    l, r = 0, len(s) - 1

    while l < r:

        while l < r and not s[l].isalnum():

            l += 1

        while l < r and not s[r].isalnum():

            r -= 1

        if s[l].lower() != s[r].lower():

            return False

        l += 1

        r -= 1

    return True

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Edge Cases:**** Empty string, all punctuation (\`",. "\`), single character.

---

**### 2. LC 680: Valid Palindrome II**

\- ****Interview Pitch:**** "Standard two pointers inward. When the first mismatch occurs between \`s[l]\` and \`s[r]\`, we have two mutually exclusive choices to use our single permitted deletion: delete \`s[l]\` (check if \`s[l+1..r]\` is a palindrome) or delete \`s[r]\` (check if \`s[l..r-1]\` is a palindrome). If either is valid, return \`True\`."

\- ****Optimal Code:****

```python

def validPalindrome(s: str) -> bool:

    def check_palindrome(l: int, r: int) -> bool:

        while l < r:

            if s[l] != s[r]:

                return False

            l += 1

            r -= 1

        return True

    l, r = 0, len(s) - 1

    while l < r:

        if s[l] != s[r]:

            return check_palindrome(l + 1, r) or check_palindrome(l, r - 1)

        l += 1

        r -= 1

    return True

```

\- ****Complexity:**** $O(n)$ Time (at most two linear passes), $O(1)$ Space.

\- ****Why it works:**** Greedily skipping only when forced is sufficient; before the first mismatch, every character had to match its opposite counterpart.

---

**### 3. LC 167: Two Sum II - Input Array Is Sorted**

\- ****Interview Pitch:**** "The array is sorted, so \`numbers[l] + numbers[r]\` is monotonic. If \`sum < target\`, \`l\` cannot pair with any valid number $\le r$, so increment \`l\`. If \`sum > target\`, decrement \`r\`. Prunes an entire row or column of pairs in $O(1)$."

\- ****Optimal Code:****

```python

def twoSum(numbers: list[int], target: int) -> list[int]:

    l, r = 0, len(numbers) - 1

    while l < r:

        curr = numbers[l] + numbers[r]

        if curr == target:

            return [l + 1, r + 1]  # 1-indexed

        elif curr < target:

            l += 1

        else:

            r -= 1

    return []

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Invariant:**** At any point, the solution is guaranteed to lie within the window \`[l, r]\`.

---

**### 4. LC 15: 3Sum**

\- ****Interview Pitch:**** "Sort the array in $O(n \log n)$. Fix each element \`nums[i]\` as the first number. Run Two Sum II on the subarray \`i + 1\` to $n - 1$ targeting \`-nums[i]\`. Deduplicate by skipping identical adjacent values for the anchor and both pointers."

\- ****Optimal Code:****

```python

def threeSum(nums: list[int]) -> list[list[int]]:

    nums.sort()

    res = []

    n = len(nums)

    for i in range(n - 2):

        if nums[i] > 0:

            break  # Smallest number > 0 cannot sum to 0

        if i > 0 and nums[i] == nums[i - 1]:

            continue  # Skip duplicate anchors

        l, r = i + 1, n - 1

        while l < r:

            total = nums[i] + nums[l] + nums[r]

            if total < 0:

                l += 1

            elif total > 0:

                r -= 1

            else:

                res.append([nums[i], nums[l], nums[r]])

                l += 1

                r -= 1

                while l < r and nums[l] == nums[l - 1]:

                    l += 1

                while l < r and nums[r] == nums[r + 1]:

                    r -= 1

    return res

```

\- ****Complexity:**** $O(n^2)$ Time, $O(1)$ Extra Space (ignoring sort).

\- ****Critical Trap:**** Compare with previous (\`nums[i] == nums[i-1]\`), never next, or you'll prematurely skip valid triplets like \`[-1, -1, 2]\`.

---

**### 5. LC 16: 3Sum Closest**

\- ****Interview Pitch:**** "Sort the array. Iterate through each anchor \`i\` and use two pointers \`l\` and \`r\`. Track the minimum absolute difference between the running sum and \`target\`. If \`sum < target\`, increment \`l\`; if \`sum > target\`, decrement \`r\`; if exact match, return \`target\` immediately."

\- ****Optimal Code:****

```python

def threeSumClosest(nums: list[int], target: int) -> int:

    nums.sort()

    closest = nums[0] + nums[1] + nums[2]

    for i in range(len(nums) - 2):

        l, r = i + 1, len(nums) - 1

        while l < r:

            curr = nums[i] + nums[l] + nums[r]

            if abs(curr - target) < abs(closest - target):

                closest = curr

            if curr < target:

                l += 1

            elif curr > target:

                r -= 1

            else:

                return target

    return closest

```

\- ****Complexity:**** $O(n^2)$ Time, $O(1)$ Space.

---

**### 6. LC 18: 4Sum & Generalized $k$-Sum**

\- ****Interview Pitch:**** "We can solve any $k$-Sum recursively. For $k > 2$, sort the array, iterate and fix an anchor, and recurse for $(k-1)$-Sum with the updated target. Base case $k = 2$ is solved with Two Sum II in $O(n)$."

\- ****Generalized $k$-Sum Template:****

```python

def fourSum(nums: list[int], target: int) -> list[list[int]]:

    nums.sort()

    def kSum(nums: list[int], target: int, k: int) -> list[list[int]]:

        res = []

        if not nums:

            return res

        # Average value pruning

        avg = target // k

        if nums[0] > avg or avg > nums[-1]:

            return res

        if k == 2:

            return twoSum(nums, target)

        for i in range(len(nums) - k + 1):

            if i > 0 and nums[i] == nums[i - 1]:

                continue

            for subset in kSum(nums[i + 1:], target - nums[i], k - 1):

                res.append([nums[i]] + subset)

        return res

    def twoSum(nums: list[int], target: int) -> list[list[int]]:

        res = []

        l, r = 0, len(nums) - 1

        while l < r:

            s = nums[l] + nums[r]

            if s < target:

                l += 1

            elif s > target:

                r -= 1

            else:

                res.append([nums[l], nums[r]])

                l += 1

                r -= 1

                while l < r and nums[l] == nums[l - 1]:

                    l += 1

                while l < r and nums[r] == nums[r + 1]:

                    r -= 1

        return res

    return kSum(nums, target, 4)

```

\- ****Complexity:**** $O(n^{k-1})$ Time ($O(n^3)$ for 4Sum), $O(k)$ Recursion Space.

---

**### 7. LC 977: Squares of a Sorted Array**

\- ****Interview Pitch:**** "Because the array is sorted, the largest squares live at the outer extremes (large negative numbers on the left, large positive numbers on the right). We place pointers at \`l = 0\` and \`r = n - 1\` and populate the output array backwards from \`n - 1\` to \`0\`."

\- ****Optimal Code:****

```python

def sortedSquares(nums: list[int]) -> list[int]:

    n = len(nums)

    res = [0] * n

    l, r = 0, n - 1

    pos = n - 1

    while l <= r:

        left_sq = nums[l] * nums[l]

        right_sq = nums[r] * nums[r]

        if left_sq > right_sq:

            res[pos] = left_sq

            l += 1

        else:

            res[pos] = right_sq

            r -= 1

        pos -= 1

    return res

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Extra Space (excluding result array).

---

**### 8. LC 881: Boats to Save People**

\- ****Interview Pitch:**** "Sort people by weight. To minimize boats, greedily pair the heaviest person (\`r\`) with the lightest person (\`l\`). If \`people[l] + people[r] <= limit\`, both fit in one boat (\`l++\`, \`r--\`). Otherwise, the heaviest person must ride alone (\`r--\`). Each step uses exactly 1 boat."

\- ****Optimal Code:****

```python

def numRescueBoats(people: list[int], limit: int) -> int:

    people.sort()

    l, r = 0, len(people) - 1

    boats = 0

    while l <= r:

        if people[l] + people[r] <= limit:

            l += 1

        r -= 1

        boats += 1

    return boats

```

\- ****Complexity:**** $O(n \log n)$ Time (sorting), $O(1)$ Space.

---

**# Paradigm 2: Greedy Bottleneck Area**

---

**### 9. LC 11: Container With Most Water**

\- ****Interview Pitch:**** "The area is $\text{width} \times \min(h[l], h[r])$. Start at maximum width $(l=0, r=n-1)$. Moving inward decreases width. The only way to find a larger area is finding a taller line. Since the shorter line is the bottleneck, moving the taller line can NEVER produce a larger area. We greedily discard the shorter line at every step."

\- ****Optimal Code:****

```python

def maxArea(height: list[int]) -> int:

    l, r = 0, len(height) - 1

    max_water = 0

    while l < r:

        width = r - l

        if height[l] < height[r]:

            max_water = max(max_water, height[l] * width)

            l += 1

        else:

            max_water = max(max_water, height[r] * width)

            r -= 1

    return max_water

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Mathematical Proof:**** If $h[l] < h[r]$, then for any $k < r$:

  $\text{Area}(l, k) = (k - l) \cdot \min(h[l], h[k]) \le (k - l) \cdot h[l] < (r - l) \cdot h[l]$.

  Thus no pair with $l$ can beat the current area. Discarding $l$ is optimal.

---

**## LC 42 — 30-Second Revision

**Formula**

```text
water[i] = min(left_max[i], right_max[i]) - height[i]
```

**Progression**

1. **Brute force:** for each index, scan left and right → `O(n²)` time, `O(1)` space.
2. **Prefix/suffix max:** precompute `left_max[]` and `right_max[]` → `O(n)` time, `O(n)` space.
3. **Two pointers:** maintain `left_max` and `right_max` while moving inward → `O(n)` time, `O(1)` space.

**Pointer rule**

```text
height[left] < height[right] → process left
height[left] >= height[right] → process right
```

**Why?** The shorter current boundary is the known bottleneck for that side, so its trapped water can be finalized without knowing the exact maximum on the opposite side.

**Interview trigger:**  
`Trapping Rain Water` → **left_max + right_max + two pointers + process shorter side**

### 10. LC 42: Trapping Rain Water — Deep Dive**

```text

       #                  # = Elevation bar

   #\~\~\~##\~#               \~ = Trapped water

_#\~##\~######_             _ = Base ground

 0 1 2 3 4 5

```

**#### The 30-Second Interview Pitch**

\> "For any index $i$, the water trapped above it is governed strictly by the shorter of its two tallest boundaries minus its own height:

\> $$\text{water}[i] = \max\Big(0, \min(L_{max}[i], R_{max}[i]) - \text{height}[i]\Big)$$

\> Instead of spending $O(n)$ space precomputing prefix and suffix maximums, we use two pointers moving inward. Whichever boundary is shorter acts as the definitive global bottleneck for that side, so we can calculate its trapped water immediately in $O(1)$ extra space."

**#### Progression of Approaches**

1. ****Brute Force ($O(n^2)$ time, $O(1)$ space):**** For each bar, scan left and right to find maximums.

2. ****Dynamic Programming ($O(n)$ time, $O(n)$ space):**** Precalculate \`left_max\` and \`right_max\` arrays.

3. ****Monotonic Decreasing Stack ($O(n)$ time, $O(n)$ space):**** Calculate water horizontally layer-by-layer between boundary walls.

4. ****Two Pointers — Optimal ($O(n)$ time, $O(1)$ space):****

```python

def trap(height: list[int]) -> int:

    if not height:

        return 0

    left, right = 0, len(height) - 1

    left_max = right_max = 0

    trapped_water = 0

    while left < right:

        if height[left] < height[right]:

            if height[left] >= left_max:

                left_max = height[left]

            else:

                trapped_water += left_max - height[left]

            left += 1

        else:

            if height[right] >= right_max:

                right_max = height[right]

            else:

                trapped_water += right_max - height[right]

            right -= 1

    return trapped_water

```

**#### Core Invariant & Mathematical Proof**

When \`height[left] < height[right]\`:

1. \`left_max\` is the true maximum of all elements visited on the left so far.

2. Even without visiting intermediate bars, we know \`height[right]\` exists and is $> \text{height}[left]$.

3. Thus, the absolute maximum to the right of \`left\` is $\ge \text{height}[right] > \text{height}[left]$.

4. Therefore, $\min(\text{true\\_left\\_max}, \text{true\\_right\\_max})$ is guaranteed to be bounded by \`left_max\`.

5. We safely finalize water over \`height[left]\` without exploring the remaining array.

**#### Top 5 Interview Follow-Ups**

1. ****3D Elevation Grid (LC 407):**** 2 pointers fails because water escapes in 4 directions. Use ****Min-Heap + BFS**** starting from perimeter boundaries in $O(MN \log MN)$.

2. ****Streaming / Real-time updates:**** Build a ****Segment Tree**** storing range maximums. Point update and range queries are $O(\log n)$.

3. ****Variable bar width $w[i]$:**** Multiply column trapped water by $w[i]$: $\sum (\min(L_{max}, R_{max}) - h[i]) \times w[i]$.

4. ****Hole / Drain at index $k$:**** All water above $k$ escapes. Split into two independent subproblems: \`height[0..k]\` and \`height[k..n-1]\`.

5. ****Which single bar $+1$ gives maximum additional water?**** Raising a valley floor bar does nothing (water column shrinks by 1). Only raising a bar that acts as a bottleneck boundary increases total capacity. Identify using prefix/suffix peak frequencies in $O(n)$.

---

**# Paradigm 3: Fast & Slow Pointers (Read-Write Head)**

---

**### 11. LC 26: Remove Duplicates from Sorted Array**

\- ****Interview Pitch:**** "\`slow\` marks the last unique element written; \`fast\` scans the array. Whenever \`nums[fast] != nums[slow]\`, increment \`slow\` and write \`nums[slow] = nums[fast]\`. In-place in $O(n)$ time and $O(1)$ space."

\- ****Optimal Code:****

```python

def removeDuplicates(nums: list[int]) -> int:

    if not nums:

        return 0

    slow = 0

    for fast in range(1, len(nums)):

        if nums[fast] != nums[slow]:

            slow += 1

            nums[slow] = nums[fast]

    return slow + 1

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

---

**### 12. LC 80: Remove Duplicates from Sorted Array II ($k$-Duplicates Generalization)**

\- ****Interview Pitch:**** "Allow at most $k$ duplicates (here $k=2$). Instead of comparing \`nums[fast]\` to \`nums[slow]\`, compare \`nums[fast]\` to \`nums[slow - k]\`. If \`nums[fast] != nums[slow - k]\`, write to \`nums[slow]\` and increment \`slow\`. This general pattern works for any allowed duplicate limit $k$."

\- ****Optimal Code:****

```python

def removeDuplicates(nums: list[int]) -> int:

    k = 2

    if len(nums) <= k:

        return len(nums)

    slow = k

    for fast in range(k, len(nums)):

        if nums[fast] != nums[slow - k]:

            nums[slow] = nums[fast]

            slow += 1

    return slow

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

---

**### 13. LC 283: Move Zeroes**

\- ****Interview Pitch:**** "Maintain \`slow\` as the write pointer for non-zero elements. When \`fast\` finds a non-zero element, swap \`nums[slow]\` and \`nums[fast]\` and increment \`slow\`. Swapping guarantees zero-preservation behind the slow pointer in a single pass."

\- ****Optimal Code:****

```python

def moveZeroes(nums: list[int]) -> None:

    slow = 0

    for fast in range(len(nums)):

        if nums[fast] != 0:

            nums[slow], nums[fast] = nums[fast], nums[slow]

            slow += 1

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Why swap instead of overwrite?**** Avoids a second pass to fill trailing zeros and minimizes write operations when the array already has no zeros.

---

**# Paradigm 4: Three-Way Partitioning**

---

**### 14. LC 75: Sort Colors (Dutch National Flag)**

\- ****Interview Pitch:**** "Partition the array into three sections using \`low\`, \`mid\`, and \`high\`. Invariant: elements $< 1$ are left of \`low\`, elements $> 1$ are right of \`high\`, and elements $== 1$ are between \`low\` and \`mid - 1\`. If \`nums[mid] == 0\`, swap with \`low\` and advance both. If \`nums[mid] == 1\`, advance \`mid\`. If \`nums[mid] == 2\`, swap with \`high\` and decrement \`high\` without advancing \`mid\`."

\- ****Optimal Code:****

```python

def sortColors(nums: list[int]) -> None:

    low, mid, high = 0, 0, len(nums) - 1

    while mid <= high:

        if nums[mid] == 0:

            nums[low], nums[mid] = nums[mid], nums[low]

            low += 1

            mid += 1

        elif nums[mid] == 1:

            mid += 1

        else:  # nums[mid] == 2

            nums[mid], nums[high] = nums[high], nums[mid]

            high -= 1

            # CRITICAL: Do NOT advance mid; new nums[mid] from high must be inspected!

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Top Interview Trap:**** Why not \`mid++\` when swapping with \`high\`? Because the element brought from \`high\` is uninspected (could be 0, 1, or 2).

---

**# Paradigm 5: Dual Sequence Pointers / Merging**

---

**### 15. LC 88: Merge Sorted Array**

\- ****Interview Pitch:**** "To merge in-place without $O(m)$ auxiliary space, we iterate ****backwards**** from index $m + n - 1$. Compare the largest available elements from \`nums1\` and \`nums2\`, placing the larger one at the back. When \`nums2\` runs out, we are done; if \`nums1\` runs out first, copy the remaining \`nums2\` elements."

\- ****Optimal Code:****

```python

def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:

    p1 = m - 1

    p2 = n - 1

    p = m + n - 1

    while p1 >= 0 and p2 >= 0:

        if nums1[p1] > nums2[p2]:

            nums1[p] = nums1[p1]

            p1 -= 1

        else:

            nums1[p] = nums2[p2]

            p2 -= 1

        p -= 1

    # If nums2 still has elements, flush them into nums1

    while p2 >= 0:

        nums1[p] = nums2[p2]

        p2 -= 1

        p -= 1

```

\- ****Complexity:**** $O(m + n)$ Time, $O(1)$ Space.

---

**### 16. LC 392: Is Subsequence**

\- ****Interview Pitch:**** "Use pointer \`i\` for \`s\` and \`j\` for \`t\`. Whenever \`s[i] == t[j]\`, advance \`i\`. Always advance \`j\`. If \`i == len(s)\`, all characters were found in relative order."

\- ****Optimal Code:****

```python

def isSubsequence(s: str, t: str) -> bool:

    i, j = 0, 0

    while i < len(s) and j < len(t):

        if s[i] == t[j]:

            i += 1

        j += 1

    return i == len(s)

```

\- ****Complexity:**** $O(|t|)$ Time, $O(1)$ Space.

\- ****Follow-up (Millions of \`s\` strings against fixed \`t\`):**** Precompute a HashMap of character indices for \`t\`: \`char -> [indices]\`. For each character in \`s\`, binary search (\`bisect_right\`) for the next available index.

---

**### 17. LC 986: Interval List Intersections**

\- ****Interview Pitch:**** "Compare intervals \`firstList[i]\` and \`secondList[j]\`. The overlap start is $\max(\text{start}_1, \text{start}_2)$, and the overlap end is $\min(\text{end}_1, \text{end}_2)$. If $\text{start} \le \text{end}$, an intersection exists. Advance the pointer whose interval ****ends earlier****, because it cannot intersect any future interval."

\- ****Optimal Code:****

```python

def intervalIntersection(firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:

    i, j = 0, 0

    res = []

    while i < len(firstList) and j < len(secondList):

        start = max(firstList[i][0], secondList[j][0])

        end = min(firstList[i][1], secondList[j][1])

        if start <= end:

            res.append([start, end])

        # Discard the interval that finishes first

        if firstList[i][1] < secondList[j][1]:

            i += 1

        else:

            j += 1

    return res

```

\- ****Complexity:**** $O(m + n)$ Time, $O(1)$ Extra Space.

---

**### 18. LC 844: Backspace String Compare**

\- ****Interview Pitch:**** "Instead of using a stack ($O(n)$ space), process both strings ****backwards****. Track the count of \`#\` characters to skip valid letters. Compare the next surviving character from each string. If they differ, return \`False\`."

\- ****Optimal Code:****

```python

def backspaceCompare(s: str, t: str) -> bool:

    def get_next_valid_char_index(string: str, idx: int) -> int:

        skip = 0

        while idx >= 0:

            if string[idx] == '#':

                skip += 1

            elif skip > 0:

                skip -= 1

            else:

                break

            idx -= 1

        return idx

    p1, p2 = len(s) - 1, len(t) - 1

    while p1 >= 0 or p2 >= 0:

        p1 = get_next_valid_char_index(s, p1)

        p2 = get_next_valid_char_index(t, p2)

        if p1 >= 0 and p2 >= 0:

            if s[p1] != t[p2]:

                return False

        elif (p1 >= 0) != (p2 >= 0):

            return False

        p1 -= 1

        p2 -= 1

    return True

```

\- ****Complexity:**** $O(|s| + |t|)$ Time, $O(1)$ Space.

---

**# Paradigm 6: Cycle Detection (Floyd's Tortoise and Hare)**

---

**### 19. LC 287: Find the Duplicate Number**

\- ****Interview Pitch:**** "Given $n + 1$ integers in range $[1, n]$, by Pigeonhole Principle at least one duplicate exists. Because values are in range $[1, n]$, each value points to a valid index: \`index -> nums[index]\`. This forms a functional graph where a duplicate value has multiple incoming edges, forming a cycle. We detect the cycle entry using Floyd's Tortoise and Hare in $O(n)$ time and $O(1)$ space without mutating the array."

\- ****Optimal Code:****

```python

def findDuplicate(nums: list[int]) -> int:

    # Phase 1: Detect intersection inside cycle

    slow = nums[0]

    fast = nums[0]

    while True:

        slow = nums[slow]

        fast = nums[nums[fast]]

        if slow == fast:

            break

    # Phase 2: Find entrance to cycle

    slow = nums[0]

    while slow != fast:

        slow = nums[slow]

        fast = nums[fast]

    return slow

```

\- ****Complexity:**** $O(n)$ Time, $O(1)$ Space.

\- ****Proof:**** Let distance to cycle start be $D$, cycle length $C$, distance from cycle start to meeting point $K$.

  $\text{fast distance} = 2 \times \text{slow distance} \implies D + mC + K = 2(D + nC + K) \implies D = (m - 2n)C - K$.

  Advancing one pointer from index 0 and one from the meeting point at identical speeds will meet exactly at the cycle entrance after $D$ steps.

---

**## ⚡ Master Complexity & Cheat Matrix**

\| Problem | Paradigm | Brute Force | Optimal Time | Space |

\| :--- | :--- | :--- | :--- | :--- |

\| ****LC 125. Valid Palindrome**** | Opposite Ends | $O(n)$ space | $O(n)$ | $O(1)$ |

\| ****LC 680. Valid Palindrome II**** | Opposite Ends (Skip 1) | $O(n^2)$ | $O(n)$ | $O(1)$ |

\| ****LC 167. Two Sum II**** | Opposite Ends | $O(n^2)$ | $O(n)$ | $O(1)$ |

\| ****LC 15. 3Sum**** | Sort + Two Sum II | $O(n^3)$ | $O(n^2)$ | $O(1)$* |

\| ****LC 16. 3Sum Closest**** | Sort + Two Sum II | $O(n^3)$ | $O(n^2)$ | $O(1)$* |

\| ****LC 18. 4Sum ($k$-Sum)**** | Recursion + Two Sum II | $O(n^4)$ | $O(n^3)$ | $O(1)$* |

\| ****LC 977. Squares of Sorted Array**** | Opposite Ends (Backwards) | $O(n \log n)$ | $O(n)$ | $O(1)$* |

\| ****LC 881. Boats to Save People**** | Greedy Opposite Ends | $O(n^2)$ | $O(n \log n)$ | $O(1)$ |

\| ****LC 11. Container With Most Water**** | Greedy Bottleneck | $O(n^2)$ | $O(n)$ | $O(1)$ |

\| ****LC 42. Trapping Rain Water**** | Convergent Bottleneck | $O(n^2)$ | $O(n)$ | $O(1)$ |

\| ****LC 26. Remove Duplicates**** | Fast & Slow | $O(n)$ space | $O(n)$ | $O(1)$ |

\| ****LC 80. Remove Duplicates II**** | Fast & Slow ($k$-lookback) | $O(n)$ space | $O(n)$ | $O(1)$ |

\| ****LC 283. Move Zeroes**** | Fast & Slow | $O(n)$ space | $O(n)$ | $O(1)$ |

\| ****LC 75. Sort Colors**** | 3-Way Partition | $O(n \log n)$ | $O(n)$ | $O(1)$ |

\| ****LC 88. Merge Sorted Array**** | Dual Pointers (Backwards) | $O((m+n) \log(m+n))$ | $O(m + n)$ | $O(1)$ |

\| ****LC 392. Is Subsequence**** | Dual Pointers | $O(|t|^2)$ | $O(|t|)$ | $O(1)$ |

\| ****LC 986. Interval Intersections**** | Dual Pointers | $O(m \cdot n)$ | $O(m + n)$ | $O(1)$ |

\| ****LC 844. Backspace String Compare**** | Backwards Pointers | $O(m + n)$ space | $O(m + n)$ | $O(1)$ |

\| ****LC 287. Duplicate Number**** | Floyd's Cycle Detection | $O(n^2)$ or $O(n)$ space | $O(n)$ | $O(1)$ |

---

**## 🧠 SDE-2 Interview Communication Framework**

When presenting a two-pointer solution, state your reasoning in this exact order:

```text

1. Brute Force Benchmark

   "The naive approach checks all pairs/subarrays, costing O(n²)..."

       ↓

2. Identify Monotonicity or Invariant

   "Because the array is sorted / bounded by the shorter wall / elements map to indices..."

       ↓

3. State the Pointer Movement Rule

   "Moving pointer X inward eliminates all candidates with index Y because..."

       ↓

4. Prove Search Space Completeness

   "No valid solution can be missed because of [mathematical inequality / invariant]."

       ↓

5. Confirm Complexities & Edge Cases

   "Each element is visited at most twice → O(n) time, O(1) auxiliary space."

```

---

**## ⚠️ High-Frequency Traps & Checklist**

1. ****Loop Terminations:****

   \- Use \`while l < r\` for distinct element pairs/boundaries (LC 11, 15, 167).

   \- Use \`while l <= r\` when a single center element can still be processed (LC 977, 881).

   \- Use \`while mid <= high\` in Dutch National Flag because element at \`high\` is unvisited.

2. ****Duplicate Skipping in $k$-Sum:****

   \- Always check \`i > 0 and nums[i] == nums[i - 1]\` (compare to PREVIOUS, not NEXT).

   \- Advance inner pointers BEFORE skipping duplicates: \`l += 1; r -= 1\` followed by \`while l < r and nums[l] == nums[l - 1]: l += 1\`.

3. ****In-place Overwrite Order:****

   \- When merging or modifying where existing front values are needed, ****work from the back**** (LC 88, LC 977).

4. ****Skipping in Dutch National Flag:****

   \- DO NOT increment \`mid\` after swapping with \`high\`. The swapped element from \`high\` has not been evaluated yet.

---

**## ⭐ Flashcard Memory Triggers**

```text

Sorted Two Sum / 3Sum

→ Sum is monotonic: sum < target ? l++ : r--

→ 3Sum = Sort + Fix anchor + Two Sum II + Skip duplicates

Valid Palindrome II (1 skip allowed)

→ On first mismatch: check(l + 1, r) OR check(l, r - 1)

Container With Most Water

→ Move the SHORTER line inward (bottleneck principle)

Trapping Rain Water

→ Water = min(L_max, R_max) - height[i]

→ Advance whichever side has smaller max; O(1) space

Remove Duplicates (at most k)

→ nums[fast] != nums[slow - k] ? nums[slow] = nums[fast], slow++

Sort Colors (0, 1, 2)

→ 0: swap(low, mid), low++, mid++

→ 1: mid++

→ 2: swap(mid, high), high-- (do NOT advance mid!)

Merge Sorted Array (In-Place)

→ Fill from back: p = m + n - 1

Interval Intersections

→ Overlap = [max(start1, start2), min(end1, end2)]

→ Advance whichever interval ENDS earlier

Backspace String Compare O(1) space

→ Iterate backwards; accumulate '#' skip counters

Duplicate Number (LC 287)

→ Functional graph index -> nums[index]

→ Floyd's Tortoise & Hare: 2(D + K) = D + mC + K

```