# 42. Trapping Rain Water — Interview Cheat Sheet

## 1. The 30-Second Interview Pitch
> "For any index $i$, the water trapped above it is constrained by the shorter of its two tallest boundaries minus its own height:
> $$\text{water}[i] = \min(\text{max\_left}, \text{max\_right}) - \text{height}[i]$$
> Rather than spending $O(n)$ space storing prefix and suffix maximums, we can use two pointers moving inward. Whichever boundary is shorter acts as the bottleneck for that side, so we can calculate its trapped water immediately in $O(1)$ extra space."

---

## 2. Approach Progression (Brute Force to Optimal)

### Approach 1: Brute Force
- **Idea:** For every index $i$, scan left to find `max_left` and right to find `max_right`.
- **Time Complexity:** $O(n^2)$
- **Space Complexity:** $O(1)$

### Approach 2: Dynamic Programming (Prefix & Suffix Max)
- **Idea:** Precompute `left_max[i]` (left-to-right) and `right_max[i]` (right-to-left). Trapped water is $\sum (\min(\text{left\_max}[i], \text{right\_max}[i]) - \text{height}[i])$.
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(n)$

### Approach 3: Monotonic Decreasing Stack
- **Idea:** Compute water horizontally (layer-by-layer). When a bar is taller than the stack top, pop the bottom of the depression and compute bounded volume with the new top (left boundary) and current bar (right boundary).
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(n)$

### Approach 4: Two Pointers (Most Optimal)
- **Idea:** Shrink boundaries from ends. If `height[left] < height[right]`, `left_max` is strictly the bottleneck for `left` because there exists a taller bar on the right.
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(1)$

---

## 3. Optimal Code (Python)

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

---

## 4. The Core Invariant (Proof of Correctness)
When `height[left] < height[right]`:
1. Even if we haven't visited all bars between `left` and `right`, we already know `height[right]` exists and is $> \text{height}[left]$.
2. Therefore, the true maximum to the right of `left` is at least $\ge \text{height}[right] > \text{height}[left]$.
3. Since `left_max < height[right]`, the bottleneck is guaranteed to be `left_max`.
4. We can safely finalize the water above `height[left]` without exploring the rest of the array.

---

## 5. Critical Edge Cases to Discuss
- **$n < 3$:** `[]`, `[1]`, `[2, 1]` $\rightarrow$ cannot trap any water (returns `0`).
- **Monotonically Increasing / Decreasing:** `[1, 2, 3, 4, 5]` or `[5, 4, 3, 2, 1]` $\rightarrow$ returns `0`.
- **Flat Elevation:** `[3, 3, 3, 3]` $\rightarrow$ returns `0`.
- **Valley with internal zeroes:** `[3, 0, 0, 2, 0, 4]` $\rightarrow$ handles dips correctly.

---

## 6. Comparison Matrix & Related Problems

| Problem | Key Pattern | Time | Space |
| :--- | :--- | :--- | :--- |
| **42. Trapping Rain Water** | Two Pointers (Inward) | $O(n)$ | $O(1)$ |
| **11. Container With Most Water** | Two Pointers (Greedy shrink) | $O(n)$ | $O(1)$ |
| **84. Largest Rectangle in Histogram** | Monotonic Stack | $O(n)$ | $O(n)$ |
| **407. Trapping Rain Water II (3D)** | Min-Heap Priority Queue + BFS | $O(M \cdot N \log(M \cdot N))$ | $O(M \cdot N)$ |

---

## 7. Top Interview Follow-Up Questions & How to Answer Them

### Follow-Up 1: "What if this is in 3D (a 2D elevation grid)?" (LC 407)
- **Interviewer's Goal:** Check if you recognize that 2 pointers no longer work because water spills out in 4 directions.
- **Answer:**
  1. Water spills from the lowest boundary cell on the perimeter inward.
  2. Push all perimeter boundary cells into a **Min-Heap (Priority Queue)** storing `(height, r, c)` and mark them visited.
  3. Pop the lowest cell from the min-heap.
  4. Inspect its 4 neighbors:
     - If an unvisited neighbor is lower than the popped cell's height, water trapped = `popped_height - neighbor_height`.
     - Update the neighbor's effective boundary height: $\max(\text{popped\_height}, \text{neighbor\_height})$.
     - Push the neighbor into the min-heap.
  5. **Complexity:** $O(M \cdot N \log(M \cdot N))$ time, $O(M \cdot N)$ space.

