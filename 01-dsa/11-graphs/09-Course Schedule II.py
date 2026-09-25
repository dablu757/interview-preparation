'''
210. Course Schedule II

There are a total of numCourses courses you have to take, labeled from 0 to
numCourses - 1. You are given an array of prerequisites where each pair
[ai, bi] indicates that you must take course bi before ai.

Return the ordering of courses you should take to finish all courses. If it is
impossible to finish all courses, return an empty array.

Example:
numCourses = 2
prerequisites = [[1, 0]]
Output: [0, 1]

Example:
numCourses = 4
prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
Output: [0, 1, 2, 3] or [0, 2, 1, 3]
'''

from collections import deque
from typing import List


# Explanation:
# This is the same idea as Course Schedule I, but instead of returning a boolean,
# we return the valid course order.
#
# Build a graph where an edge prereq -> course means "course depends on prereq".
# We count indegrees, then process all courses with indegree 0 (no remaining
# prerequisites). Each time we remove a course, we reduce indegrees of its
# neighbors.
#
# If we process all courses, the result is a valid topological order.
# If not all courses are processed, there is a cycle and the answer is []
# because no valid order exists.
#
# Time complexity: O(numCourses + prerequisites)
# Space complexity: O(numCourses + prerequisites)
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        queue = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        order = []

        while queue:
            current = queue.popleft()
            order.append(current)

            for neighbor in graph[current]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        if len(order) != numCourses:
            return []

        return order


if __name__ == "__main__":
    # Case 1: valid order
    assert Solution().findOrder(2, [[1, 0]]) == [0, 1]

    # Case 2: cycle exists
    assert Solution().findOrder(2, [[1, 0], [0, 1]]) == []

    # Case 3: valid order with multiple independent courses
    assert Solution().findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) in (
        [0, 1, 2, 3],
        [0, 2, 1, 3],
    )

    # Case 4: no courses
    assert Solution().findOrder(0, []) == []

    print("All Course Schedule II tests passed.")
