'''
15. 3Sum

Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] 
such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

 
Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.


Approach:
    Sort the array.
    Fix the first element using a loop.
    Use two pointers for the remaining two elements:
    left = i + 1
    right = n - 1
    Calculate the sum:
    If sum < 0 → move left forward.
    If sum > 0 → move right backward.
    If sum == 0 → store the triplet and move both pointers.
    Skip duplicate values to avoid duplicate triplets.
    If the fixed number is greater than 0, stop because the array is sorted and no future triplet can sum to 0.
'''

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        n = len(nums)
        nums.sort()

        for first in range(n-2):
            #skip dublicate
            if first>0 and nums[first]==nums[first-1]:
                continue

            if nums[first]>0:
                break

            left,right = first+1, n-1
            while left<right:
                threeSum = nums[first]+nums[left]+nums[right]
                if threeSum>0:
                    right-=1
                
                elif threeSum<0:
                    left+=1
                
                else:
                    res.append([nums[first],nums[left],nums[right]])
                    left+=1
                    right-=1

                    #skip dublicate
                    while left < right and nums[left]==nums[left-1]:
                        left+=1
                    
                    while left < right and nums[right]==nums[right+1]:
                        right-=1

        return res
                
