'''
131. Palindrome Partitioning

Given a string s, split it into substrings so every substring is a palindrome.
Return every possible palindrome partitioning.

Example:
s = "aab" -> [["a", "a", "b"], ["aa", "b"]]

Backtracking state:
- start: first index not yet included in the current partition
- path: palindrome substrings chosen so far
'''

from typing import List


# Backtracking: Time O(n * 2^n) | Extra space O(n), excluding output
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result: List[List[str]] = []
        path: List[str] = []

        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def backtrack(start: int) -> None:
            # Every character has been placed in a palindrome substring.
            if start == len(s):
                result.append(path.copy())
                return

            # Choose every possible next substring beginning at start.
            for end in range(start, len(s)):
                if not is_palindrome(start, end):
                    continue

                path.append(s[start : end + 1])  # choose
                backtrack(end + 1)                # explore
                path.pop()                        # undo

        backtrack(0)
        return result


'''
Interview memory hook:
    At each index, try every ending index. Only choose the substring if it is
    a palindrome, then recurse on the remaining suffix.

Important mistake to avoid:
    Append path.copy(), not path itself. Backtracking later mutates path.
'''


'''
Important difference from Subsets

Subsets uses a binary decision at every element:
    take / do not take

Palindrome Partitioning is different. At each start index, try every possible
ending position for the next substring:

    start
      |
      |--- s[start : start + 1]
      |
      |--- s[start : start + 2]
      |
      |--- s[start : start + 3]
      |
      |--- ...

For each candidate substring:
    Is it a palindrome?
        |
       yes
        v
    choose -> backtrack(end + 1) -> pop

Memorize this pattern:

    for end in range(start, n):
        if is_palindrome(start, end):
            path.append(s[start : end + 1])  # choose
            backtrack(end + 1)               # explore
            path.pop()                       # undo

Two things to remember:
1. backtrack(end + 1): end is the last character used, so continue after it.
2. path.pop() immediately after recursion: undo that exact choice before
   trying the next ending position.
'''
