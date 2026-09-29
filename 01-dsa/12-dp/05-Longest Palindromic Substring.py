"""
5. Longest Palindromic Substring

Given a string s, return the longest substring of s that is a palindrome. A
substring is a contiguous sequence of characters.

Examples:
s = "babad" -> "bab" ("aba" is also a valid answer)
s = "cbbd" -> "bb"
"""

from functools import lru_cache


"""
Expand around center:
Every palindrome has a center. Odd-length palindromes have one center
character; even-length palindromes have a center between two characters. Try
both centers at every index and expand outward while the characters match,
tracking the longest substring found.

Time: O(n^2)
Space: O(1)
"""


class Solution:
	def longestPalindrome(self, s: str) -> str:
		n = len(s)

		if n == 0:
			return ""
		elif n == 1:
			return s

		res = s[0]

		for i in range(n):
			# Check for an odd-length palindrome.
			l = i
			r = i
			while l >= 0 and r < n and s[l] == s[r]:
				res = s[l:r + 1] if len(res) < r - l + 1 else res
				l -= 1
				r += 1

			# Check for an even-length palindrome.
			l = i
			r = i + 1
			while l >= 0 and r < n and s[l] == s[r]:
				res = s[l:r + 1] if len(res) < r - l + 1 else res
				l -= 1
				r += 1

		return res


"""
Recursive + memoization:
For endpoints left and right, the substring is a palindrome when the endpoint
characters match and the inside substring is also a palindrome. Empty and
single-character ranges are palindromes.

Check each possible substring and cache each endpoint pair, so each palindrome
state is computed at most once.

Time: O(n^2)
Space: O(n^2) for the cache, plus O(n) recursion depth.
"""


class MemoizedSolution:
	def longestPalindrome(self, s: str) -> str:
		@lru_cache(maxsize=None)
		def is_palindrome(left: int, right: int) -> bool:
			if left >= right:
				return True

			return s[left] == s[right] and is_palindrome(left + 1, right - 1)

		best_start = 0
		best_length = 0

		for left in range(len(s)):
			for right in range(left, len(s)):
				length = right - left + 1
				if length > best_length and is_palindrome(left, right):
					best_start = left
					best_length = length

		return s[best_start:best_start + best_length]


"""
Tabulation:
Let dp[left][right] indicate whether s[left:right + 1] is a palindrome. A
substring is palindromic when its endpoints match and either it has length at
most 2 or its inner substring is palindromic. Process left endpoints from right
to left so the inner substring is already known.

Time: O(n^2)
Space: O(n^2)
"""


class TabulationSolution:
	def longestPalindrome(self, s: str) -> str:
		length = len(s)
		if length == 0:
			return ""

		is_palindrome = [[False] * length for _ in range(length)]
		best_start = 0
		best_length = 1

		for left in range(length - 1, -1, -1):
			for right in range(left, length):
				if s[left] == s[right] and (
					right - left <= 2 or is_palindrome[left + 1][right - 1]
				):
					is_palindrome[left][right] = True
					current_length = right - left + 1
					if current_length > best_length:
						best_start = left
						best_length = current_length

		return s[best_start:best_start + best_length]
