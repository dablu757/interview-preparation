'''
Given an array of intervals where intervals[i] = 
[starti, endi], merge all overlapping intervals, and 
return an array of the non-overlapping intervals that cover all the intervals in the input.

 

Example 1:

Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].





Notes:

Approach:
1. Sort intervals by start time.
2. Add the first interval to `res`.
3. Compare every next interval with the last interval in `res`.
   - Overlap: interval[0] <= last[1]
     Merge them by keeping the farthest end:
     last[1] = max(last[1], interval[1])
   - No overlap: add the current interval to `res`.

Important mistake to avoid:
Do not write `last[1] = interval[1]` directly. The current interval might be
fully inside `last`. For example, merging [1, 10] and [3, 5] must remain
[1, 10], so we use max(last[1], interval[1]).

Why sorting works:
After sorting, an interval can only overlap with the most recently merged
interval. We never need to compare it with every earlier interval.

Complexity:
- Time: O(n log n) because of sorting; the merge scan is O(n).
- Extra space: O(n) for `res`.
'''


# sol:
from typing import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()

        if not intervals:
            return []

        res = [intervals[0]]

        for interval in intervals[1:]:
            last = res[-1]

            if interval[0]<=last[1]:
                last[-1] = max(last[1],interval[1])
            
            else:
                res.append(interval)
        return res


