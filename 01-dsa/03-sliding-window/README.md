# Sliding Window — Complete Interview Mastery Sheet

A battle-tested, high-yield interview revision guide for **Sliding Window**. Covers the core sliding window taxonomies, canonical problems (including the 6 fundamental patterns), mathematical invariants, SDE-2 interview scripts, and deep-dive follow-ups.

---

## 📌 Pattern Recognition & Paradigm Taxonomy

Sliding Window converts quadratic nested loops ($O(n^2)$) on **contiguous subarrays or substrings** into linear time ($O(n)$) by maintaining a dynamic window state and adjusting boundaries incrementally rather than recomputing from scratch.

```text
                               ┌── 1. Running State / Extreme ──── [LC 121]
                               ├── 2. Dynamic Window (Maximize) ── [LC 3, LC 424, LC 1004]
SLIDING WINDOW PARADIGMS ──────┼── 3. Fixed Window Size (K)     ── [LC 567, LC 438]
                               ├── 4. Dynamic Window (Minimize) ── [LC 76, LC 209]
                               ├── 5. Subarray Counting (atMost)── [LC 713, LC 992]
                               └── 6. Monotonic Deque Window    ── [LC 239]
```

### Pattern Recognition Matrix

| If the problem asks for... | Window Type | Strategy / Invariant |
| :--- | :--- | :--- |
| **Max profit with single buy/sell** | **Running Extreme / State** | Track minimum price seen so far; sell today if profit beats max. |
| **Longest substring with unique/distinct chars** | **Dynamic (Maximize)** | Expand `r` freely; when violation occurs, shrink `l` until valid. |
| **Longest substring with at most $k$ changes** | **Dynamic + Max Frequency** | Valid condition: $\text{window\_len} - \text{max\_freq} \le k$. |
| **Anagram / Permutation of pattern in string** | **Fixed Window (`len(p)`)** | Slide window of fixed length `k`; maintain character match count. |
| **Shortest substring covering all target characters** | **Dynamic (Minimize)** | Expand `r` until window satisfies target; shrink `l` while valid to find minimal length. |
| **Smallest subarray with sum $\ge$ target** | **Dynamic (Minimize)** | Add `nums[r]` to running sum; while `sum >= target`, record min len and subtract `nums[l]`. |
| **Exact $K$ distinct elements count** | **Exact via $\text{atMost}(K)$** | $\text{exactly}(K) = \text{atMost}(K) - \text{atMost}(K - 1)$. |
| **Maximum/Minimum in every sliding window of size $K$** | **Monotonic Deque** | Keep elements monotonically decreasing in deque; pop out-of-bound indices from front. |

---

## 🗺️ Master Question Map

