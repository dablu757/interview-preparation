'''
Problem

    Given a string s, find the length of the longest substring without 
    repeating characters.

    Example:

    s = "abcabcbb"

    Longest substring = "abc"
    Answer = 3

'''

# 1. Brute Force — O(n³)
'''
Idea
    Generate every possible substring and check whether it contains duplicate characters.
'''
class Solution:
    def lengthOfLongestSubstring(self, s):
        max_len = 0

        for i in range(len(s)):
            for j in range(i, len(s)):
                substring = s[i:j + 1]

                if len(set(substring)) == len(substring):
                    max_len = max(max_len, len(substring))

        return max_len


#optimal soluton
'''
I use a sliding window with a frequency map.

right expands the window. If a duplicate character appears, I move left forward until 
the window becomes valid again.

The window always contains unique characters, and I keep updating the maximum window length.

Because both pointers move only forward, the time complexity is O(n) and the space complexity is O(n).

Key idea:
    right → expand | duplicate → left → shrink | valid → update max
'''
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        freqMap = {}
        left = 0
        longestSubstring = 0

        if n == 0:
            return longestSubstring

        for right in range(n):
            freqMap[s[right]] = freqMap.get(s[right], 0) + 1

            while left <= right and len(freqMap) < right - left + 1:
                freqMap[s[left]] -= 1

                if freqMap[s[left]] == 0:
                    del freqMap[s[left]]

                left += 1

            longestSubstring = max(longestSubstring, right - left + 1)

        return longestSubstring
