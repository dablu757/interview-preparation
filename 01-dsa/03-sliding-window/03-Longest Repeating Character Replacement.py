'''
424. Longest Repeating Character Replacement

You are given a string s and an integer k. You can choose any character of 
the string and change it to any other uppercase English character. 
You can perform this operation at most k times.

Return the length of the longest substring containing the same 
letter you can get after performing the above operations.

 

Example 1:

Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
'''

#solution
'''
WINDOW
   ↓
Keep the MOST FREQUENT character
   ↓
Replace everything else
   ↓
replacements = window_size - maxFreq
   ↓
if replacements > k
   → move left
'''

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqMap = {}
        left = 0
        maxFreq = 0
        ans = 0

        for right in range(len(s)):
            freqMap[s[right]] = freqMap.get(s[right], 0) + 1

            maxFreq = max(maxFreq, freqMap[s[right]])

            while (right - left + 1) - maxFreq > k:
                freqMap[s[left]] -= 1

                if freqMap[s[left]] == 0:
                    del freqMap[s[left]]

                left += 1

            ans = max(ans, right - left + 1)

        return ans

