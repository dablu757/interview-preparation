'''
150. Evaluate Reverse Polish Notation

You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:

    The valid operators are '+', '-', '*', and '/'.
    Each operand may be an integer or another expression.
    The division between two integers always truncates toward zero.
    There will not be any division by zero.
    The input represents a valid arithmetic expression in a reverse polish notation.
    The answer and all the intermediate calculations can be represented in a 32-bit integer.
 

Example 1:

Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
'''

'''
Critical mistake to remember:

⚠️ In Python, don't use // for RPN division because it floors negative results.
 Use int(left / right) for truncation toward zero.
 '''

from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for char in tokens:
            if char in ['+','-','*','/']:
                first = stack.pop()      # ✅ RIGHT operand
                second = stack.pop()     # ✅ LEFT operand

                new = None

                if char == '+':
                    new = first + second     # ✅ Correct
                elif char == '-':
                    new = second - first     # ✅ Correct
                elif char == '*':
                    new = second * first     # ✅ Correct
                else:
                    new = second // first    # ❌ MISTAKE
                                           # Should truncate toward ZERO,
                                           # not floor division.

                stack.append(new)

            else:
                stack.append(int(char))      # ✅ Correct

        return stack[-1]                     # ✅ Correct