'''
567. Permutation in String

Given two strings s1 and s2, return true if s2 contains a permutation of s1, or 
false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.

 

Example 1:

Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
'''

# 1. Your approach — Brute Force
''''
You check every substring of s2 having the same length as s1, then sort it and compare.

Complexity
    Number of windows: O(m)
    Sorting each window: O(n log n)
    Time: O(m × n log n)
    Space: O(n) for the substring/sorting


for i in range(m - n + 1):
    substr = s2[i:i+n]
    if "".join(sorted(substr)) == "".join(sorted(s1)):
        return True

'''


# 2. Optimal Approach — Sliding Window + Frequency. 
'''
The pattern to remember
    Fixed-size Sliding Window
            ↓
    Window size = len(s1)
            ↓
    Maintain character frequencies
            ↓
    Add s2[right]
            ↓
    Remove s2[left] when window becomes too large
            ↓
    Compare frequencies

Interview one-liner

“Since every permutation has the same character frequencies as s1, 
I use a fixed-size sliding window over s2 and maintain character counts. 
Whenever the window's frequency array matches s1's frequency array, 
that window is a permutation of s1.”

'''


''' 
The key observation:

    A permutation has exactly the same character frequencies as the original string.


When we find matching frequency maps → True.

Interview-friendly solution

'''
class Solution:
    # Time: O(m)
    # Space: O(1)
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        if n > m:
            return False

        freq1 = {}
        freq2 = {}

        for ch in s1:
            freq1[ch] = freq1.get(ch, 0) + 1

        left = 0

        for right in range(m):
            freq2[s2[right]] = freq2.get(s2[right], 0) + 1

            # Keep window size equal to len(s1)
            if right - left + 1 > n:
                freq2[s2[left]] -= 1

                if freq2[s2[left]] == 0:
                    del freq2[s2[left]]

                left += 1

            if freq1 == freq2:
                return True

        return False


# 3. Best interview solution — 26-character array
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        if n > m:
            return False

        freq1 = [0] * 26
        freq2 = [0] * 26

        for ch in s1:
            freq1[ord(ch) - ord('a')] += 1

        left = 0

        for right in range(m):
            freq2[ord(s2[right]) - ord('a')] += 1

            if right - left + 1 > n:
                freq2[ord(s2[left]) - ord('a')] -= 1
                left += 1

            if freq1 == freq2:
                return True

        return False

