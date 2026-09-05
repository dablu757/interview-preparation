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

A compact revision guide for the **7 problems** in this folder.

------------------------------------------------------------------------

## 📌 Pattern Recognition

  If you see...                  Think...
  ------------------------------ -----------------------------------
  Find a complement              **HashMap**
  Have I seen this before?       **HashSet**
  Count occurrences              **HashMap / Counter**
  Same characters/frequency      **Frequency Array / Counter**
  Group anagrams                 **Frequency Signature + HashMap**
  Top K elements                 **Heap / Bucket Sort**
  Product except current         **Prefix + Suffix**
  Longest consecutive sequence   **HashSet + Sequence Start**

------------------------------------------------------------------------

# 1. Two Sum

**Pattern:** `HashMap`

### Approaches

-   **Brute Force:** Check every pair → `O(n²)`
-   **Optimal:** Store `number → index` and look for `target - number` →
    `O(n)`

### Key Insight ⭐

For every number:

``` text
complement = target - number
```

If the complement already exists in the HashMap, we found the answer.

### Complexity

-   **Time:** `O(n)`
-   **Space:** `O(n)`

### Interview Phrase

> "I'll use a HashMap to store previously seen numbers and their
> indices. For each number, I check whether its complement has already
> been seen."

------------------------------------------------------------------------

# 2. Contains Duplicate

**Pattern:** `HashSet`

### Approaches

-   **Brute Force:** Compare every pair → `O(n²)`
-   **Sorting:** Sort and check adjacent values → `O(n log n)`
-   **Optimal:** Use a HashSet → `O(n)`

### Key Insight ⭐

If a number is already in the set, we found a duplicate.

``` text
num already exists?
        ↓
      YES
        ↓
    duplicate
```

### Complexity

-   **Time:** `O(n)` average
-   **Space:** `O(n)`

### Interview Phrase

> "I only need to know whether a value has appeared before, so a HashSet
> gives me O(1) average lookup."

------------------------------------------------------------------------

# 3. Valid Anagram

**Pattern:** `Frequency Counting`

### Approaches

-   **Sorting:** Sort both strings → `O(n log n)`
-   **Counter:** Count characters → `O(n)`
-   **Frequency Array:** Use an array of size 26 for lowercase English
    letters → `O(n)`

### Key Insight ⭐

Two strings are anagrams if they have exactly the same character
frequencies.

``` text
"anagram"
   ↓
same frequency
   ↓
"nagaram"
```

For lowercase letters:

``` text
index = ord(char) - ord('a')
```

Mapping:

``` text
a → 0
b → 1
c → 2
...
z → 25
```

### Complexity

With a 26-character frequency array:

-   **Time:** `O(n)`
-   **Space:** `O(1)`

### Interview Phrase

> "Since there are only 26 lowercase letters, I can use a fixed-size
> frequency array instead of a HashMap."

------------------------------------------------------------------------

# 4. Group Anagrams

**Pattern:** `Frequency Signature + HashMap`

### Approaches

-   **Sorted String Key:** Sort every word → `O(n × k log k)`
-   **Frequency Signature:** Count characters → `O(n × k)`

Where:

-   `n` = number of strings
-   `k` = average string length

### Key Insight ⭐

Anagrams have the same frequency signature.

Example:

``` text
eat → [1,0,0,...,1,...,1]
tea → [1,0,0,...,1,...,1]
ate → [1,0,0,...,1,...,1]
```

Therefore, use the frequency signature as the HashMap key.

### Complexity

-   **Time:** `O(n × k)`
-   **Space:** `O(n × k)`

### Interview Phrase

> "Instead of sorting every string, I create a frequency signature and
> use it as the HashMap key. All anagrams will have the same signature."

------------------------------------------------------------------------

# 5. Top K Frequent Elements

**Pattern:** `Frequency + Heap / Bucket Sort`

### Approaches

-   **Sort by frequency:** `O(n log n)`
-   **Min Heap of size K:** `O(n log k)`
-   **Bucket Sort:** `O(n)` ⭐

### Key Insight ⭐

First count frequencies.

Then:

``` text
bucket[frequency] = elements with that frequency
```

Because maximum frequency is `n`, we can create `n + 1` buckets.

Traverse from the highest frequency to the lowest until we collect `k`
elements.

### Complexity

**Bucket Sort:**

-   **Time:** `O(n)`
-   **Space:** `O(n)`

### When to use Heap?

If the problem asks for:

``` text
Top K
Smallest K
Largest K
```

a **heap** is often a good choice.

### Interview Phrase

> "I can maintain a min heap of size K for O(n log k). Since frequency
> is bounded by n, I can further optimize this problem using bucket sort
> to O(n)."

------------------------------------------------------------------------

# 6. Product of Array Except Self

**Pattern:** `Prefix + Suffix`

