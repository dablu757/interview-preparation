'''
134. Gas Station

There are n gas stations in a circle. gas[i] is the gas at station i, and
cost[i] is the gas needed to travel from station i to station (i + 1) % n.
Return the starting station index if it is possible to travel around the circle
once; otherwise return -1.

Example:
gas  = [1, 2, 3, 4, 5]
cost = [3, 4, 5, 1, 2]
Output: 3
'''

from typing import List


# 1. Brute force: Time O(n^2) | Extra space O(1)
class BruteForceSolution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        station_count = len(gas)

        # Try every station as a possible starting point.
        for start in range(station_count):
            tank = 0
            completed_trip = True

            for step in range(station_count):
                station = (start + step) % station_count
                tank += gas[station] - cost[station]

                if tank < 0:
                    completed_trip = False
                    break

            if completed_trip:
                return start

        return -1


'''
How to optimize:
Let net_gas at a station be gas[i] - cost[i].

1. If sum(gas) < sum(cost), a full trip is impossible from every station.
2. While scanning, keep `current_tank` from the current candidate start.
3. If current_tank becomes negative at index i, no station from the current
   start through i can be a valid starting station. Reset the candidate start
   to i + 1 and reset current_tank to 0.

Why can we skip all those stations?
They reached the same negative prefix. Starting later among them would have
even less gas available before reaching i, so it would also fail.

If total_gas >= total_cost, the final candidate is guaranteed to work.

Easy way to remember:

current_tank < 0
    -> current starting point failed
    -> every station from `start` through the current station also fails
    -> start = current station + 1
    -> reset current_tank = 0 and try again

Separately:

total_gas < total_cost
    -> completing the circle is impossible
    -> return -1

Interviewer explanation: why can we skip every station before failure?

Suppose `start = A` and the net gas values are:

        A       B       C       D
       +4      -2      -5      -3
        |
       +4  ->  +2  ->  -3   (failure at C)

We failed because:
sum(A ... C) < 0

The important detail is that A was our current candidate. Therefore, before
the failure, every earlier cumulative sum was non-negative:
sum(A ... A) >= 0
sum(A ... B) >= 0
sum(A ... C) < 0

For any possible new start `j` between A and C:
sum(j ... C) = sum(A ... C) - sum(A ... j - 1)

`sum(A ... C)` is negative, and `sum(A ... j - 1)` is non-negative.
So sum(j ... C) is also negative. Starting at j will also run out of gas on
or before C. Thus no station from A through C can be the answer, and we can
safely set `start = C + 1`.
'''


# 2. Optimal greedy: Time O(n) | Extra space O(1)
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):

            diff = gas[i] - cost[i]

            total += diff
            tank += diff

            if tank < 0:
                start = i + 1
                tank = 0

        if total < 0:
            return -1

        return start
