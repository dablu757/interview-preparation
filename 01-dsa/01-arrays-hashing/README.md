Arrays & Hashing — Quick Interview Cheat Sheet
1. Two Sum

Pattern: HashMap

Brute Force → check every pair → O(n²)
Optimal → store number → index in HashMap
For each number, find target - number
Time: O(n)
Space: O(n)

Remember:

"Find complement → HashMap"

2. Contains Duplicate

Pattern: HashSet

Brute Force → compare every pair → O(n²)
Sorting → O(n log n)
Optimal → add elements to a Set and check if already present
Time: O(n)
Space: O(n)

Remember:

"Have I seen this before? → HashSet"

3. Valid Anagram

Pattern: Frequency Counting

Sorting → compare sorted strings → O(n log n)
Counter/HashMap → count characters → O(n)
If only lowercase a-z, use an array of size 26
Mapping: ord(char) - ord('a')
Time: O(n)
Space: O(1) with 26-character array

Remember:

"Same characters with same frequency?"

4. Group Anagrams

Pattern: Frequency Signature / HashMap

Sorting each word can be used → O(n × k log k)
Better → create a frequency signature for each word
Use that signature as the HashMap key
Anagrams have the same frequency signature
Time: O(n × k)
Space: O(n × k)

Remember:

"Anagrams → same frequency signature"

5. Top K Frequent Elements

Pattern: Frequency + Heap/Bucket

Count frequencies using HashMap/Counter
Brute/Basic → sort by frequency → O(n log n)
Better → Min Heap of size k → O(n log k)
Optimal → Bucket Sort → O(n)

Bucket idea:

bucket[frequency] = elements having that frequency

Then traverse from highest frequency to lowest.

Remember:

"Top K → Min Heap or Bucket Sort"

6. Product of Array Except Self

Pattern: Prefix + Suffix

For every index:

answer = left product × right product
Brute Force → O(n²)
Prefix + Suffix arrays → O(n) time, O(n) space
Optimal → store prefix in result + maintain suffix variable
Time: O(n)
Extra Space: O(1)

Important: Don't use division because of 0.

Remember:

"Except Self → LEFT × RIGHT"

7. Longest Consecutive Sequence

Pattern: HashSet

Brute Force → repeated list search → O(n²)
Sorting → O(n log n)
Optimal → HashSet → O(n) average
Only start a sequence when:
num - 1 does NOT exist

Then keep checking:

num + 1
num + 2
num + 3 ...

Remember:

"Find sequence START → HashSet"

Complexity Summary
Problem	Main Pattern	Optimal Time	Space
Two Sum	HashMap	O(n)	O(n)
Contains Duplicate	HashSet	O(n)	O(n)
Valid Anagram	Frequency Array	O(n)	O(1)
Group Anagrams	Frequency Signature	O(n×k)	O(n×k)
Top K Frequent	Bucket / Heap	O(n)	O(n)
Product Except Self	Prefix + Suffix	O(n)	O(1) extra
Longest Consecutive	HashSet	O(n)	O(n)
⭐ Pattern Recognition

When you see:

"Have I seen this element?"
→ HashSet

"How many times does this occur?"
→ HashMap / Counter

"Find complement"
→ HashMap

"Are these strings anagrams?"
→ Frequency counting

"Group anagrams"
→ Frequency signature + HashMap

"Top K"
→ Heap / Bucket Sort

"Product/sum except current"
→ Prefix + Suffix

"Longest consecutive"
→ HashSet + find sequence start

SDE-2 Interview Formula

For every problem, explain in this order:

Brute Force → Bottleneck → Data Structure/Pattern → Optimal Approach → Complexity

That is probably the most useful version to keep in your README for quick revision.







# Arrays & Hashing --- Interview Cheat Sheet

> **Goal:** Quickly revise the most important patterns, approaches,
> complexities, and interview explanations for the Arrays & Hashing
> problems in this folder.

------------------------------------------------------------------------

