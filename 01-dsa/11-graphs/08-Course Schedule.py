'''
207. Course Schedule

There are a total of numCourses courses you have to take, labeled from 0 to
numCourses - 1. You are given an array prerequisites where each pair
[ai, bi] indicates that you must take course bi first before course ai.

Return true if you can finish all courses, otherwise false.

Example:
numCourses = 2
prerequisites = [[1, 0]]
Output: true

Why?
Course 0 must be taken before course 1.
'''

from collections import deque
from typing import List


# Explanation:
# This is a directed graph problem.
# Each course is a node, and each prerequisite is a directed edge:
#   bi -> ai
# meaning ai depends on bi.
#
# If there is a cycle in this graph, then some courses depend on each other in a
# loop, so it is impossible to finish all courses.
#
# Kahn's algorithm uses indegrees:
# - indegree[course] = number of prerequisites that course has
# - start from all courses with indegree 0 (no prerequisites)
# - remove them one by one and decrease the indegree of their neighbors
# - if we process all courses, the graph is acyclic and the answer is True
#
# Time complexity: O(numCourses + prerequisites)
# Space complexity: O(numCourses + prerequisites)
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        queue = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        processed = 0

        while queue:
            current = queue.popleft()
            processed += 1

            for neighbor in graph[current]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return processed == numCourses


if __name__ == "__main__":
    # Example 1: valid order exists
    assert Solution().canFinish(2, [[1, 0]]) is True

    # Example 2: cycle exists
    assert Solution().canFinish(2, [[1, 0], [0, 1]]) is False

    # Example 3: multiple courses, valid
    assert Solution().canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) is True

    # Example 4: no courses
    assert Solution().canFinish(0, []) is True

    print("All Course Schedule tests passed.")
