# Master DSA Revision Sheet

A quick interview-prep summary for the main patterns used across this DSA track.

---

## 1) Arrays & Hashing

### Use when:
- Need lookup by value or index
- Need counts, frequencies, or duplicates
- Need grouping by key

### Patterns:
- HashMap / HashSet for O(1) average lookup
- Frequency counting
- Prefix / suffix sums
- Sliding window with a map

### Common questions:
- Two Sum
- Contains Duplicate
- Valid Anagram
- Group Anagrams
- Top K Frequent Elements
- Product of Array Except Self
- Longest Consecutive Sequence

### Memory hook:
- If the problem is about "seen before", think HashMap / HashSet.
- If the problem is about frequency, think counts.
- If the operation is prefix/suffix based, think array accumulation.

---

## 2) Two Pointers

### Use when:
- Array is sorted or partially ordered
- You need to shrink the search space
- You want to compare from both ends

### Patterns:
- Opposite ends
- Fast / slow pointers
- Greedy bottleneck
- Three-way partition

### Common questions:
- Valid Palindrome
- Two Sum II
- 3Sum
- Container With Most Water
- Trapping Rain Water
- Move Zeroes
- Sort Colors

### Memory hook:
- Sorted array -> opposite ends
- Need middle / cycle -> fast & slow
- Need maximum area or trapped water -> greedy pointer movement

---

## 3) Sliding Window

### Use when:
- Need a contiguous subarray or substring
- You want a running window with left/right pointers

### Patterns:
- Fixed window
- Variable window with shrinking/growing
- Frequency map or counts

### Common questions:
- Best Time to Buy and Sell Stock
- Longest Substring Without Repeating Characters
- Longest Repeating Character Replacement
- Permutation in String
- Minimum Window Substring
- Minimum Size Subarray Sum

### Memory hook:
- If the problem is about a contiguous chunk, think window.
- If you need valid conditions, maintain counts and shrink when invalid.

---

## 4) Stack

### Use when:
- Need LIFO behavior
- Need matching pairs or validation
- Need nearest greater / smaller elements

### Patterns:
- Matching brackets
- Monotonic increasing / decreasing stack
- Expression evaluation
- Running minimum tracking

### Common questions:
- Valid Parentheses
- Min Stack
- Evaluate Reverse Polish Notation
- Daily Temperatures
- Largest Rectangle in Histogram

### Memory hook:
- Matching parentheses -> stack
- Need next greater / smaller -> monotonic stack
- Need expression evaluation -> stack

---

## 5) Linked List

### Use when:
- Need pointer manipulation
- Need cycle detection or list reversal
- Need middle / nth-from-end operations

### Patterns:
- Fast & slow pointer
- Reverse with prev/curr/next
- Dummy node
- Two-pointer traversal across two lists

### Common questions:
- Reverse Linked List
- Merge Two Sorted Lists
- Cycle Detection
- Remove Nth Node from End
- Intersection of Two Linked Lists
- Palindrome Linked List

### Memory hook:
- Need middle or cycle -> fast/slow
- Need reverse -> prev/curr/next
- Need removal from end -> dummy node + fast pointer

---

## 6) Binary Search

### Use when:
- The data is sorted
- The answer is a value to search or a feasibility threshold
- Need to find a pivot or rotated array structure

### Patterns:
- Standard binary search
- Binary search on answer
- Pivot / rotated-array logic
- Rightmost valid element

### Common questions:
- Binary Search
- Search in Rotated Sorted Array
- Find Minimum in Rotated Sorted Array
- Koko Eating Bananas
- Time Based Key-Value Store
- Search a 2D Matrix

### Memory hook:
- Sorted array -> binary search
- Rotated array -> pivot first
- Search answer value -> binary search on a feasible range

---

## 7) Heap

### Use when:
- Need top K or smallest/largest candidate repeatedly
- Need median of a stream
- Need scheduling with priority order

### Patterns:
- Min-heap for smallest candidate
- Max-heap for largest candidate
- Two heaps for median
- Priority-based greedy processing

### Common questions:
- Kth Largest Element in an Array
- Last Stone Weight
- K Closest Points to Origin
- Task Scheduler
- Find Median from Data Stream

### Memory hook:
- Need top K -> heap of size K
- Need widest / largest priority -> max-heap
- Need smallest priority -> min-heap