### Approaches

-   **Brute Force:** For every index, multiply everything else → `O(n²)`
-   **Prefix + Suffix Arrays:** `O(n)` time, `O(n)` space
-   **Prefix + Suffix using result array:** `O(n)` time, `O(1)` extra
    space ⭐

### Key Insight ⭐

For every index:

``` text
answer[i]
    =
product of LEFT elements
    ×
product of RIGHT elements
```

First pass:

``` text
Store prefix products in result
```

Second pass:

``` text
Maintain a running suffix product
and multiply it into result
```

### Important

Do **not** use division.

The prefix/suffix approach also handles zero correctly.

Example:

``` text
[1, 2, 0, 4]

→ [0, 0, 8, 0]
```

### Complexity

-   **Time:** `O(n)`
-   **Extra Space:** `O(1)`
-   **Output:** `O(n)`

### Interview Phrase

> "I calculate the product of everything to the left and everything to
> the right. I store the prefix product in the result array and maintain
> the suffix product with one variable."

------------------------------------------------------------------------

# 7. Longest Consecutive Sequence

**Pattern:** `HashSet`

### Approaches

-   **Brute Force:** Repeatedly search for the next number → `O(n²)`
-   **Sorting:** Sort and scan → `O(n log n)`
-   **HashSet:** Find sequence starts and expand → `O(n)` average ⭐

### Key Insight ⭐

A number is the **start of a sequence** only if:

``` text
num - 1 does NOT exist
```

Then expand forward:

``` text
num
 ↓
num + 1
 ↓
num + 2
 ↓
...
```

Example:

``` text
[100, 4, 200, 1, 3, 2]

Set = {1, 2, 3, 4, 100, 200}

1 → start because 0 doesn't exist

1 → 2 → 3 → 4

Length = 4
```

We don't start from `2`, `3`, or `4` because their predecessors already
exist.

### Complexity

-   **Time:** `O(n)` average
-   **Space:** `O(n)`

### Interview Phrase

> "I'll use a HashSet for O(1) average lookup. I only start traversing
> when `num - 1` is absent, ensuring that each consecutive sequence is
> processed only once."

------------------------------------------------------------------------

# ⚡ Complexity Summary

  ------------------------------------------------------------------------------
  Problem       Pattern                   Brute           Better         Optimal
  ------------- --------------- --------------- ---------------- ---------------
  Two Sum       HashMap                 `O(n²)`              ---      **`O(n)`**

  Contains      HashSet                 `O(n²)`     `O(n log n)`      **`O(n)`**
  Duplicate                                                      

  Valid Anagram Frequency          `O(n log n)`   Counter `O(n)`      **`O(n)`**

  Group         Frequency                   ---   `O(n×k log k)`    **`O(n×k)`**
  Anagrams      Signature                                        

  Top K         Heap / Bucket      `O(n log n)`     `O(n log k)`      **`O(n)`**
  Frequent                                                       

  Product       Prefix/Suffix           `O(n²)`           `O(n)`      **`O(n)`**
  Except Self                                                    

  Longest       HashSet                 `O(n²)`     `O(n log n)`      **`O(n)`**
  Consecutive                                                    
  ------------------------------------------------------------------------------

------------------------------------------------------------------------

# 🧠 SDE-2 Interview Framework

For every problem, explain in this order:

``` text
1. Brute Force
       ↓
2. What is the bottleneck?
       ↓
3. What data structure/pattern removes it?
       ↓
4. Optimal approach
       ↓
5. Time & Space Complexity
```

### Example

Instead of immediately saying:

> "I'll use a HashSet."

Say:

> "The brute-force approach repeatedly searches the array, which costs
> O(n²). The bottleneck is the lookup operation. If I use a HashSet,
> membership checks become O(1) average, allowing me to solve it in
> O(n)."

------------------------------------------------------------------------

# ⭐ Final Memory Tricks

``` text
Two Sum
→ Find complement
→ HashMap

Contains Duplicate
→ Seen before?
→ HashSet

Valid Anagram
→ Same frequency?
→ Frequency Array / Counter

Group Anagrams
→ Same signature?
→ Frequency + HashMap

Top K Frequent
→ Top K?
→ Heap / Bucket

Product Except Self
→ Left × Right
→ Prefix + Suffix

Longest Consecutive
→ Find sequence START
→ HashSet
```

------------------------------------------------------------------------

# 🎯 Revision Strategy

Before an interview, focus on remembering the **pattern and key
insight**, not the complete code.

For each problem, make sure you can answer:

-   What is the brute-force solution?
-   Why is it slow?
-   What data structure improves it?
-   Why does the optimal approach work?
-   What is the time complexity?
-   What is the space complexity?
-   Can I explain it in 30--60 seconds?

**README = Pattern + Reasoning + Complexity**

**`.py` files = Code + Practice**