## 0. Core Patterns to Remember

  -----------------------------------------------------------------------
  Pattern                 When to Use             Typical Complexity
  ----------------------- ----------------------- -----------------------
  HashSet                 Fast existence /        O(1) average lookup
                          duplicate lookup        

  HashMap / Counter       Frequency or key-value  O(1) average lookup
                          mapping                 

  Sorting                 Need ordered data or    O(n log n)
                          can accept O(n log n)   

  Frequency Array         Small fixed             O(n)
                          character/value range   

  Two Pointers            Pair/search problems in O(n)
                          sorted data             

  Prefix/Suffix           Product/sum information O(n)
                          on both sides           

  Bucket Sort             Values/frequencies have O(n)
                          a bounded range         

  Heap                    Need top K / smallest K O(n log k)
                          / largest K             
  -----------------------------------------------------------------------

### Interview Rule

When solving an array problem, ask:

1.  Can I use a **HashSet** for O(1) existence checks?
2.  Can I use a **HashMap/Counter** for frequency?
3.  Can I avoid sorting?
4.  Is there a **prefix/suffix** pattern?
5.  Is there a **two-pointer** pattern?
6.  Is there a bounded range that allows **bucket/frequency array**?
7.  If it asks for **Top K**, should I use a heap or bucket sort?

------------------------------------------------------------------------

# 1. Two Sum

## Problem

Given an array `nums` and target `target`, return indices of two numbers
whose sum equals the target.

Example:

``` text
nums = [2, 7, 11, 15]
target = 9

Output = [0, 1]
```

------------------------------------------------------------------------

## Approach 1 --- Brute Force

Check every pair.

``` python
class Solution:
    def twoSum(self, nums, target):
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
```

### Complexity

-   Time: `O(n^2)`
-   Space: `O(1)`

------------------------------------------------------------------------

## Approach 2 --- HashMap ⭐

For every `num`, we need:

``` text
target - num
```

If that value was already seen, we found the answer.

``` python
class Solution:
    def twoSum(self, nums, target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i
```

### Example

``` text
nums = [2, 7, 11, 15]
target = 9
```

For `2`:

``` text
complement = 9 - 2 = 7
7 not seen
store 2 → 0
```

For `7`:

``` text
complement = 9 - 7 = 2
2 exists
```

Answer:

``` text
[0, 1]
```

### Complexity

-   Time: `O(n)` average
-   Space: `O(n)`

### Interview Explanation

> "I can solve this in O(n) using a hash map. For each number, I
> calculate its complement `target - num` and check whether that
> complement has already been seen. If yes, I return the two indices;
> otherwise I store the current number and its index."

------------------------------------------------------------------------

# 2. Contains Duplicate

## Problem

Return `True` if any value appears at least twice.

Example:

``` text
nums = [1, 2, 3, 1]

Output = True
```

------------------------------------------------------------------------

## Approach 1 --- Brute Force

``` python
class Solution:
    def containsDuplicate(self, nums):
        n = len(nums)

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == nums[j]:
                    return True

        return False
```

### Complexity

-   Time: `O(n^2)`
-   Space: `O(1)`

------------------------------------------------------------------------

## Approach 2 --- Sorting

``` python
class Solution:
    def containsDuplicate(self, nums):
        nums.sort()

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True

        return False
```

### Complexity

-   Time: `O(n log n)`
-   Space: `O(1)` auxiliary

------------------------------------------------------------------------

## Approach 3 --- HashSet ⭐

``` python
class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False
```

Or simply:

``` python
class Solution:
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))
```

### Complexity

-   Time: `O(n)` average
-   Space: `O(n)`

### Interview Explanation

> "I use a hash set because I only need to know whether a value has
> already appeared. Set lookup is O(1) average, so the overall solution
> is O(n)."

------------------------------------------------------------------------

# 3. Valid Anagram

## Problem

Given two strings `s` and `t`, determine whether `t` is an anagram of
`s`.

Example:

``` text
s = "anagram"
t = "nagaram"

Output = True
```

