import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        freq = {}

        for e in tasks:
            freq[e] = freq.get(e,0)+1

        heap = [-value for value in freq.values()]

        heapq.heapify(heap)

        cooldown_queue = deque()

        time = 0
        while heap or cooldown_queue:
            time += 1

            if heap:
                _task = heapq.heappop(heap) + 1

                if _task:
                    cooldown_queue.append((_task, time + n))

            if cooldown_queue and cooldown_queue[0][1] == time:
                heapq.heappush(heap, cooldown_queue.popleft()[0])

        return time

'''
Explanation of this solution:

1. Count task frequencies using a dictionary.
   Example: [A, A, A, B, B, B] -> {A: 3, B: 3}

2. Use a max-heap by storing negative counts.
   - In Python, heapq is a min-heap, so -count makes the highest count appear first.
   - Example: [-3, -3] means A and B are the most frequent tasks.

3. Use a cooldown queue to track when a task can be used again.
   - When a task is executed, we decrement its count and store it in the queue
     with a release time: current_time + n.
   - This means the same task cannot be used again until that time.

4. Each second:
   - take one task from the heap if available
   - reduce its count by 1
   - if it still has remaining count, put it back into the cooldown queue
   - if the earliest task in the queue is ready, push it back to the heap

5. Stop when both the heap and cooldown queue are empty.

Why this works:
- The heap always picks the task with the highest remaining count first.
- The cooldown queue ensures we respect the gap requirement between identical tasks.
- The loop keeps going until all tasks are finished.

This is a simulation-based heap approach. It is good for understanding the idea,
but the most common interview solution uses a greedy max-heap with a more direct
cooldown cycle model.
'''
