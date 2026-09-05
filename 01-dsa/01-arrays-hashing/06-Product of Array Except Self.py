'''
238. Product of Array Except Self

Given an integer array nums, return an array answer such that answer[i] is equal to 
the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

Example 1:

Input: nums = [1,2,3,4]
Output: [24,12,8,6]
'''


# 1. Brute Force — Nested Loop
# For every index i, iterate through the entire array and multiply every element except nums[i].
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        for i in range(n):
            product = 1

            for j in range(n):
                if i != j:
                    product *= nums[j]

            result[i] = product

        return result

'''
2.Better — Prefix & Suffix Arrays
For every index:

    answer[i] = product of elements on the LEFT * product of elements on the RIGHT

Then:
    answer[i] = left[i] * right[i]

'''
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n
        result = [1] * n

        # Calculate prefix products
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        # Calculate suffix products
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        # Combine
        for i in range(n):
            result[i] = left[i] * right[i]

        return result

'''
3. Optimal — Prefix + Suffix Using Result Array ⭐
Key Idea

We don't actually need separate left and right arrays.

We can use result itself to store the prefix products.

Then use a variable suffix to calculate the suffix product.

Step 1 — Prefix
result = [1] * n

for i in range(1, n):
    result[i] = result[i - 1] * nums[i - 1]

For:

nums = [1, 2, 3, 4]

we get:

result = [1, 1, 2, 6]

Meaning:

result[0] = product before 1 = 1
result[1] = product before 2 = 1
result[2] = product before 3 = 1×2 = 2
result[3] = product before 4 = 1×2×3 = 6
Step 2 — Suffix

Now traverse from right to left.

suffix = 1

For each index:

result[i] *= suffix
suffix *= nums[i]

'''

# Code
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        # Prefix product
        for i in range(1, n):
            result[i] = result[i - 1] * nums[i - 1]

        # Suffix product
        suffix = 1

        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result