------------------------------------------------------------------------

## Approach 1 --- Sorting

If two strings are anagrams, their sorted characters are identical.

``` python
class Solution:
    def isAnagram(self, s, t):
        return sorted(s) == sorted(t)
```

### Complexity

-   Time: `O(n log n)`
-   Space: `O(n)`

------------------------------------------------------------------------

## Approach 2 --- HashMap / Counter

``` python
from collections import Counter

class Solution:
    def isAnagram(self, s, t):
        return Counter(s) == Counter(t)
```

### Complexity

-   Time: `O(n)`
-   Space: `O(n)`

------------------------------------------------------------------------

## Approach 3 --- Frequency Array ⭐

If the input contains only lowercase English letters, use an array of
size 26.

``` python
class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        counts = [0] * 26

        for char in s:
            counts[ord(char) - ord('a')] += 1

        for char in t:
            counts[ord(char) - ord('a')] -= 1

        return all(count == 0 for count in counts)
```

### `ord()` Reminder

``` python
ord('a') = 97
ord('b') = 98
ord('c') = 99

ord('A') = 65
```

Therefore:

``` python
ord('c') - ord('a')
= 99 - 97
= 2
```

So `c` maps to index `2`.

``` text
a → 0
b → 1
c → 2
...
z → 25
```

### Complexity

-   Time: `O(n)`
-   Space: `O(1)` because the array always has 26 elements.

### Interview Explanation

> "Because the input is lowercase English letters, I can use a
> fixed-size frequency array instead of a hash map. Each character maps
> to an index using `ord(char) - ord('a')`, giving O(n) time and O(1)
> auxiliary space."

------------------------------------------------------------------------

# 4. Group Anagrams

## Problem

Group strings that are anagrams.

Example:

``` text
Input:
["eat", "tea", "tan", "ate", "nat", "bat"]

Output:
[
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
```

------------------------------------------------------------------------

## Approach 1 --- Sorted String as Key

For every word, sort its characters.

``` text
eat → aet
tea → aet
ate → aet

tan → ant
nat → ant
```

Use the sorted string as the dictionary key.

``` python
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        groups = defaultdict(list)

        for word in strs:
            key = ''.join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
```

### Complexity

Let:

-   `n` = number of strings
-   `k` = average string length

Sorting every string costs `O(k log k)`.

Overall:

-   Time: `O(n * k log k)`
-   Space: `O(n * k)`

------------------------------------------------------------------------

## Approach 2 --- Character Frequency Key ⭐

Instead of sorting, count the 26 letters.

``` python
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        groups = defaultdict(list)

        for word in strs:
            count = [0] * 26

            for char in word:
                count[ord(char) - ord('a')] += 1

            key = tuple(count)
            groups[key].append(word)

        return list(groups.values())
```

### Why `tuple(count)`?

Lists are mutable and cannot be dictionary keys.

Tuples are immutable and hashable.

``` python
key = tuple(count)
```

### Complexity

If there are `n` strings of average length `k`:

-   Time: `O(n * k)`
-   Space: `O(n * k)` for storing groups/keys.

### Interview Explanation

> "Instead of sorting each string, I create a frequency signature of its
> 26 characters. Anagrams have exactly the same frequency signature, so
> I use that signature as the hash-map key. This improves the per-string
> processing from O(k log k) to O(k)."

------------------------------------------------------------------------

# 5. Top K Frequent Elements

## Problem

Return the `k` most frequent elements.

Example:

``` text
nums = [1, 1, 1, 2, 2, 3]
k = 2

Output = [1, 2]
```

------------------------------------------------------------------------

## Approach 1 --- Count + Sort

``` python
from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        freq = Counter(nums)

        sorted_nums = sorted(
            freq.keys(),
            key=lambda x: freq[x],
            reverse=True
        )

        return sorted_nums[:k]
```

### Complexity

-   Time: `O(n + m log m)`
-   Space: `O(m)`

where `m` = number of unique elements.

------------------------------------------------------------------------

