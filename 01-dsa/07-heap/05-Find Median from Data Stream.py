'''
5. Find Median from Data Stream

The median is the middle value in an ordered integer list.
If the size of the list is even, the median is the average of the two middle values.

Implement the MedianFinder class:
- addNum(num: int) -> None
- findMedian() -> float

Example:
MedianFinder()
addNum(1)
addNum(2)
findMedian() -> 1.5
addNum(3)
findMedian() -> 2
'''

import heapq


class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap via negatives
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        else:
            heapq.heappush(self.large, num)

        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        elif len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0


'''
Explanation:

Idea:
- Keep two heaps:
    - small: max-heap containing the lower half
    - large: min-heap containing the upper half
- The two heaps must differ in size by at most 1.
- The median is:
    - top of small if odd number of elements
    - average of tops of both heaps if even number of elements

Why this works:
- Every element in small is <= every element in large.
- That means all smaller values are on the left, larger values on the right.
- The two heaps always partition the data stream into two balanced halves.

Time Complexity:
- addNum: O(log n)
- findMedian: O(1)
Space Complexity: O(n)
'''


# Your solution
class YourMedianFinder:
    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num)
        top = -heapq.heappop(self.max_heap)
        heapq.heappush(self.min_heap, top)

        if len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]

        return (-self.max_heap[0] + self.min_heap[0]) / 2.0


'''
Your solution idea:
- You are using a max-heap and a min-heap together.
- The max-heap stores the smaller half of the numbers.
- The min-heap stores the larger half of the numbers.
- Every time a new number is added:
    1. push it into the max-heap
    2. move the max element from the max-heap to the min-heap
    3. rebalance so the min-heap never becomes larger than the max-heap
- If the max-heap has more elements, the median is its top.
- Otherwise, the median is the average of the two heap tops.

This is the same core idea as the standard two-heap median solution.
It is a clean and important pattern for median problems.
'''


# Example usage
if __name__ == "__main__":
    mf = MedianFinder()
    for x in [1, 2, 3, 4, 5]:
        mf.addNum(x)
        print(mf.findMedian())