### Follow-Up 2: "What if heights are dynamically updated / streamed in real-time?"
- **Interviewer's Goal:** Test knowledge of range query data structures.
- **Answer:**
  - With point updates (`height[i] = new_val`), recalculating prefix/suffix or two pointers takes $O(n)$ per update.
  - To optimize: Build a **Segment Tree** storing range maximums:
    - Querying $\max(0 \dots i)$ and $\max(i \dots n-1)$ takes $O(\log n)$.
    - Updating a bar's height takes $O(\log n)$.
  - If we only need total water after updates, divide-and-conquer segment trees or maintaining puddle intervals allows fast dynamic recomputation.

### Follow-Up 3: "What if each bar has a variable width `w[i]` instead of 1?"
- **Interviewer's Goal:** Test if you truly understand the column vs layer formula.
- **Answer:**
  - Column method (Two Pointers / DP):
    $$\text{water} = \sum (\min(\text{left\_max}[i], \text{right\_max}[i]) - \text{height}[i]) \times w[i]$$
  - Each column simply holds water proportional to its width $w[i]$.

### Follow-Up 4: "What if there is a drain/hole at index `k` where all water escapes?"
- **Interviewer's Goal:** Check logical adaptability.
- **Answer:**
  - Any water bounded over index `k` will drain completely to the bottom.
  - Water to the left of `k` cannot use anything $\ge k$ as a right wall higher than 0.
  - Therefore, split into **two independent subproblems**:
    1. Trapping rain water on `height[0 ... k]`.
    2. Trapping rain water on `height[k ... n - 1]`.
  - The drain at `k` acts as an open boundary (height 0 or virtual boundary) that isolates the two sides.

### Follow-Up 5: "Which single bar should we increase by 1 to trap the MAXIMUM additional water?"
- **Interviewer's Goal:** Test deep intuition about bottlenecks and global maximums.
- **Answer:**
  - Notice that trapped water only increases if we increase a bar that is the bottleneck (`left_max` or `right_max`) for some puddle!
  - Increasing an internal valley floor by 1 actually **decreases** water trapped at that bar by 1.
  - Increasing the absolute global highest peak only affects bars whose second-highest boundary changes.
  - We can identify the tallest peak $P$. Any bar that serves as a boundary to other bars can be evaluated in $O(n)$ by analyzing prefix/suffix maximum frequency changes.

---

## 8. Related Questions Cheat Sheet

### 1. LC 11: Container With Most Water
- **Description:** Pick two vertical lines that form a single tank holding the most water with the x-axis.
- **Pattern:** Two Pointers (Converging Greedy).
- **Core Formula:** $\text{Area} = (R - L) \times \min(H[L], H[R])$.
- **Key Move:** Move the pointer with the **shorter line** inward (a taller inner line might offset the smaller width; moving the taller line can never yield a larger area).
- **Python Cheat:**
  ```python
  def maxArea(height: list[int]) -> int:
      l, r, max_area = 0, len(height) - 1, 0
      while l < r:
          max_area = max(max_area, (r - l) * min(height[l], height[r]))
          if height[l] < height[r]:
              l += 1
          else:
              r -= 1
      return max_area
  ```
- **Complexity:** Time: $O(n)$, Space: $O(1)$.

---

### 2. LC 84: Largest Rectangle in Histogram
- **Description:** Find the area of the largest rectangle that fits inside a histogram.
- **Pattern:** Monotonic Increasing Stack.
- **Core Idea:** For each bar $i$, how far can it extend left and right where it remains the minimum height? Find Nearest Smaller to Left (NSL) and Nearest Smaller to Right (NSR).
- **Python Cheat:**
  ```python
  def largestRectangleArea(heights: list[int]) -> int:
      stack, max_area = [], 0
      heights.append(0)  # sentinel to flush remaining bars
      for i, h in enumerate(heights):
          while stack and heights[stack[-1]] > h:
              H = heights[stack.pop()]
              W = i if not stack else (i - stack[-1] - 1)
              max_area = max(max_area, H * W)
          stack.append(i)
      heights.pop()
      return max_area
  ```
- **Complexity:** Time: $O(n)$, Space: $O(n)$.

---

### 3. LC 85: Maximal Rectangle
- **Description:** Find the largest rectangle filled with `1`s in a 2D binary matrix.
- **Pattern:** Dynamic Programming + LC 84 (Histogram).
- **Core Idea:** Maintain a 1D `heights` array of consecutive 1s per column. Update row-by-row, then invoke LC 84 on each row.
- **Python Cheat:**
  ```python
  def maximalRectangle(matrix: list[list[str]]) -> int:
      if not matrix or not matrix[0]: return 0
      n = len(matrix[0])
      heights, max_area = [0] * (n + 1), 0
      for row in matrix:
          for j in range(n):
              heights[j] = heights[j] + 1 if row[j] == '1' else 0
          # Run LC 84 logic on heights
          stack = []
          for i, h in enumerate(heights):
              while stack and heights[stack[-1]] > h:
                  H = heights[stack.pop()]
                  W = i if not stack else (i - stack[-1] - 1)
                  max_area = max(max_area, H * W)
              stack.append(i)
      return max_area
  ```
