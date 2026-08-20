'''
253. Meeting Rooms II

Given meeting time intervals where intervals[i] = [starti, endi], return the
minimum number of conference rooms required.

Example:
Input: intervals = [[0,30], [5,10], [15,20]]
Output: 2

Approach: sort + min-heap
1. Sort meetings by start time.
2. Store end times of meetings currently using a room in a min-heap.
3. The smallest end time is at the top of the heap.
   - If it is <= the current meeting's start, that room is free: reuse it.
   - Otherwise, all rooms are busy, so a new room is needed.
4. Add the current meeting's end time to the heap.

Why a min-heap?
The meeting that ends earliest is the first room that can become available.

Important detail:
Use `earliest_end <= current_start` when checking availability. Meetings that
end exactly when another begins can use the same room.

Complexity:
- Time: O(n log n) for sorting and heap operations.
- Extra space: O(n) in the worst case for the heap.
'''

from heapq import heappop, heappush
from typing import List


# Time: O(n log n) | Extra space: O(n)
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        intervals.sort(key=lambda interval: interval[0])
        room_end_times = []

        for start, end in intervals:
            # Reuse the room that becomes free first, if possible.
            if room_end_times and room_end_times[0] <= start:
                heappop(room_end_times)

            heappush(room_end_times, end)

        return len(room_end_times)