---

## 8) Backtracking

### Use when:
- Need all combinations / permutations / subsets
- Need to explore choices and undo them
- The answer space is exponential but structured

### Patterns:
- Include / exclude
- Try each choice and backtrack
- Swap + recurse + swap back
- Skip duplicates at same depth

### Common questions:
- Subsets
- Combination Sum
- Permutations
- Subsets II
- Word Search
- Palindrome Partitioning
- Next Permutation

### Memory hook:
- All possibilities -> backtracking
- Choose, explore, undo
- If the state must be restored, use backtracking

---

## 9) Trees

### Use when:
- Need recursion on nodes
- Need path, depth, height, ancestors, traversal
- Need BST or binary-tree structure checks

### Patterns:
- DFS recursion
- BFS level-order traversal
- Postorder for subtree/height answers
- BST ranges and inorder traversal
- Path state tracking

### Common questions:
- Invert Binary Tree
- Maximum Depth of Binary Tree
- Diameter of Binary Tree
- Balanced Binary Tree
- Same Tree
- Subtree of Another Tree
- LCA of BST
- Level Order Traversal
- Right Side View
- Count Good Nodes
- Validate BST
- Kth Smallest in BST
- Construct Tree from Traversal Data
- Maximum Path Sum
- Serialize / Deserialize Tree

### Memory hook:
- Tree = recursion or queue
- BST = inorder sorted + range checks
- Path problem = keep max-so-far or best path state
- Need reconstruction = preorder/inorder logic

---

## 10) Trie

### Use when:
- Many string lookups share prefixes
- Need dictionary-like prefix matching

### Patterns:
- Prefix tree
- Character-by-character insertion and lookup
- DFS for lexicographic ordering

### Common questions:
- Implement Trie
- Word Search / prefix check
- Replace Words
- Longest Word in Dictionary

### Memory hook:
- Prefix lookup / repeated string prefixes -> trie

---

## 11) Graphs

### Use when:
- Need connectivity, reachability, or shortest path
- Need ordering with dependencies

### Patterns:
- DFS/BFS traversal
- Topological sort
- Dijkstra / BFS for weighted/unweighted shortest path
- Union-Find for connectivity

### Common questions:
- Connected Components
- Course Schedule
- Shortest Path
- Clone Graph
- Island Count
- Cycle Detection

### Memory hook:
- Reachability -> DFS/BFS
- Dependencies -> topological sort
- Connectivity grouping -> Union-Find

---

## 12) Dynamic Programming

### Use when:
- The problem has overlapping subproblems
- The answer depends on previous states
- You need the best outcome under constraints

### Patterns:
- 1D DP
- 2D DP
- Knapsack
- Sequence / string DP
- Tree DP

### Common questions:
- Climbing Stairs
- House Robber
- Coin Change
- LIS
- Unique Paths
- Word Break
- Best Time to Buy and Sell Stock
- Edit Distance

### Memory hook:
- If the same state repeats, think DP.
- If the answer depends on previous choices, think DP state.

---

## 13) Advanced Mixed

### Use when:
- The problem combines two or more patterns
- There is a hidden optimization or greedy insight

### Patterns to combine:
- Heap + greedy
- DP + graph
- BFS + state compression
- Binary search on answer + feasibility check
- Monotonic stack + array logic

### Memory hook:
- Mixed problem = identify bottleneck first, then match a known pattern.

---

## Fast recall summary

### If you see...
- Duplicate / count / lookup -> HashMap / HashSet
- Sorted array -> Two pointers or binary search
- Contiguous subarray -> Sliding window
- Matching / LIFO -> Stack
- Middle / cycle / reverse -> Linked list pointers
- Top k / priority -> Heap
- All combinations -> Backtracking
- Tree structure / path / DFS -> Tree recursion
- Prefix dictionary -> Trie
- Reachability / dependencies -> Graph
- Repeated subproblems -> DP

### Most important interview rule:
- Do not force a solution.
- First identify the data shape, then choose the standard pattern that matches it.

---

## Final revision mantra

“Look at the structure, then choose the pattern: hash for lookup, stack for order, queue for breadth, heap for priority, recursion for tree, graph traversal for connectivity, and DP for overlapping states.”
