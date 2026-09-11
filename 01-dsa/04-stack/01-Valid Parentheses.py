'''
Problem:
Given a string s containing (), {}, and [], determine whether the brackets are valid.

A string is valid when:

Every opening bracket has a matching closing bracket.
Brackets close in the correct order.
Every closing bracket corresponds to the most recent unmatched opening bracket.
'''


# solution
'''
Best Approach: Stack

Use a stack because brackets follow LIFO (Last In, First Out).

Idea:
    When we see an opening bracket → push it onto the stack.
    When we see a closing bracket:
    Stack must not be empty.
    Top of stack must be its matching opening bracket.
    Otherwise → invalid.
    At the end, stack must be empty.
'''
# Complexity
# Time: O(n) — we process each character once.
# Space: O(n) — in the worst case, all characters can be opening brackets.

def isValid(s):
    stack = []

    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
        else:
            stack.append(char)

    return len(stack) == 0