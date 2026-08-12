'''
57. Insert Interval

You are given an array of non-overlapping intervals intervals where intervals[i] = [starti, endi] 
represent the start and the end of the ith interval and intervals is sorted in ascending order by starti. 
You are also given an interval newInterval = [start, end] that represents the start and end 
of another interval.

Two intervals are considered overlapping if they share at least one point.

Insert newInterval into intervals such that intervals is still sorted in ascending order 
by starti and intervals still does not have any overlapping intervals 
(merge overlapping intervals if necessary).

Return intervals after the insertion.

Note: that you don't need to modify intervals in-place. You can make a new array and return it.

 

Example 1:

Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
Example 2:

Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
Explanation: Because the new interval [4,8] overlaps with [3,5],[6,7],[8,10].
'''


# Your solution: Time O(n log n) | Extra space O(n)
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        intervals.append(newInterval)
        intervals.sort(key = lambda x:x[0])
        n = len(intervals)

        res = [intervals[0]]

        for i in range(1,n):
            cs,ce = intervals[i]

            pe = res[-1][1]

            if pe>=cs:
                res[-1][1]=max(pe,ce)

            else:
                res.append([cs,ce])

        return res


# Learning note:
# When two intervals overlap, the merged end must be the farther end:
#     res[-1][1] = max(pe, ce)
# Assigning only `ce` can shrink an interval when the current interval is fully
# contained in the previous one. Example: merging [1, 10] with [3, 5] must
# remain [1, 10], not become [1, 5].
#
# Review of the solution above (left unchanged): its merge logic is correct.
# One tradeoff is that it appends to and sorts `intervals`, so it mutates the
# caller's input. Time complexity: O(n log n) because of sorting. The merge
# itself takes O(n), and the extra result space is O(n).
#
# The linear solutions below avoid that mutation. Since the input is already
# sorted, they scan each interval at most once: time complexity O(n), with
# O(n) extra space for the result.


# 1. Easy-to-remember solution: Time O(n) | Extra space O(n)
class EasyToRememberSolution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        merged = []
        new_start, new_end = newInterval

        for current in intervals:
            # Current interval is completely before the new interval.
            if current[1] < new_start:
                merged.append(current)

            # Current interval is completely after the new interval.
            elif current[0] > new_end:
                merged.append([new_start, new_end])
                new_start, new_end = current

            # The intervals overlap, so merge them.
            else:
                new_start = min(current[0], new_start)
                new_end = max(current[1], new_end)

        merged.append([new_start, new_end])
        return merged


# 2. Three-phase reference solution: Time O(n) | Extra space O(n)
class ReferenceSolution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        index = 0
        start, end = newInterval

        # Add intervals entirely before the new interval.
        while index < len(intervals) and intervals[index][1] < start:
            result.append(intervals[index])
            index += 1

        # Merge every overlapping interval into the new interval.
        while index < len(intervals) and intervals[index][0] <= end:
            start = min(start, intervals[index][0])
            end = max(end, intervals[index][1])
            index += 1

        result.append([start, end])

        # Add intervals entirely after the merged interval.
        result.extend(intervals[index:])
        return result
        
