'''
128. Longest Consecutive Sequence

Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.

 

Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
'''

'''
1. Brute Force — Linear Search

For every number:
    Check whether num + 1 exists.
    Continue searching for the next number.
    Keep track of the longest sequence.

A straightforward implementation:
'''
class Solution:
    def longestConsecutive(self, nums):
        longest = 0

        for num in nums:
            current = num
            count = 1

            while current + 1 in nums:
                current += 1
                count += 1

            longest = max(longest, count)

        return longest

''''
2. Better — Sorting
Idea

If we sort the array, consecutive numbers will appear next to each other.

[100, 4, 200, 1, 3, 2]

After sorting:

[1, 2, 3, 4, 100, 200]

Then we can simply scan the array.
'''
class Solution:
    def longestConsecutive(self, nums):
        if not nums:
            return 0

        nums.sort()

        longest = 1
        current = 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                current += 1
            elif nums[i] == nums[i - 1]:
                continue
            else:
                current = 1

            longest = max(longest, current)

        return longest

'''
3. Optimal — HashSet

The key idea is:

Use a set so that checking whether a number exists takes O(1) average time.

num_set = set(nums)

For:

[100, 4, 200, 1, 3, 2]

we get:

{1, 2, 3, 4, 100, 200}

Now we need to figure out where a consecutive sequence starts.

How do we identify the start?

A number is the beginning of a sequence if:
    num - 1 not in num_set

For our example:

1 → 0 doesn't exist → START
2 → 1 exists → not start
3 → 2 exists → not start
4 → 3 exists → not start

100 → 99 doesn't exist → START

200 → 199 doesn't exist → START

This is the key insight.
'''
# Code
class Solution:
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest = 0

        for num in num_set:

            # Start of a sequence
            if num - 1 not in num_set:

                current = num
                count = 1

                while current + 1 in num_set:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest