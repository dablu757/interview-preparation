'''
31. Next Permutation

Rearrange nums into its next lexicographically greater permutation. If no
greater arrangement exists, rearrange it into the lowest possible order.
Modify nums in place and use O(1) extra space.

Examples:
[1, 2, 3] -> [1, 3, 2]
[3, 2, 1] -> [1, 2, 3]
[1, 1, 5] -> [1, 5, 1]
'''

from itertools import permutations
from typing import List


# 1. Brute force: Time O(n * n!) | Extra space O(n * n!)
class BruteForceSolution:
    def nextPermutation(self, nums: List[int]) -> None:
        # Generate every distinct ordering, sort them, and choose the next one.
        # This is only for understanding; it does not meet the O(1)-space rule.
        all_orders = sorted(set(permutations(nums)))
        current_index = all_orders.index(tuple(nums))
        next_index = (current_index + 1) % len(all_orders)
        nums[:] = all_orders[next_index]


'''
Optimal idea: find the first position from the right that can increase.

1. Find the pivot: the first index from the right where nums[i] < nums[i + 1].
   Everything to its right is non-increasing, so it is already the largest
   arrangement for that suffix.
2. Find the smallest value greater than nums[pivot] by scanning from the right.
3. Swap it with the pivot. This makes the number larger by the smallest amount.
4. Reverse the suffix. It was non-increasing before the swap, so reversing it
   makes it ascending—the smallest possible suffix.

If no pivot exists, nums is entirely non-increasing (for example [3, 2, 1]).
Reverse it to obtain the first permutation [1, 2, 3].
'''


# 2. Optimal in-place solution: Time O(n) | Extra space O(1)
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        pivot = n - 2

        # Step 1: find the rightmost number that can be increased.
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        if pivot >= 0:
            # Step 2: find the smallest number larger than nums[pivot].
            swap_index = n - 1
            while nums[swap_index] <= nums[pivot]:
                swap_index -= 1

            # Step 3: increase the pivot as little as possible.
            nums[pivot], nums[swap_index] = nums[swap_index], nums[pivot]

        # Step 4: make the suffix as small as possible.
        left, right = pivot + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


'''
Memory hook:
    From the right: find a rise -> swap with just larger -> reverse the rest.

Visual revision flow:

         NEXT PERMUTATION

              ↓
     Find first i from right
     where nums[i] < nums[i + 1]
              ↓
           PIVOT i
              ↓
     Find first j from right where
           nums[j] > nums[i]
              ↓
             SWAP
              ↓
     Reverse everything after i
              ↓
             DONE

Example: [1, 3, 5, 4, 2]
                    ^ suffix is decreasing
         ^ pivot = 3

Swap 3 with 4: [1, 4, 5, 3, 2]
Reverse suffix:  [1, 4, 2, 3, 5]
'''