## Approach 2 --- Min Heap

Maintain a heap of size `k`.

``` python
import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        freq = Counter(nums)
        heap = []

        for num, count in freq.items():
            heapq.heappush(heap, (count, num))

            if len(heap) > k:
                heapq.heappop(heap)

        return [num for count, num in heap]
```

### Complexity

-   Time: `O(n + m log k)`
-   Space: `O(m + k)`

### Why min heap?

We only need the top `k`.

If the heap becomes larger than `k`, remove the element with the
smallest frequency.

------------------------------------------------------------------------

## Approach 3 --- Bucket Sort ⭐

Frequency can be at most `n`.

So create:

``` text
bucket[frequency] = numbers having that frequency
```

``` python
from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        freq = Counter(nums)

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in freq.items():
            buckets[count].append(num)

        result = []

        for count in range(len(buckets) - 1, 0, -1):
            for num in buckets[count]:
                result.append(num)

                if len(result) == k:
                    return result
```

### Complexity

-   Frequency counting: `O(n)`
-   Bucket creation: `O(n)`
-   Traversal: `O(n)`

**Time: `O(n)`**

**Space: `O(n)`**

### Interview Explanation

> "Because an element's frequency is bounded between 1 and n, I can use
> bucket sort. The bucket index represents frequency. I then traverse
> the buckets from highest frequency to lowest until I collect k
> elements."

------------------------------------------------------------------------

# 6. Product of Array Except Self

## Problem

For every index, return the product of all elements except the current
element.

Example:

``` text
nums = [1, 2, 3, 4]

Output = [24, 12, 8, 6]
```

------------------------------------------------------------------------

## Approach 1 --- Brute Force

``` python
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        for i in range(n):
            product = 1

            for j in range(n):
                if i != j:
                    product *= nums[j]

            result[i] = product

        return result
```

### Complexity

-   Time: `O(n^2)`
-   Space: `O(1)` auxiliary

------------------------------------------------------------------------

## Approach 2 --- Prefix + Suffix Arrays

For every index:

``` text
answer[i] =
left product × right product
```

``` python
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n
        result = [1] * n

        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        for i in range(n):
            result[i] = left[i] * right[i]

        return result
```

### Complexity

-   Time: `O(n)`
-   Space: `O(n)`

------------------------------------------------------------------------

## Approach 3 --- Optimal ⭐

Store prefix products directly in `result`.

Then maintain a running suffix product.

``` python
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        result = [1] * n

        # Prefix product
        for i in range(1, n):
            result[i] = result[i - 1] * nums[i - 1]

        # Suffix product
        suffix = 1

        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result
```

### Dry Run

``` text
nums = [1, 2, 3, 4]
```

After prefix pass:

``` text
result = [1, 1, 2, 6]
```

Right-to-left:

``` text
i = 3
result[3] = 6 × 1 = 6
suffix = 4

i = 2
result[2] = 2 × 4 = 8
suffix = 12

i = 1
result[1] = 1 × 12 = 12
suffix = 24

i = 0
result[0] = 1 × 24 = 24
```

Final:

``` text
[24, 12, 8, 6]
```

### Complexity

-   Time: `O(n)`
-   Auxiliary space: `O(1)`
-   Output array: `O(n)`

### Important

Do **not** use division.

The prefix/suffix approach naturally handles zero:

``` text
nums = [1, 2, 0, 4]

output = [0, 0, 8, 0]
```

### Interview Explanation

> "For each index, the answer is the product of everything on its left
> multiplied by everything on its right. I first store prefix products
> in the result array, then traverse from right to left while
> maintaining a running suffix product. This gives O(n) time and O(1)
> auxiliary space without division."

------------------------------------------------------------------------

# 7. Longest Consecutive Sequence

## Problem

Find the length of the longest consecutive sequence.

Example:

``` text
nums = [100, 4, 200, 1, 3, 2]

Output = 4

Sequence = [1, 2, 3, 4]
```

Requirement:

``` text
O(n) time
```

