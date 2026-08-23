# Intervals & Greedy — Revision Cheat Sheet

## How to recognize the pattern

| Problem shape | First idea |
|---|---|
| Merge, insert, or detect overlapping ranges | Sort by start time, then compare with the previous merged interval. |
| Count simultaneous intervals | Sort by start time and keep end times in a min-heap. |
| Reachability with forward jumps | Track the farthest reachable index. |
| Circular route with gains and costs | Track a running tank; restart after a negative prefix. |
| Build consecutive groups from duplicates | Repeatedly start from the smallest remaining value. |

## 1. Insert Interval — 57

**Pattern:** three-phase interval scan. The input is already sorted and has no
overlaps.

1. Add intervals completely before `newInterval`: `end < new_start`.
2. Merge overlaps: `start <= new_end`.
3. Add the merged interval, then everything after it.

```python
result = []
i = 0
start, end = newInterval

while i < len(intervals) and intervals[i][1] < start:
    result.append(intervals[i])
    i += 1

while i < len(intervals) and intervals[i][0] <= end:
    start = min(start, intervals[i][0])
    end = max(end, intervals[i][1])
    i += 1

result.append([start, end])
result.extend(intervals[i:])
```

**Remember:** touching intervals overlap here: `[1, 3]` and `[3, 5]` merge.
**Complexity:** `O(n)` time, `O(n)` result space.

## 2. Merge Intervals — 56

**Pattern:** sort + merge into the last result interval.

```python
intervals.sort()
result = [intervals[0]]

for start, end in intervals[1:]:
    last_end = result[-1][1]
    if start <= last_end:
        result[-1][1] = max(last_end, end)
    else:
        result.append([start, end])
```

**Critical detail:** use `max(last_end, end)`. A contained interval must not
shrink the current merged interval: `[1, 10] + [3, 5] -> [1, 10]`.

**Why only compare `result[-1]`?** After sorting, any possible overlap is with
the most recent merged interval.

**Complexity:** `O(n log n)` time, `O(n)` extra space.

## 3. Meeting Rooms — 252

**Pattern:** sort by start; adjacent meetings reveal every conflict.

```python
intervals.sort(key=lambda meeting: meeting[0])

for i in range(1, len(intervals)):
    if intervals[i][0] < intervals[i - 1][1]:
        return False
return True
```

**Boundary:** `current_start == previous_end` is valid—one meeting can end
exactly as the next starts. Therefore use `<`, not `<=`.

**Complexity:** `O(n log n)` time; `O(1)` extra space apart from sorting.

## 4. Meeting Rooms II — 253

**Pattern:** min-heap of end times = rooms currently in use.

```python
intervals.sort(key=lambda meeting: meeting[0])
ends = []

for start, end in intervals:
    if ends and ends[0] <= start:
        heappop(ends)      # reuse the earliest free room
    heappush(ends, end)

return len(ends)
```

**Why a min-heap?** The earliest ending meeting is the first room that could
be reused.

**Boundary:** use `ends[0] <= start`; touching meetings share a room.
**Complexity:** `O(n log n)` time, `O(n)` space.

## 5. Jump Game — 55

**Pattern:** maintain the farthest index reachable from all positions seen.

```python
farthest = 0

for i, jump in enumerate(nums):
    if i > farthest:
        return False       # this position is unreachable

    farthest = max(farthest, i + jump)
    if farthest >= len(nums) - 1:
        return True

return True
```

**Greedy insight:** among all reachable choices, only the greatest reach
matters; a smaller reach can never be better.

**Complexity:** `O(n)` time, `O(1)` space.

## 6. Gas Station — 134

**Pattern:** running net gain + reset the candidate start after failure.

```python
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

return -1 if total < 0 else start
```

**Two facts to say in an interview:**

- If `total < 0`, total gas is insufficient, so no start can work.
- If the tank becomes negative at `i`, every start from the current `start`
  through `i` fails. Reset to `i + 1`.

**Complexity:** `O(n)` time, `O(1)` space.

## 7. Hand of Straights — 846

**Pattern:** frequency map + always consume a group beginning at the smallest
remaining card.

```python
if len(hand) % groupSize != 0:
    return False

freq = Counter(hand)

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
```

**Why smallest first?** That card cannot belong after any smaller unused
card, so it must begin a group.

**Common mistake:** do not create just one group for every value in
`sorted(freq)`. Those are distinct keys, but duplicates may require the same
starting card to be processed repeatedly. Use `while freq` instead.

**Python reminders:** `min(freq)` finds the smallest key; `freq.get(x, 0)`
safely handles missing cards; `del freq[x]` removes exhausted keys.

**Complexity:** `O(n log n)` time, `O(n)` space.

## Final interview checklist

- Are intervals sorted? If not, sort by start time.
- Does equality mean overlap or a valid handoff? Choose `<` vs `<=` carefully.
- When merging, preserve the farthest endpoint with `max`.
- For greedy scans, state the invariant: farthest reach, active room ends,
  current tank, or smallest remaining card.
- Before returning an index or answer, check the global feasibility condition
  when one exists (for example, `total >= 0` in Gas Station).
