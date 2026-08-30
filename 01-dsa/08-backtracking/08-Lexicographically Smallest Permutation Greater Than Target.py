'''
3720. Lexicographically Smallest Permutation Greater Than Target

Given lowercase strings `s` and `target` of equal length, return the
lexicographically smallest permutation of `s` that is strictly greater than
`target`. Return "" if no such permutation exists.

Examples:
s = "abc",  target = "bba"  -> "bca"
s = "leet", target = "code" -> "eelt"
s = "baba", target = "bbaa" -> ""

Greedy idea:
Match target from left to right whenever possible. At the first position where
we can use a remaining character greater than target[i], use the SMALLEST such
character, then append all remaining characters in sorted order.

If no greater character is available, backtrack: undo one matched character
and try to increase that earlier position instead.
'''

from typing import List


# Time O(26 * n) = O(n) | Extra space O(26) = O(1)
class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        counts = [0] * 26
        for char in s:
            counts[ord(char) - ord("a")] += 1

        answer: List[str] = []
        index = 0

        # Try to keep the prefix exactly equal to target.
        while index < len(target):
            target_char = ord(target[index]) - ord("a")

            if counts[target_char] == 0:
                break

            answer.append(target[index])
            counts[target_char] -= 1
            index += 1

        while True:
            # At this index, make the answer greater by the smallest amount.
            if index < len(target):
                target_char = ord(target[index]) - ord("a")

                for char_index in range(target_char + 1, 26):
                    if counts[char_index] > 0:
                        answer.append(chr(ord("a") + char_index))
                        counts[char_index] -= 1

                        # Once greater, the smallest suffix is sorted order.
                        for remaining_char in range(26):
                            answer.extend(
                                chr(ord("a") + remaining_char)
                                for _ in range(counts[remaining_char])
                            )

                        return "".join(answer)

            # Cannot increase here. Undo the previous equal-prefix choice and
            # try to make an earlier position greater.
            if index == 0:
                return ""

            index -= 1
            removed_char = ord(answer.pop()) - ord("a")
            counts[removed_char] += 1


'''
Test cases:

1. s = "abc",  target = "bba"  -> "bca"
2. s = "leet", target = "code" -> "eelt"
3. s = "baba", target = "bbaa" -> ""
4. s = "abc",  target = "abc"  -> "acb"

Test result: all expected outputs pass.

Memory hook:
    Match target prefix -> increase one position minimally -> sort the suffix.
    If you cannot increase, undo one prefix character and try earlier.
'''
