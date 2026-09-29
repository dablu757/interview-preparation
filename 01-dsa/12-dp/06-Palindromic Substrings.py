"""
647. Palindromic Substrings

Given a string s, return the number of substrings that are palindromes. A
substring is a contiguous sequence of characters. Different starting or ending
indices count as different substrings, even when their text is the same.

Examples:
s = "abc" -> 3
s = "aaa" -> 6
"""


"""
Expand around center:
Every palindrome has either one center character (odd length) or a center
between two characters (even length). Start from both center types at every
index and expand outward. Each successful expansion identifies one palindrome,
so increment the count.

Time: O(n^2)
Space: O(1)
"""


class Solution:
	def countSubstrings(self, s: str) -> int:
		n = len(s)

		if n == 0:
			return 0
		elif n == 1:
			return 1

		res = 0

		for i in range(n):
			# Check for even-length palindromes.
			l = i
			r = i + 1
			while l >= 0 and r < n and s[l] == s[r]:
				res += 1
				l -= 1
				r += 1

			# Check for odd-length palindromes.
			l = i
			r = i
			while l >= 0 and r < n and s[l] == s[r]:
				res += 1
				l -= 1
				r += 1

		return res


"""
Tabulation:
Let dp[left][right] be true when s[left:right + 1] is a palindrome. The
substring is palindromic if its endpoints match and it has at most 3 characters
or its inner substring is palindromic. Count each true table entry.

Time: O(n^2)
Space: O(n^2)
"""


class TabulationSolution:
	def countSubstrings(self, s: str) -> int:
		length = len(s)
		is_palindrome = [[False] * length for _ in range(length)]
		count = 0

		for left in range(length - 1, -1, -1):
			for right in range(left, length):
				if s[left] == s[right] and (
					right - left <= 2 or is_palindrome[left + 1][right - 1]
				):
					is_palindrome[left][right] = True
					count += 1

		return count
