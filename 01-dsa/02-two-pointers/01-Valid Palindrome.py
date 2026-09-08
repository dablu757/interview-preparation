'''
125. Valid Palindrome

A phrase is a palindrome if, after converting all uppercase letters into lowercase 
letters and removing all non-alphanumeric characters, 
it reads the same forward and backward. 
Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

 
Example 1:

Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
'''

'''
Approach

Use two pointers:

    left → beginning of the string
    right → end of the string

Then:

If s[left] is not alphanumeric, move left.
If s[right] is not alphanumeric, move right.
Compare both characters after converting them to lowercase.
If they are different → return false.
Otherwise move both pointers inward.
If pointers cross → return true.

'''
class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l,r = 0,len(s)-1

        def is_alphanumaric(c):
            if (
                'a'<=c<='z' or
                '0'<=c<='9' or 
                'A'<=c<='Z'
            ):
                return True

            return False

        while l<r:
            while l<r and not is_alphanumaric(s[l]):
                l+=1

            while l<r and not is_alphanumaric(s[r]):
                r-=1

            if s[l].lower()!=s[r].lower():
                return False

            l+=1
            r-=1
        return True
        
