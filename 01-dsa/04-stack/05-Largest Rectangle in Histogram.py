'''
84. Largest Rectangle in Histogram

Given an array of integers heights representing the histogram's bar height 
where the width of each bar is 1, return the area of the largest rectangle in the histogram.
'''

#solution

from ast import List
from collections import deque
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ans = 0
        n = len(heights)
        nsl=[-1]*n
        nsr=[-1]*n


        stack = deque()

        for i in range(n):
            while stack and stack[-1][0]>=heights[i]:
                stack.pop()

            nsl[i] = stack[-1][1] if stack else -1
            stack.append((heights[i],i))

        stack.clear()

        for i in range(n-1,-1,-1):
            while stack and stack[-1][0]>=heights[i]:
                stack.pop()

            nsr[i] = stack[-1][1] if stack else n
            stack.append((heights[i],i))

        for i in range(n):
            ans = max(ans,heights[i]*(nsr[i]-nsl[i]-1))
        return ans


        

        
        