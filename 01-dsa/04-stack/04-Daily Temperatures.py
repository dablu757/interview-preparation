'''
739. Daily Temperatures

Given an array of integers temperatures represents the daily temperatures, 
return an array answer such that answer[i] is the number of days you have 
to wait after the ith day to get a warmer temperature. 
If there is no future day for which this is possible, keep answer[i] == 0 instead.

 

Example 1:

Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
'''

#solution
'''
Interview explanation for YOUR approach

"I scan the array from right to left and maintain a monotonic decreasing stack 
containing temperature-index pairs. For the current temperature, 
I remove all temperatures that are less than or equal to it because 
they cannot be the next warmer day for the current element or any earlier 
element that sees them. After removing them, the stack top, if present, 
is the nearest warmer temperature to the right. I calculate the difference 
between its index and the current index."

Complexity: O(n) time, O(n) space.
'''

from ast import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        stack = []

        for i in range(n - 1, -1, -1):

            while stack and stack[-1][0] <= temperatures[i]:
                stack.pop()

            if stack:
                res[i] = stack[-1][1] - i

            stack.append((temperatures[i], i))

        return res