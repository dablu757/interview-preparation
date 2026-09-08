'''
42. Trapping Rain Water
Given n non-negative integers representing an elevation map where the 
width of each bar is 1, compute how much water it can trap after raining.
'''

# --->> water[i] = min(max_left, max_right) - height[i] <<-----this is the key formula

# Approach 1: Brute Force — O(n²)
'''
For every i:
    Find the maximum height on the left.
    Find the maximum height on the right.
    Calculate the water. by using formula [water[i] = min(max_left, max_right) - height[i]]
'''
class Solution:
    def trap(self, height):
        n = len(height)
        water = 0

        for i in range(n):
            max_left = 0
            max_right = 0

            # Find maximum on left
            for j in range(i + 1):
                max_left = max(max_left, height[j])

            # Find maximum on right
            for j in range(i, n):
                max_right = max(max_right, height[j])

            water += min(max_left, max_right) - height[i]

        return water


# Better — Dynamic Programming O(n)
'''
Notice something.

For every index we repeatedly calculate:

    max height on left
    max height on right

Instead of calculating them again and again, we can precompute them.

Create:

    left_max[i]
    right_max[i]

For example:

    height = [4, 2, 0, 3, 2, 5]
Left maximum
    height:   4  2  0  3  2  5
    leftMax:  4  4  4  4  4  5

Right maximum
    height:    4  2  0  3  2  5
    rightMax:  5  5  5  5  5  5

Then:

    water[i] = min(leftMax[i], rightMax[i]) - height[i]
'''
class Solution:
    def trap(self, height):
        n = len(height)

        if n == 0:
            return 0

        left_max = [0] * n
        right_max = [0] * n

        # Build left_max
        left_max[0] = height[0]

        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])

        # Build right_max
        right_max[n - 1] = height[n - 1]

        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])

        # Calculate water
        water = 0

        for i in range(n):
            water += min(left_max[i], right_max[i]) - height[i]

        return water

# Optimal — Two Pointers O(n), O(1)
'''
Think: Can we remove the arrays?

Now comes the important interview optimization.

We don't actually need to store:

left_max[]
right_max[]

We only need the current maximum from each side.

So maintain:
    left_max
    right_max

and two pointers:
    left →                  ← right
'''
class Solution:
    def trap(self, height):
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0

        water = 0

        while left < right:

            if height[left] <= height[right]:

                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]

                left += 1

            else:

                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]

                right -= 1

        return water


'''
⭐ What I would say in an interview

    "For each index, the trapped water is determined by the minimum of the maximum height 
    on the left and the maximum height on the right, minus the current height."

    "The brute-force approach finds these two maximums for every index, giving O(n²)."

    "We can optimize this by precomputing left and right maximum arrays, 
    giving O(n) time and O(n) space."

    "To optimize the space further, I use two pointers and maintain left_max and right_max. 
    At each step, I process the side with the smaller current height because that side's 
    water level is already bounded by the smaller side. This gives O(n) time and O(1) extra space."

One important difference from "Container With Most Water": 
here we don't just move the smaller pointer—we also maintain left_max and right_max and 
calculate water above each individual bar. That distinction is worth remembering for interviews.
'''