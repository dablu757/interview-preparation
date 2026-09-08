'''
11. Container With Most Water

You are given an integer array height of length n. 
There are n vertical lines drawn such that the two endpoints of 
the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, 
such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.
'''

# Brute Force — O(n²)
'''
Idea
    Try every possible pair of lines.
    For every i, check every j > i and calculate the area.
'''
class Solution:
    def maxArea(self, height):
        n = len(height)
        res = 0

        for i in range(n):
            for j in range(i + 1, n):
                h = min(height[i], height[j])
                width = j - i
                area = h * width

                res = max(res, area)

        return res


# Optimal Solution — Two Pointers O(n)
'''
Start:
    l = 0
    r = n - 1

Calculate the area.

Then:

if height[l] < height[r]:
    l += 1
else:
    r -= 1
'''
class Solution:
    def maxArea(self, height):
        l = 0
        r = len(height) - 1
        res = 0

        while l < r:
            h = min(height[l], height[r])
            width = r - l
            area = h * width

            res = max(res, area)

            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1

        return res