------------------------------------------------------------------------

## Approach 1 --- Brute Force

For each number, repeatedly search for the next number.

``` python
class Solution:
    def longestConsecutive(self, nums):
        longest = 0

        for num in nums:
            current = num
            count = 1

            while current + 1 in nums:
                current += 1
                count += 1

            longest = max(longest, count)

        return longest
```

### Problem

For a Python list:

``` python
current + 1 in nums
```

is `O(n)`.

Therefore:

-   Time: `O(n^2)`

This does not satisfy the requirement.

------------------------------------------------------------------------

## Approach 2 --- Sorting

``` python
class Solution:
    def longestConsecutive(self, nums):
        if not nums:
            return 0

        nums.sort()

        longest = 1
        current = 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                current += 1

            elif nums[i] == nums[i - 1]:
                continue

            else:
                current = 1

            longest = max(longest, current)

        return longest
```

### Complexity

-   Sorting: `O(n log n)`
-   Scan: `O(n)`

Overall:

**Time: `O(n log n)`**

This is better but does not satisfy the O(n) requirement.

------------------------------------------------------------------------

## Approach 3 --- HashSet ⭐

Put all numbers in a set.

``` python
num_set = set(nums)
```

A number starts a sequence if:

``` python
num - 1 not in num_set
```

Example:

``` text
1 → 2 → 3 → 4
↑
start
```

Only `1` starts the sequence because `0` doesn't exist.

### Code

``` python
class Solution:
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest = 0

        for num in num_set:

            # num is the beginning of a sequence
            if num - 1 not in num_set:

                current = num
                count = 1

                while current + 1 in num_set:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest
```

### Dry Run

``` text
nums = [100, 4, 200, 1, 3, 2]

set = {1, 2, 3, 4, 100, 200}
```

For `1`:

``` text
0 not in set → start

1 → 2 → 3 → 4

count = 4
```

For `2`:

``` text
1 exists → not a start
```

For `3`:

``` text
2 exists → not a start
```

For `4`:

``` text
3 exists → not a start
```

So we don't repeatedly scan the same sequence.

### Complexity

-   Time: `O(n)` average
-   Space: `O(n)`

### Interview Explanation

> "I use a hash set for O(1) average existence checks. A number is the
> start of a sequence only when `num - 1` is not present. From that
> starting point I keep checking `num + 1`. This prevents starting a new
> traversal from the middle of an existing sequence, giving O(n) average
> time."

------------------------------------------------------------------------

# Quick Revision Table

  ---------------------------------------------------------------------------
  \#             Problem        Brute Force    Better          Optimal
  -------------- -------------- -------------- --------------- --------------
  1              Two Sum        O(n²)          ---             HashMap O(n)

  2              Contains       O(n²)          Sort O(n log n) HashSet O(n)
                 Duplicate                                     

  3              Valid Anagram  Sort O(n log   Counter O(n)    Frequency
                                n)                             Array O(n)

  4              Group Anagrams ---            Sorted key      Frequency key
                                               O(n·k log k)    O(n·k)

  5              Top K Frequent Sort O(n log   Heap O(n log k) Bucket O(n)
                                n)                             

  6              Product Except O(n²)          Prefix/Suffix   O(n), O(1)
                 Self                          O(n)            extra

  7              Longest        O(n²)          Sort O(n log n) HashSet O(n)
                 Consecutive                                   
  ---------------------------------------------------------------------------

------------------------------------------------------------------------

# Most Important Patterns

## 1. HashMap

Use when you need:

``` text
value → index
value → frequency
key → group
```

Examples:

``` text
Two Sum
Valid Anagram
Group Anagrams
Top K Frequent
```

------------------------------------------------------------------------

## 2. HashSet

Use when you need:

``` text
"Does this value exist?"
```

Examples:

``` text
Contains Duplicate
Longest Consecutive Sequence
```

Typical operation:

``` python
if x in my_set:
```

Average:

``` text
O(1)
```

------------------------------------------------------------------------

