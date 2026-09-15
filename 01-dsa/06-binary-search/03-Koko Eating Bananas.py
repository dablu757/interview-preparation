'''
3. Koko Eating Bananas

Koko loves to eat bananas. There are n piles of bananas, and the piles are
arranged in a row. The ith pile has piles[i] bananas.

Koko can eat at a rate of k bananas per hour, and she eats from only one pile
at a time. If she eats k bananas from a pile, it takes one hour for that pile.

Return the minimum integer k such that Koko can finish all bananas within h
hours.

Examples:
piles = [3,6,7,11,12], h = 8      -> 6
piles = [30,11,23,4,20], h = 5    -> 30
piles = [30,11,23,4,20], h = 6    -> 23
'''

import math
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(e for e in piles)

        ans = r

        def isPossible(k):
            time = 0
            for e in piles:
                time += math.ceil(e / k)
                if time > h:
                    return False

            return True

        while l <= r:
            mid = (l + r) // 2

            if isPossible(mid):
                ans = mid
                r = mid - 1
            else:
                l = mid + 1

        return ans


'''
Explanation:

This is a binary search on the answer, not on the array itself.

1. The possible eating speeds range from 1 to max(piles).
2. For a candidate speed `k`, check whether Koko can finish all piles within `h`
   hours using `isPossible(k)`.
3. `isPossible(k)` computes the total time as the sum of ceil(pile / k).
4. If the total time is <= h, then `k` is feasible, so we try a smaller speed.
5. Otherwise, `k` is too slow, so we move the left pointer right.

Why this works:
- If speed `k` is feasible, then any larger speed is also feasible.
- So the answer space is monotonic.
- Binary search can be applied to the feasible range.

Example:
piles = [3,6,7,11,12], h = 8

- At speed 4: total hours = 11 -> not feasible
- At speed 5: total hours = 11 -> not feasible
- At speed 6: total hours = 8 -> feasible

So the minimum speed is 6.
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.minEatingSpeed([3, 6, 7, 11, 12], 8))   # 6
    print(sol.minEatingSpeed([30, 11, 23, 4, 20], 5))  # 30
    print(sol.minEatingSpeed([30, 11, 23, 4, 20], 6))  # 23
