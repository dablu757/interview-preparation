# Stack Cheat Sheet

Quick revision guide for stack questions in this folder.

## Core Patterns

### 1) Valid Parentheses
- Use a stack for opening brackets
- On closing bracket, check the top of stack
- If mismatch, return `False`
- At the end, stack must be empty

### 2) Min Stack
- Maintain two stacks or one stack with minimum tracking
- Typical pattern: stack stores `(value, min_so_far)`
- `getMin()` is `O(1)`
- Push/pop still remain `O(1)`

### 3) Evaluate Reverse Polish Notation
- Use stack to evaluate tokens from left to right
- When you see an operator, pop two numbers and apply it
- Push result back to stack
- Final result is the last stack element

### 4) Daily Temperatures
- Use a monotonic decreasing stack
- Traverse from right to left
- Stack stores indices of temperatures
- For each temperature, pop while current temp is greater than stack top
- Answer is the difference in indices

### 5) Largest Rectangle in Histogram
- Use a monotonic increasing stack of indices
- Maintain indices for bars in increasing order of height
- When a smaller bar appears, pop and calculate rectangle area
- Important trick: handle remaining bars after the loop

## Common Mistakes
- Forgetting to push/pop correctly
- Not checking for empty stack before popping
- Using the wrong stack order for comparisons
- Forgetting to process remaining elements after the loop

## Fast Recall Template
- Need matching pairs? -> stack
- Need min value in `O(1)`? -> track min in stack
- Need expression evaluation? -> stack
- Need next greater/smaller element? -> monotonic stack
- Need area under histogram? -> monotonic stack

## Most Important Patterns
1. Matching / validation using stack
2. Monotonic stack for next greater/smaller
3. Stack-based expression evaluation
4. Tracking running min efficiently

## Revision Notes
- Stack is mostly about order and last-in-first-out behavior.
- Monotonic stacks are powerful for nearest greater/smaller problems.
- Always think about what the stack should store: values, indices, or min state.
