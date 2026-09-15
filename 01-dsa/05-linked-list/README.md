# Linked List Cheat Sheet

Quick revision guide for linked-list questions in this folder.

## Core Patterns

### 1) Two Pointers / Fast & Slow
- Use when you need to find the middle, detect cycle, or check palindrome
- `slow` moves 1 step, `fast` moves 2 steps
- If `fast` becomes `None` or loops, the list is not a normal list / has cycle
- Common trick: `fast = fast.next.next` only if `fast` and `fast.next` are not `None`

### 2) Reverse Linked List
- Use pointer updates: `prev`, `curr`, `next`
- Standard pattern:
  - `next_node = curr.next`
  - `curr.next = prev`
  - `prev = curr`
  - `curr = next_node`
- Useful for reversing a list, checking palindrome, or reversing in groups

### 3) Merge Two Sorted Lists
- Compare heads and move the smaller node
- Recurse or iterate until one list is exhausted
- Append remaining nodes from the other list

### 4) Detect Cycle
- Floyd’s cycle detection: fast & slow pointers
- If `fast == slow`, a cycle exists
- To find the entry point, reset one pointer to head and move both one step at a time

### 5) Remove Nth Node From End
- Use fast pointer to move `n` steps ahead
- Then move both pointers together until `fast` reaches the end
- Remove the target node by adjusting `prev.next`

### 6) Intersection of Two Linked Lists
- Use two pointers traversing both lists simultaneously
- When one pointer reaches the end, restart it from the other list head
- They meet at the intersection node or at `None`

### 7) Palindrome Check
- Find middle using fast/slow pointers
- Reverse the second half
- Compare both halves
- Restore list if needed

## Common Mistakes
- Forgetting to check `None` before accessing `next`
- Losing the original head or next node while reversing
- Not handling empty list or single-node list
- Using `fast.next.next` without checking `fast.next` first
- Forgetting to reconnect the previous node when removing a node

## Fast Recall Template
- Need middle? -> fast/slow
- Need cycle? -> fast/slow
- Need reverse? -> prev/curr/next
- Need merge? -> compare heads
- Need remove nth from end? -> fast pointer + dummy node
- Need intersection? -> two pointers on both lists

## Most Important Patterns
1. Fast & slow pointers
2. Reverse with `prev/curr/next`
3. Dummy node for removals/merges
4. Two-pointer traversal on two lists

## Revision Notes
- Linked lists are mostly about pointer manipulation.
- Always save the next node before changing pointers.
- Dummy nodes make edge cases easier.
- When in doubt, draw the list and track pointer positions.