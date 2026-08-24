'''
39. Combination Sum

Given an array of DISTINCT positive integers `candidates` and a target, return
all unique combinations whose values sum to target. A candidate may be used
unlimited times. The combinations may be returned in any order.

Example:
candidates = [2, 3, 6, 7], target = 7
Output = [[2, 2, 3], [7]]

Backtracking choices at every candidate index:
1. Take the candidate again (stay at the same index because reuse is allowed).
2. Skip it (move to the next index).

Because candidates are positive, once the remaining target becomes negative,
that path can never become valid.
'''

from typing import List


# 1. Brute force: Time O(n^(target / min(candidates))) | Extra space O(target)
class BruteForceSolution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        combinations = set()

        def generate(current: List[int], total: int) -> None:
            if total == target:
                # Different orders represent the same combination, so normalize
                # before storing it in a set.
                combinations.add(tuple(sorted(current)))
                return

            if total > target:
                return

            # Try every candidate next; this also creates duplicate orderings,
            # such as [2, 3, 2] and [2, 2, 3].
            for candidate in candidates:
                current.append(candidate)
                generate(current, total + candidate)
                current.pop()

        generate([], 0)
        return [list(combination) for combination in combinations]


'''
How the optimal backtracking avoids duplicates:

Process candidates in their input order. When choosing a candidate at `index`,
recurse with the SAME index, so it can be reused. When skipping it, recurse
with `index + 1`. A path can never return to an earlier candidate index.

For example, after the search skips candidate 2 and chooses candidate 3, it
can never go back and choose 2. Therefore permutations such as [2, 3, 2] and
[2, 2, 3] are not both generated, and no set is needed to remove duplicates.

Choose -> recurse -> unchoose:
    path.append(candidates[index])
    dfs(index, remaining - candidates[index])  # reuse allowed
    path.pop()

Interview explanation:
`index` tells us which candidate we are deciding about. On the take branch we
keep the same index, allowing that candidate to be used again. On the not-take
branch we move to `index + 1`, so we never return to an earlier candidate.
That fixed candidate order prevents permutations such as [2, 3, 2] after
[2, 2, 3] has already represented the same combination.
'''


# 2. Optimal backtracking: Time O(n^(target / min(candidates))) | Extra space O(target)
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(candidates)

        def helper(index: int, curr: List[int], remaining: int) -> None:
            if remaining == 0:
                res.append(curr[:])
                return

            if index >= n or remaining < 0:
                return

            # Take: stay at this index because a number may be reused.
            curr.append(candidates[index])
            helper(index, curr, remaining - candidates[index])
            curr.pop()

            # Skip: move to the next candidate.
            helper(index + 1, curr, remaining)

        helper(0, [], target)
        return res


# 3. Loop-style backtracking: Time O(n^(target / min(candidates))) | Extra space O(target)
class LoopBacktrackingSolution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates = sorted(candidates)

        def dfs(start: int, remaining: int, path: List[int]) -> None:
            if remaining == 0:
                result.append(path[:])
                return

            for index in range(start, len(candidates)):
                candidate = candidates[index]

                if candidate > remaining:
                    break  # sorted candidates let us prune the rest too

                path.append(candidate)
                dfs(index, remaining - candidate, path)  # index: reuse allowed
                path.pop()

        dfs(0, target, [])
        return result
