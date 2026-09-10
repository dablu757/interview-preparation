'''
76. Minimum Window Substring

Given two strings s and t of lengths m and n respectively, 
return the minimum window substring of s such that every character 
in t (including duplicates) is included in the window. 
If there is no such substring, return the empty string "".

Example 1:

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
'''


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        # Build frequency map for t
        freqT = {}
        for ch in t:
            freqT[ch] = freqT.get(ch, 0) + 1

        # 'count' = number of distinct characters still needed to satisfy the window
        count = len(freqT)
        l = 0
        best_len = float('inf')
        best_start = -1

        # Expand the window with 'r'
        for r, ch in enumerate(s):
            if ch in freqT:
                freqT[ch] -= 1
                # When a char's required count hits 0, we have satisfied that char
                if freqT[ch] == 0:
                    count -= 1

            # Try to shrink from the left while the window is valid
            while count == 0:
                # Update best window
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_start = l

                left_ch = s[l]
                if left_ch in freqT:
                    freqT[left_ch] += 1
                    # If this goes > 0, we now miss one required char
                    if freqT[left_ch] > 0:
                        count += 1
                l += 1

        return "" if best_start == -1 else s[best_start:best_start + best_len]