## 3. Frequency Array

Use when the value range is small and fixed.

For lowercase English letters:

``` python
count = [0] * 26
```

Mapping:

``` python
index = ord(char) - ord('a')
```

Example:

``` text
'a' → 0
'b' → 1
'z' → 25
```

------------------------------------------------------------------------

## 4. Prefix / Suffix

Think:

``` text
LEFT information + RIGHT information
```

Classic example:

``` text
Product of Array Except Self
```

------------------------------------------------------------------------

## 5. Bucket Sort

Think:

``` text
value/frequency → bucket index
```

Classic example:

``` text
Top K Frequent Elements
```

------------------------------------------------------------------------

## 6. Heap

Think:

> "I need only the Top K."

Use a **min heap of size K**.

``` python
if len(heap) > k:
    heapq.heappop(heap)
```

Typical complexity:

``` text
O(n log k)
```

------------------------------------------------------------------------

# Python Syntax Cheat Sheet

## HashMap

``` python
mp = {}

mp[key] = value

if key in mp:
    ...

for key, value in mp.items():
    ...
```

------------------------------------------------------------------------

## HashSet

``` python
seen = set()

seen.add(x)

if x in seen:
    ...

seen.remove(x)
```

------------------------------------------------------------------------

## Counter

``` python
from collections import Counter

freq = Counter(nums)

freq[x]

freq.most_common(k)
```

------------------------------------------------------------------------

## defaultdict

``` python
from collections import defaultdict

groups = defaultdict(list)

groups[key].append(value)
```

------------------------------------------------------------------------

## Heap

``` python
import heapq

heap = []

heapq.heappush(heap, item)

smallest = heapq.heappop(heap)
```

For a Top K problem, commonly:

``` python
heapq.heappush(heap, (frequency, value))

if len(heap) > k:
    heapq.heappop(heap)
```

------------------------------------------------------------------------

## ord()

``` python
ord('a')  # 97
ord('A')  # 65
```

Lowercase mapping:

``` python
ord(char) - ord('a')
```

gives:

``` text
a → 0
b → 1
c → 2
...
z → 25
```

------------------------------------------------------------------------

# SDE-2 Interview Checklist

For each problem, be ready to answer these 5 questions:

### 1. Brute Force?

Explain the simplest correct solution.

### 2. Bottleneck?

Identify what makes brute force slow.

Example:

``` text
Repeated list lookup → O(n)
```

### 3. Data Structure?

Explain why you choose:

``` text
HashMap
HashSet
Heap
Array
```

### 4. Complexity?

Always state:

``` text
Time: O(...)
Space: O(...)
```

### 5. Why does the optimal solution work?

Don't just memorize code.

Explain the **invariant / key observation**.

------------------------------------------------------------------------

# One-Line Memory Tricks

``` text
Two Sum
→ "Find complement" → HashMap

Contains Duplicate
→ "Have I seen this?" → HashSet

Valid Anagram
→ "Same frequency?" → Counter / Frequency Array

Group Anagrams
→ "Same signature?" → Frequency tuple

Top K Frequent
→ "Top K?" → Heap / Bucket

Product Except Self
→ "Left × Right" → Prefix + Suffix

Longest Consecutive
→ "Find sequence start" → HashSet
```

------------------------------------------------------------------------

# Final Interview Priority

If you have limited revision time, memorize these optimal patterns
first:

``` text
1. Two Sum
   HashMap → O(n)

2. Contains Duplicate
   HashSet → O(n)

3. Valid Anagram
   Frequency Array → O(n)

4. Group Anagrams
   Frequency Signature → O(n·k)

5. Top K Frequent
   Bucket Sort → O(n)
   OR Min Heap → O(n log k)

6. Product Except Self
   Prefix + Suffix → O(n), O(1) extra space

7. Longest Consecutive
   HashSet + sequence start → O(n)
```

> **Interview mindset:** Don't start by writing code. First identify the
> pattern, explain the bottleneck, choose the data structure, state
> complexity, and then code.
