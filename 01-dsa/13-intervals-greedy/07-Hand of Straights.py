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

        hand.sort()

        while hand:
            first = hand[0]

            for i in range(groupSize):
                card = first + i

                if card not in hand:
                    return False

                hand.remove(card)

        return True


'''
Interview note: a common frequency-map mistake

This looks reasonable, but is incorrect:

    freq = Counter(hand)

    for card in sorted(freq):
        if freq[card] == 0:
            continue

        for i in range(groupSize):
            current = card + i
            if freq[current] <= 0:
                return False
            freq[current] -= 1

Why? `sorted(freq)` contains every DISTINCT card value exactly once.

For hand = [1, 1, 2, 2, 3, 3] and groupSize = 3, the first pass creates
[1, 2, 3], but one copy of each card remains. We must process 1 again to
create another [1, 2, 3]. Instead, the loop moves to 2 and incorrectly tries
to create [2, 3, 4].

Key lesson:
Do not confuse distinct values with remaining elements. Keep finding the
smallest remaining card, consume one consecutive group, delete exhausted
keys, and repeat until no cards remain.

Useful Python reminders:
- Counter(hand): creates a frequency map.
- min(freq): returns the smallest remaining card value.
- freq.get(card, 0): safely treats a missing card as frequency 0.
- del freq[card]: removes a card key after all copies are consumed.

Complexity of the solution below: O(n log n) time and O(n) extra space.
'''


# 2. Optimal greedy: Time O(n log n) | Extra space O(n)
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        freq = Counter(hand)

        # Always form the next group from the smallest remaining card.
        while freq:
            first = min(freq)

            for offset in range(groupSize):
                card = first + offset

                if freq.get(card, 0) == 0:
                    return False

                freq[card] -= 1
                if freq[card] == 0:
                    del freq[card]

        return True