| # | Problem | Frequency / Company | Window Paradigm | Time | Space |
|---|---|---|---|---|---|
| 1 | **[LC 121. Best Time to Buy and Sell Stock](#1-lc-121-best-time-to-buy-and-sell-stock)** | Meta, Amazon, Google | Running Extreme / 2-Pointer | $O(n)$ | $O(1)$ |
| 2 | **[LC 3. Longest Substring Without Repeating Characters](#2-lc-3-longest-substring-without-repeating-characters)** | Meta, Amazon, MSFT | Dynamic Window (Maximize) | $O(n)$ | $O(\min(n, m))$ |
| 3 | **[LC 424. Longest Repeating Character Replacement](#3-lc-424-longest-repeating-character-replacement)** | Google, Amazon | Dynamic Window + Max Freq | $O(n)$ | $O(1)$ (26 chars) |
| 4 | **[LC 567. Permutation in String](#4-lc-567-permutation-in-string)** | Meta, Amazon, Apple | Fixed Window (`len(s1)`) | $O(n)$ | $O(1)$ |
| 5 | **[LC 438. Find All Anagrams in a String](#5-lc-438-find-all-anagrams-in-a-string)** | Meta, Bloomberg | Fixed Window (`len(p)`) | $O(n)$ | $O(1)$ |
| 6 | **[LC 76. Minimum Window Substring](#6-lc-76-minimum-window-substring--deep-dive)** | Meta (Top 3), Google, Uber | Dynamic Window (Minimize) | $O(n)$ | $O(1)$ or $O(k)$ |
| 7 | **[LC 209. Minimum Size Subarray Sum](#7-lc-209-minimum-size-subarray-sum)** | Google, Amazon | Dynamic Window (Minimize) | $O(n)$ | $O(1)$ |
| 8 | **[LC 1004. Max Consecutive Ones III](#8-lc-1004-max-consecutive-ones-iii)** | Meta (High Frequency) | Dynamic Window ($\le k$ zeros) | $O(n)$ | $O(1)$ |
| 9 | **[LC 713. Subarray Product Less Than K](#9-lc-713-subarray-product-less-than-k)** | Amazon, Bloomberg | Subarray Counting | $O(n)$ | $O(1)$ |
| 10 | **[LC 239. Sliding Window Maximum](#10-lc-239-sliding-window-maximum)** | Google, Amazon, Citadel | Monotonic Deque | $O(n)$ | $O(k)$ |
| 11 | **[LC 992. Subarrays with K Different Integers](#11-lc-992-subarrays-with-k-different-integers)** | Google (Hard Favorite) | Exact $K = \text{atMost}(K) - \text{atMost}(K-1)$ | $O(n)$ | $O(k)$ |

---

# Paradigm 1: Running State / Extreme

---

### 1. LC 121: Best Time to Buy and Sell Stock
- **Core Pattern:** Running Minimum / Two-Pointer Sliding Window
- **30-Second Pitch:**  
  > "Instead of checking every buy/sell pair in $O(n^2)$, we can maintain a running minimum buy price as we scan from left to right. For each day, the potential profit is `price[i] - min_price`. We update our maximum profit greedily in $O(n)$ time and $O(1)$ space."
- **Approaches:**
  - **Brute Force:** Compare every pair $(i, j)$ with $i < j$ $\implies$ $O(n^2)$ time, $O(1)$ space.
  - **Optimal (One Pass):** Track running minimum and record `max_profit = max(max_profit, price - min_price)` $\implies$ $O(n)$ time, $O(1)$ space.
- **Optimal Code:**
```python
def maxProfit(prices: list[int]) -> int:
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit
```
- **Two-Pointer Formulation (Alternative View):**
```python
def maxProfit(prices: list[int]) -> int:
    l, r = 0, 1  # l: buy, r: sell
    max_profit = 0
    while r < len(prices):
        if prices[r] > prices[l]:
            max_profit = max(max_profit, prices[r] - prices[l])
        else:
            l = r  # found a new cheaper buying day
        r += 1
    return max_profit
```
- **Complexity:** $O(n)$ Time, $O(1)$ Space.
- **Edge Cases:** Strictly decreasing prices (`[7, 6, 4, 3, 1]` $\to$ `0`), single day (`[5]` $\to$ `0`).

---

# Paradigm 2: Dynamic Window (Maximize Length)

---

### 2. LC 3: Longest Substring Without Repeating Characters
- **Core Pattern:** Variable-Size Window + Set/Map
- **30-Second Pitch:**  
  > "We use a sliding window `[l, r]`. We expand `r` adding characters to a hash map storing the most recent index of each character. If `s[r]` was already seen inside the current window (`last_seen[s[r]] >= l`), we jump `l` directly to `last_seen[s[r]] + 1`. This guarantees each character is processed in $O(1)$, giving $O(n)$ time."
- **Approaches:**
  - **Brute Force:** Check all $O(n^2)$ substrings for unique characters $\implies$ $O(n^3)$ or $O(n^2)$ time with set.
  - **Sliding Window + Set:** While `s[r]` in set, `set.remove(s[l]); l += 1` $\implies$ $O(2n) = O(n)$ time.
  - **Sliding Window + Index Map (Optimal Jump):** Jump `l` directly past previous duplicate index $\implies$ strictly $n$ steps, $O(n)$ time, $O(\min(n, \Sigma))$ space.
- **Optimal Code:**
```python
def lengthOfLongestSubstring(s: str) -> int:
    last_seen = {}
    l = 0
    max_len = 0

    for r, char in enumerate(s):
        if char in last_seen and last_seen[char] >= l:
            l = last_seen[char] + 1
        last_seen[char] = r
        max_len = max(max_len, r - l + 1)

    return max_len
```
- **Complexity:** $O(n)$ Time, $O(\min(n, m))$ Space where $m$ is character set size ($O(1)$ for ASCII).
- **Key Trap:** Must ensure `last_seen[char] >= l` so you never move `l` backwards for duplicates seen outside the active window!

---

### 3. LC 424: Longest Repeating Character Replacement
- **Core Pattern:** Dynamic Window + Max Frequency Tracking
- **30-Second Pitch:**  
  > "A window `[l, r]` can be converted into identical characters using at most $k$ replacements if:
  > $$\text{window\_length} - \text{count}(\text{most\_frequent\_char}) \le k$$
  > As we expand `r`, we update character counts and keep a running `max_freq`. If `(r - l + 1) - max_freq > k`, we shrink by moving `l` forward by 1. Because we only care about finding a window strictly larger than our current best, we do not even need to decrement `max_freq` when shrinking!"
- **Approaches:**
  - **Brute Force:** Check all substrings, find most frequent character, check if non-matching count $\le k$ $\implies$ $O(n^2 \cdot 26)$ time.
  - **Optimal Sliding Window:** One pass expansion $\implies$ $O(n)$ time, $O(26) = O(1)$ space.
- **Optimal Code:**
```python
def characterReplacement(s: str, k: int) -> int:
    count = {}
    max_freq = 0
    l = 0
    max_len = 0

    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1
        max_freq = max(max_freq, count[s[r]])

        # If replacements needed exceed k, shrink window from left
        while (r - l + 1) - max_freq > k:
            count[s[l]] -= 1
            l += 1

        max_len = max(max_len, r - l + 1)

    return max_len
```
- **Why `max_freq` does NOT need to be decremented when shrinking (Top Interview Follow-up):**
  > "A smaller `max_freq` can only produce a window smaller than or equal to our already recorded `max_len`. To achieve a strictly larger valid window, we need a strictly larger `max_freq`. Thus, keeping a historical non-decreasing `max_freq` never invalidates the maximum window answer."
- **Complexity:** $O(n)$ Time, $O(1)$ Space.

---

### 8. LC 1004: Max Consecutive Ones III
- **Core Pattern:** Dynamic Window ($\le k$ zeros)
- **30-Second Pitch:**  
  > "This is isomorphic to LC 424: find the longest subarray containing at most $k$ zeros. Expand `r` and count zeros. When `zeros > k`, advance `l` until `zeros <= k`. The maximum window size `r - l + 1` is our answer."
- **Optimal Code:**
```python
def longestOnes(nums: list[int], k: int) -> int:
    l = 0
    zeros = 0
    max_len = 0

    for r in range(len(nums)):
        if nums[r] == 0:
            zeros += 1

        while zeros > k:
            if nums[l] == 0:
                zeros -= 1
            l += 1

        max_len = max(max_len, r - l + 1)

    return max_len
```
- **Complexity:** $O(n)$ Time, $O(1)$ Space.

---

# Paradigm 3: Fixed-Size Frequency Window

---

### 4. LC 567: Permutation in String
- **Core Pattern:** Fixed-Size Window (`len(s1)`) + Character Match Count
- **30-Second Pitch:**  
  > "A permutation of `s1` exists in `s2` if and only if any contiguous substring of length `len(s1)` has the exact same character frequency counts as `s1`. We use a fixed-size window of length `k = len(s1)` and maintain a `matches` counter across the 26 lowercase characters. Sliding the window updates counts in $O(1)$ per character, achieving $O(n)$ overall time and $O(1)$ space."
- **Approaches:**
  - **Brute Force:** Generate all permutations of `s1` ($O(k!)$) or sort each $k$-length window ($O((n - k) \cdot k \log k)$).
  - **Fixed Window with Match Count (Optimal):** Maintain exact match count of identical frequencies across 26 letters $\implies$ $O(n)$ time, $O(1)$ space.
- **Optimal Code:**
```python
def checkInclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False

    s1_count = [0] * 26
    s2_count = [0] * 26

    for i in range(len(s1)):
        s1_count[ord(s1[i]) - ord('a')] += 1
        s2_count[ord(s2[i]) - ord('a')] += 1

    matches = sum(1 for i in range(26) if s1_count[i] == s2_count[i])

    l = 0
    for r in range(len(s1), len(s2)):
        if matches == 26:
            return True

        # Add s2[r] to window
        idx = ord(s2[r]) - ord('a')
        s2_count[idx] += 1
        if s1_count[idx] == s2_count[idx]:
            matches += 1
        elif s1_count[idx] + 1 == s2_count[idx]:
            matches -= 1

        # Remove s2[l] from window
        idx = ord(s2[l]) - ord('a')
        s2_count[idx] -= 1
        if s1_count[idx] == s2_count[idx]:
            matches += 1
        elif s1_count[idx] - 1 == s2_count[idx]:
            matches -= 1

        l += 1

    return matches == 26
```
- **Complexity:** $O(|s2|)$ Time, $O(1)$ Space.
- **Interview Pro-Tip:** Comparing the two 26-element arrays directly (`s1_count == s2_count`) also runs in $O(26 \cdot |s2|) = O(n)$ time and is faster to write if under severe interview time limits!

---

### 5. LC 438: Find All Anagrams in a String
- **Core Pattern:** Fixed-Size Window (`len(p)`)
- **30-Second Pitch:**  
  > "Identical to LC 567, but instead of returning on the first match, we collect all start indices `l` whenever the window frequencies match `p`'s frequencies."
- **Optimal Code:**
```python
def findAnagrams(s: str, p: str) -> list[int]:
    if len(p) > len(s):
        return []

    p_count = [0] * 26
    s_count = [0] * 26
    for i in range(len(p)):
        p_count[ord(p[i]) - ord('a')] += 1
        s_count[ord(s[i]) - ord('a')] += 1

    res = [0] if p_count == s_count else []

    l = 0
    for r in range(len(p), len(s)):
        s_count[ord(s[r]) - ord('a')] += 1
        s_count[ord(s[l]) - ord('a')] -= 1
        l += 1
        if s_count == p_count:
            res.append(l)

    return res
```
- **Complexity:** $O(|s| \cdot 26) = O(|s|)$ Time, $O(1)$ Space.

---

# Paradigm 4: Dynamic Window (Minimize Length)

---

### 6. LC 76: Minimum Window Substring — Deep Dive
- **Core Pattern:** Variable-Size Window (Expand to satisfy, shrink to minimize)
- **Difficulty:** Hard
- **30-Second Pitch:**  
  > "We maintain target frequencies in `count_t` and track how many unique character requirements are fulfilled with `have` and `need`. We expand `r` until `have == need` (valid window). Then, while still valid, we update our minimal window and shrink `l` to discard unnecessary characters. Runs in $O(|s| + |t|)$ time and $O(1)$ auxiliary space."

```text
s = "ADOBECODEBANC", t = "ABC"

[A D O B E C] O D E B A N C  --> Valid (contains A, B, C). Length = 6.
 A [D O B E C] O D E B A N C  --> Shrink left: missing 'A', invalid!
 A D O B E C O D E [B A N C]  --> Expand & shrink again: "BANC", Length = 4 (MINIMAL!)
```

- **Optimal Code:**
```python
def minWindow(s: str, t: str) -> str:
    if not t or not s:
        return ""

    target_counts = {}
    for c in t:
        target_counts[c] = target_counts.get(c, 0) + 1

    window_counts = {}
    have, need = 0, len(target_counts)
    res_len = float('inf')
    res_range = (-1, -1)
    l = 0

    for r, char in enumerate(s):
        # 1. Expand right
        window_counts[char] = window_counts.get(char, 0) + 1
        if char in target_counts and window_counts[char] == target_counts[char]:
            have += 1

        # 2. Shrink left while window is valid
        while have == need:
            # Update best answer
            if (r - l + 1) < res_len:
                res_len = r - l + 1
                res_range = (l, r)

            # Pop s[l] out of window
            left_char = s[l]
            window_counts[left_char] -= 1
            if left_char in target_counts and window_counts[left_char] < target_counts[left_char]:
                have -= 1
            l += 1

    l, r = res_range
    return s[l : r + 1] if res_len != float('inf') else ""
```
- **Invariant & Correctness Proof:**
  1. `have` only increments when `window_counts[char] == target_counts[char]` (prevents double-counting duplicate characters).
  2. The window is expanded only as much as necessary to satisfy `need`.
  3. Left-pointer shrinking explores every candidate local minimum for the given right endpoint.
- **Complexity:** $O(|s| + |t|)$ Time (each pointer advances at most $|s|$ times), $O(1)$ Space (at most 52 ASCII letters).

---

### 7. LC 209: Minimum Size Subarray Sum
- **Core Pattern:** Positive-Window Shrink (`sum >= target`)
- **30-Second Pitch:**  
  > "Because all numbers are positive, the running sum is strictly monotonic as we expand or contract. We expand `r`, adding `nums[r]` to `curr_sum`. Whenever `curr_sum >= target`, we record the minimum window length `r - l + 1` and contract `l` while maintaining `curr_sum >= target`. Achieves $O(n)$ time and $O(1)$ space."
- **Approaches:**
  - **Brute Force:** Check all subarrays $\implies$ $O(n^2)$ time.
  - **Binary Search on Prefix Sums:** For each start $i$, binary search for smallest end $j$ $\implies$ $O(n \log n)$ time.
  - **Two Pointers / Sliding Window (Optimal):** Monotonic window shrink $\implies$ $O(n)$ time, $O(1)$ space.
- **Optimal Code:**
```python
def minSubArrayLen(target: int, nums: list[int]) -> int:
    l = 0
    curr_sum = 0
    min_len = float('inf')

    for r in range(len(nums)):
        curr_sum += nums[r]

        while curr_sum >= target:
            min_len = min(min_len, r - l + 1)
            curr_sum -= nums[l]
            l += 1

    return min_len if min_len != float('inf') else 0
```
- **Complexity:** $O(n)$ Time, $O(1)$ Space.
- **Critical Interview Caveat (Negative Numbers):**  
  > "If the array contains negative numbers, monotonicity is broken (adding a number could decrease sum, subtracting could increase it). The sliding window approach **fails**. We must instead use a Prefix Sum + Monotonic Deque / Hash Map in $O(n)$ (LC 862)."

---

# Paradigm 5: Subarray Counting & Exact-$K$

---

### 9. LC 713: Subarray Product Less Than K
- **Core Pattern:** Contiguous Subarray Counting (`r - l + 1`)
- **30-Second Pitch:**  
  > "All elements are positive. We expand `r` multiplying into `product`. While `product >= k`, divide by `nums[l]` and increment `l`. The number of valid subarrays ending *strictly at index `r`* is exactly `r - l + 1`. Summing this across all `r` counts all valid subarrays in $O(n)$ time."
- **Optimal Code:**
```python
def numSubarrayProductLessThanK(nums: list[int], k: int) -> int:
    if k <= 1:
        return 0  # Since elements are >= 1, product cannot be strictly less than 1

    prod = 1
    l = 0
    count = 0

    for r in range(len(nums)):
        prod *= nums[r]
        while prod >= k:
            prod //= nums[l]
            l += 1
        count += (r - l + 1)

    return count
```
- **Complexity:** $O(n)$ Time, $O(1)$ Space.

---

### 11. LC 992: Subarrays with K Different Integers
- **Core Pattern:** Exact $K$ via $\text{atMost}(K) - \text{atMost}(K - 1)$
- **Difficulty:** Hard (Google Favorite)
- **30-Second Pitch:**  
  > "Finding contiguous subarrays with *exactly* $k$ distinct elements is difficult with standard sliding window because expanding or shrinking both break monotonicity. However, finding subarrays with *at most* $k$ distinct integers is straightforward: for every `r`, valid subarrays ending at `r` is `r - l + 1`. The answer is simply:
  > $$\text{exactly}(K) = \text{atMost}(K) - \text{atMost}(K - 1)$$
  > Solved in two linear passes with $O(n)$ time and $O(k)$ space."
- **Optimal Code:**
```python
def subarraysWithKDistinct(nums: list[int], k: int) -> int:
    def atMost(k: int) -> int:
        count = {}
        l = 0
        total = 0
        for r in range(len(nums)):
            count[nums[r]] = count.get(nums[r], 0) + 1
            while len(count) > k:
                count[nums[l]] -= 1
                if count[nums[l]] == 0:
                    del count[nums[l]]
                l += 1
            total += (r - l + 1)
        return total

    return atMost(k) - atMost(k - 1)
```
- **Complexity:** $O(n)$ Time, $O(k)$ Space.

---

# Paradigm 6: Monotonic Deque Window

---

### 10. LC 239: Sliding Window Maximum
- **Core Pattern:** Monotonic Decreasing Deque
- **Difficulty:** Hard
- **30-Second Pitch:**  
  > "To find the maximum in every sliding window of size $k$ in $O(n)$ time, we use a double-ended queue (`deque`) storing indices. We maintain two invariants: indices in the deque are within the current window (`deque[0] > i - k`), and elements in the deque are in strictly decreasing order. When adding `nums[i]`, we pop all smaller elements from the back because they can never be the maximum in this or any future window."
- **Optimal Code:**
```python
from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    q = deque()  # stores indices
    res = []

    for i, n in enumerate(nums):
        # 1. Pop elements smaller than current from back (maintain decreasing order)
        while q and nums[q[-1]] < n:
            q.pop()

        q.append(i)

        # 2. Pop index if it is outside current window
        if q[0] <= i - k:
            q.popleft()

        # 3. Add to result once first window of size k is formed
        if i >= k - 1:
            res.append(nums[q[0]])

    return res
```
- **Complexity:** $O(n)$ Time (each index pushed and popped at most once), $O(k)$ Space.

---

## ⚡ Master Complexity & Cheat Matrix

| Problem | Paradigm | Brute Force | Optimal Time | Space |
| :--- | :--- | :--- | :--- | :--- |
| **LC 121. Buy/Sell Stock** | Running Extreme | $O(n^2)$ | **$O(n)$** | **$O(1)$** |
| **LC 3. Longest Substring Without Repeating** | Dynamic (Maximize) | $O(n^2)$ | **$O(n)$** | **$O(1)$** or $O(\min(n, m))$ |
| **LC 424. Character Replacement** | Dynamic + Max Freq | $O(26n^2)$ | **$O(n)$** | **$O(1)$** (26 chars) |
| **LC 567. Permutation in String** | Fixed Window (`len(s1)`) | $O(k!)$ / $O(nk \log k)$| **$O(n)$** | **$O(1)$** |
| **LC 438. Find All Anagrams** | Fixed Window (`len(p)`) | $O(n \cdot k)$ | **$O(n)$** | **$O(1)$** |
| **LC 76. Minimum Window Substring** | Dynamic (Minimize) | $O(n^3)$ | **$O(n)$** | **$O(1)$** (ASCII) |
| **LC 209. Minimum Size Subarray Sum** | Dynamic (Minimize) | $O(n^2)$ | **$O(n)$** | **$O(1)$** |
| **LC 1004. Max Consecutive Ones III** | Dynamic ($\le k$ zeros) | $O(n^2)$ | **$O(n)$** | **$O(1)$** |
| **LC 713. Subarray Product Less Than K** | Subarray Counting | $O(n^2)$ | **$O(n)$** | **$O(1)$** |
| **LC 239. Sliding Window Maximum** | Monotonic Deque | $O(n \cdot k)$ | **$O(n)$** | **$O(k)$** |
| **LC 992. K Different Integers** | Exact $K$ ($\text{atMost}$) | $O(n^2)$ | **$O(n)$** | **$O(k)$** |

---

## 🧠 SDE-2 Interview Communication Framework

When presenting a sliding window solution to an interviewer:

```text
1. Define Contiguous Property & Brute Force
   "The problem asks for a contiguous subarray/substring. A brute force generates all O(n²) windows..."
       ↓
2. Establish the Invariant
   "As right expands, the window state changes monotonically (e.g., sum increases, characters accumulate)..."
       ↓
3. Formulate the Two-Pointers Rule
   "We expand r to explore, and shrink l only when the constraint is violated / satisfied..."
       ↓
4. Prove Amortized O(n) Runtime
   "Although there is a while loop inside the for loop, each pointer advances at most n times.
    Total pointer movements ≤ 2n → Strictly O(n) amortized time."
       ↓
5. Check Negative Numbers & Edge Cases
   "If numbers can be negative, monotonicity is broken and standard sliding window fails;
    we would need Prefix Sums + Monotonic Deque."
```

---

## ⚠️ High-Frequency Traps & Checklist

1. **Fixed vs. Variable Window Setup:**
   - In fixed windows (LC 567, 438), initialize the first `k` elements first, then loop `for r in range(k, n)`.
2. **Duplicate Map Jumps:**
   - When jumping `l = last_seen[char] + 1` in LC 3, ALWAYS guard with `last_seen[char] >= l` so `l` never moves backwards.
3. **Decreasing `max_freq` in LC 424:**
   - You DO NOT need to decrement `max_freq` when shrinking `l`. We only care about beating our recorded best.
4. **Monotonicity Breakdown:**
   - Sliding window for subarray sums (LC 209, 713) **only works for positive numbers**. For negative values, use Prefix Sums + Hash Map / Monotonic Deque.
5. **Exact $K$ Trick:**
   - Any question asking for *exact* $K$ condition where standard window fails can usually be solved by $\text{atMost}(K) - \text{atMost}(K - 1)$ (LC 992, LC 1248).

---

## ⭐ Flashcard Memory Triggers

```text
Best Time to Buy & Sell Stock
→ Running minimum: profit = max(profit, price - min_price)

Longest Substring Without Repeating Chars
→ last_seen[c] >= l ? l = last_seen[c] + 1 : expand r

Longest Repeating Character Replacement
→ (r - l + 1) - max_freq <= k
→ No need to decrement max_freq when l shrinks!

Permutation in String / Anagrams
→ Fixed window size len(pattern)
→ Compare 26-char frequency arrays or maintain matches == 26

Minimum Window Substring
→ Expand r until have == need
→ Shrink l while have == need to minimize; update best (start, end)

Minimum Size Subarray Sum
→ Positive numbers only: curr_sum += nums[r]
→ while curr_sum >= target: update min_len, curr_sum -= nums[l], l++

Subarray Product Less Than K
→ prod *= nums[r]; while prod >= k: prod //= nums[l], l++
→ Valid subarrays ending at r = (r - l + 1)

Exact K Distinct Elements
→ exactly(K) = atMost(K) - atMost(K - 1)

Sliding Window Maximum
→ Monotonic Decreasing Deque storing indices
→ Pop smaller from back; pop out-of-bounds from front; peek front
```