- **Complexity:** Time: $O(M \cdot N)$, Space: $O(N)$.

---

### 4. LC 739: Daily Temperatures
- **Description:** For each day, return the number of days you have to wait until a warmer temperature.
- **Pattern:** Monotonic Decreasing Stack.
- **Core Idea:** Store indices of unresolved colder days. When today is warmer than `stack[-1]`, pop and record `ans[prev] = today - prev`.
- **Python Cheat:**
  ```python
  def dailyTemperatures(T: list[int]) -> list[int]:
      ans = [0] * len(T)
      stack = []  # indices of decreasing temperatures
      for i, t in enumerate(T):
          while stack and t > T[stack[-1]]:
              prev = stack.pop()
              ans[prev] = i - prev
          stack.append(i)
      return ans
  ```
- **Complexity:** Time: $O(n)$, Space: $O(n)$.

---

### 5. LC 407: Trapping Rain Water II (3D)
- **Description:** Compute trapped water volume over an $M \times N$ 2D elevation grid.
- **Pattern:** Min-Heap (Priority Queue) + BFS.
- **Core Idea:** Water spills from the lowest outer boundary. Push perimeter cells into a Min-Heap. Pop lowest boundary $B$, visit unvisited neighbors $N$. Trapped water += $\max(0, B - N)$, push $\max(B, N)$ back to heap.
- **Python Cheat:**
  ```python
  import heapq

  def trapRainWater(heightMap: list[list[int]]) -> int:
      if not heightMap or not heightMap[0]: return 0
      m, n = len(heightMap), len(heightMap[0])
      visited = [[False] * n for _ in range(m)]
      heap = []

      # Push all perimeter cells
      for r in range(m):
          for c in (0, n - 1):
              heapq.heappush(heap, (heightMap[r][c], r, c))
              visited[r][c] = True
      for c in range(n):
          for r in (0, m - 1):
              if not visited[r][c]:
                  heapq.heappush(heap, (heightMap[r][c], r, c))
                  visited[r][c] = True

      total_water = 0
      while heap:
          h, r, c = heapq.heappop(heap)
          for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
              nr, nc = r + dr, c + dc
              if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                  visited[nr][nc] = True
                  total_water += max(0, h - heightMap[nr][nc])
                  heapq.heappush(heap, (max(h, heightMap[nr][nc]), nr, nc))
      return total_water
  ```
- **Complexity:** Time: $O(M \cdot N \log(M \cdot N))$, Space: $O(M \cdot N)$.

---

### 6. LC 238: Product of Array Except Self
- **Description:** Return array where `ans[i]` is product of all elements except `nums[i]` without division.
- **Pattern:** Prefix & Suffix Products (matches LC 42 DP thinking).
- **Core Idea:** `ans[i] = prefix_prod[i - 1] * suffix_prod[i + 1]`. Accumulate prefix in output array, then running suffix in backward pass.
- **Python Cheat:**
  ```python
  def productExceptSelf(nums: list[int]) -> list[int]:
      n = len(nums)
      ans = [1] * n
      for i in range(1, n):
          ans[i] = ans[i - 1] * nums[i - 1]
      suffix = 1
      for i in range(n - 1, -1, -1):
          ans[i] *= suffix
          suffix *= nums[i]
      return ans
  ```
- **Complexity:** Time: $O(n)$, Space: $O(1)$ extra.

---

### 7. LC 907: Sum of Subarray Minimums
- **Description:** Return sum of $\min(B)$ for all contiguous subarrays $B$.
- **Pattern:** Monotonic Stack (Contribution Technique).
- **Core Idea:** Each element $A[i]$ is the minimum for all subarrays starting after Previous Less Element (PLE) and ending before Next Less Element (NLE).
- **Formula:** $\text{Subarrays where } A[i] \text{ is min} = (i - \text{PLE}[i]) \times (\text{NLE}[i] - i)$.
- **Python Cheat:**
  ```python
  def sumSubarrayMins(arr: list[int]) -> int:
      MOD = 10**9 + 7
      stack = []
      ans = 0
      arr = [0] + arr + [0]  # sentinels
      for i, x in enumerate(arr):
          while stack and arr[stack[-1]] > x:
              mid = stack.pop()
              left = stack[-1]
              ans = (ans + arr[mid] * (mid - left) * (i - mid)) % MOD
          stack.append(i)
      return ans
  ```
- **Complexity:** Time: $O(n)$, Space: $O(n)$.


