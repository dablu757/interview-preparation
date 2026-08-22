'''
846. Hand of Straights

Given an array of integers hand and an integer groupSize, return True if the
cards can be rearranged into groups of `groupSize` consecutive cards.

Example:
hand = [1, 2, 3, 6, 2, 3, 4, 7, 8]
groupSize = 3
Output: True
Groups: [1,2,3], [2,3,4], [6,7,8]

Greedy rule:
Always start a group with the smallest card that is still unused. That card
cannot go after a smaller card, because no smaller unused card remains to
start that earlier consecutive group.
'''

from collections import Counter
from typing import List


# 1. Brute force: Time O(n^2) | Extra space O(n)
class BruteForceSolution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        remaining_cards = sorted(hand)

        # Repeatedly build one group starting with the smallest remaining card.
        while remaining_cards:
            group_start = remaining_cards[0]

            for card in range(group_start, group_start + groupSize):
                if card not in remaining_cards:
                    return False
                remaining_cards.remove(card)

        return True


'''
How to optimize:
Removing from a Python list costs O(n), which makes the brute-force solution
slow. Instead, store each card's frequency in a hash map.

For each smallest card with a positive count:
1. It must start one or more groups.
2. Let `groups_to_make` be its count.
3. Every card from `start` to `start + groupSize - 1` must have at least that
   many copies. Decrease each count by `groups_to_make`.

Example: if count[1] = 2 and groupSize = 3, then there must be at least two
copies each of 2 and 3, because the two 1s must start [1,2,3] groups.

Complexity:
- Sorting distinct card values costs O(n log n).
- Frequency updates touch each card occurrence across the groups: O(n).
- Overall time: O(n log n); extra space: O(n).
'''


# 2. Optimal greedy: Time O(n log n) | Extra space O(n)
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        counts = Counter(hand)

        for group_start in sorted(counts):
            groups_to_make = counts[group_start]

            if groups_to_make == 0:
                continue

            # Use every copy of the smallest remaining card to start groups.
            for card in range(group_start, group_start + groupSize):
                if counts[card] < groups_to_make:
                    return False
                counts[card] -= groups_to_make

        return True
