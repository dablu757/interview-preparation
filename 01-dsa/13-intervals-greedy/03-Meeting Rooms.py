'''
252. Meeting Rooms

Given an array of meeting time intervals where intervals[i] = [starti, endi],
determine whether a person can attend all meetings.

Example 1:
Input: intervals = [[0,30], [5,10], [15,20]]
Output: False

Example 2:
Input: intervals = [[7,10], [2,4]]
Output: True

Notes:
- Sort meetings by their start time.
- After sorting, compare each meeting with the immediately previous meeting.
- If current_start < previous_end, they overlap, so we cannot attend both.
- If current_start == previous_end, there is no overlap: one meeting ends
  exactly when the next begins.

Why only compare with the previous meeting?
Sorting puts all possible conflicts next to each other. If the current meeting
does not overlap with the previous one, it cannot overlap with an earlier one.

Complexity:
- Time: O(n log n) for sorting, then O(n) for the scan.
- Extra space: O(1) apart from the sorting implementation.
'''

from typing import List


class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        intervals.sort(key=lambda interval: interval[0])

        for index in range(1, len(intervals)):
            previous_end = intervals[index - 1][1]
            current_start = intervals[index][0]

            if current_start < previous_end:
                return False

        return True
