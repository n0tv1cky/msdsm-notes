---
course: DSM 207
date: 2026-12-05
start: 4:00 pm
session: "2"
faculty: Bodhisatwa Mazumdar
---

<!-- nav -->
← [Session 1 (2026-12-02)](DSM-207-1_2026-12-02_Ranveer-Singh.md) · [All lectures](./) · [Session 3 (2026-12-09)](DSM-207-3_2026-12-09_Ranveer-Singh.md) →
<!-- /nav -->

# DSM-207 (Algorithms): Divide and Conquer, Peak Finding and Merge Sort

**Session:** DSM-207-2, 2026-12-05. **Instructor:** Bodhisatwa Mazumdar

---

## 1. Overview

This session continues the **divide-and-conquer** paradigm. The previous class introduced it with binary search. The bulk of the lecture is an extended, discussion-driven treatment of the **peak finding** problem:

- the definition of a peak, including the corner (boundary) case;
- a naive $`O(n)`$ scan;
- several student proposals and why they fail or are not fast enough (finding the maximum with nested loops, sorting first, "walking" left one step at a time);
- the final $`O(\log n)`$ divide-and-conquer algorithm, which checks the middle element and discards the half that cannot be guaranteed to contain a peak.

The instructor stresses why a peak always exists, why the algorithm is correct, and why its cost is $`\log n`$ rather than $`n \log n`$. The class then briefly revisits **merge sort**, mainly to explain where its $`\Theta(n \log n)`$ running time comes from: $`\log n`$ levels, each doing $`n`$ work for merging. That contrast shows why peak finding, which has no combine step, is only logarithmic. The lecture ends with a request that students work through both algorithms themselves. One more divide-and-conquer example is promised for next lecture.

---

## 2. Topics Covered (in order)

### 2.1 Recap: the divide-and-conquer paradigm

The paradigm has three steps:

1. **Divide:** break a big problem into smaller instances of the *same* problem. Only the input size changes.
2. **Conquer:** solve the smaller instances, usually recursively.
3. **Combine:** build the solution of the big problem from the smaller solutions.

The instructor's remarks:
- Divide and conquer does not always work.
- When it does work, it usually makes the algorithm much faster.
- Binary search, from the previous class, is the running example.

---

### 2.2 Peak finding: problem statement

**Input:** an array $`A[1..n]`$ of numbers. The input is **not** sorted and must **not** be modified.

**Definition (peak):** an element $`A[i]`$ is a **peak** if it is greater than or equal to each of its adjacent elements. For an interior index $`1 < i < n`$:

```math
A[i] \ge A[i-1] \quad \text{and} \quad A[i] \ge A[i+1]
```

**Corner (boundary) elements** have only one neighbour:
- $`A[1]`$ is a peak if $`A[1] \ge A[2]`$.
- $`A[n]`$ is a peak if $`A[n] \ge A[n-1]`$.

**Goal:** output **one** peak. We do not want all peaks, the largest peak, or any particular peak. Any element satisfying the definition is a correct answer. The instructor repeatedly emphasised that the question must be read very carefully.

#### Worked example from the board

```math
A = [2,\ 5,\ 1,\ 3,\ 4,\ 6,\ 3,\ 2,\ 1]
```

| Element | Neighbours | Peak? |
|---|---|---|
| $`5`$ | $`2`$ and $`1`$ | Yes, since $`5 \ge 2`$ and $`5 \ge 1`$ |
| $`6`$ | $`4`$ and $`3`$ | Yes, since $`6 \ge 4`$ and $`6 \ge 3`$ |
| First element $`2`$ | $`5`$ only | No, since $`2 < 5`$ |
| Last element $`1`$ | $`2`$ only | No, since $`1 < 2`$ |

The class concluded there are exactly **two peaks**: $`5`$ and $`6`$.

#### Does a peak always exist?

A student suggested that a constant sequence such as $`1,1,1,1`$ has no peak. This is wrong. Because the definition uses $`\ge`$, **every** element of a constant sequence is a peak.

In general, **every non-empty array has at least one peak**. The global maximum is always a peak, since it is $`\ge`$ all its neighbours. The instructor stated this follows "by the simple definition".

---

### 2.3 Naive algorithm: linear scan

**Idea:** check every element against its neighbours and return the first one that qualifies.

```
NaivePeak(A[1..n]):
  for i = 1 to n:
      leftOK  = (i == 1) or (A[i] >= A[i-1])
      rightOK = (i == n) or (A[i] >= A[i+1])
      if leftOK and rightOK:
          return i
```

**Correctness:** the loop tests the definition directly at each index, and a peak always exists, so the loop returns.

**Time:** each check costs $`O(1)`$, and in the worst case all $`n`$ indices are checked, giving $`O(n)`$.

**Worst-case input:** a strictly increasing array $`1, 2, 3, \dots`$ (the plot rises steadily). The only peak is the last element, so every element is inspected.

> Note: the transcript says "1, 2, 3, ... up to 2000" but then "peak is 1000". The intended example is presumably $`1, 2, \dots, 1000`$ with peak $`1000`$ (inferred).

**Space:** $`O(1)`$.

The instructor's challenge was: *can we do better than $`O(n)`$?* To do so, we must avoid looking at all the entries.

---

### 2.4 Student proposals discussed (and why they were rejected)

1. **Find the largest element.** The maximum is indeed a peak.
   - A student proposed two nested loops (`for i = 1..n`, `for j = i+1..n`). That costs $`O(n^2)`$.
   - Even a single-pass maximum costs $`O(n)`$, which is no better than the naive scan.
   - Any method that must look at every element is $`\Omega(n)`$.
2. **Sort, then take the last element.** Rejected for two reasons:
   - Sorting **changes the input**, and we must find a peak in the given array.
   - Comparison sorting cannot beat $`\Theta(n \log n)`$ "no matter who develops the algorithm". That is worse than $`O(n)`$.
3. **Use binary search directly.** Rejected as stated, because binary search requires sorted input. The instructor did note that the *middle-element* intuition points in the right direction.
4. **"Move left one step at a time"** from the middle whenever the left neighbour is bigger. Rejected ("very bad"), because stepping by one element degenerates back to $`O(n)`$.
5. **Hint from the instructor:** the problem can be solved in $`O(\log n)`$ by inspecting only about $`\log n`$ elements, an "exponential jump". When you hear $`\log n`$, think "divide the problem size by 2 each step".

---

### 2.5 Divide-and-conquer peak finding: $`O(\log n)`$

**Idea:** look at the middle element $`A[m]`$ and compare it with its two neighbours. Four situations can occur:

| Case | Situation at mid $`m`$ | Action |
|---|---|---|
| **1** | $`A[m] \ge A[m-1]`$ and $`A[m] \ge A[m+1]`$ | $`A[m]`$ is a peak. **Stop** ("pack up the bag and go home"). |
| **2** | $`A[m+1] > A[m]`$ (right neighbour is bigger) | A peak definitely exists in the **right half**. Discard the left half and recurse on $`A[m+1..n]`$. |
| **3** | $`A[m-1] > A[m]`$ and $`A[m] \ge A[m+1]`$ (left bigger, right smaller) | A peak definitely exists in the **left half**. Discard the right half and recurse on $`A[1..m-1]`$. |
| **4** | Both neighbours bigger (a "valley" at $`m`$) | Pick **either** side arbitrarily. Both halves are guaranteed to contain a peak. |

If neither case 2 nor case 3 (nor case 4) applies, then case 1 holds and we are done.

**Board diagram, described in words:** the numbers $`x_1, x_2, \dots, x_{10}`$ are plotted as points joined by line segments, forming a jagged curve.
- In case 2, the curve rises from mid toward the right.
- In case 3, it rises from mid toward the left.
- The half of the curve on the "downhill" side is crossed out and ignored, even though it may contain peaks.

#### Pseudocode (recursive, three-case form from the lecture)

```
PeakFind(A, lo, hi):              // find a peak of A within A[lo..hi]
  m = floor((lo + hi) / 2)
  if (m == lo or A[m] >= A[m-1]) and (m == hi or A[m] >= A[m+1]):
      return m                    // Case 1: peak found
  else if m < hi and A[m+1] > A[m]:
      return PeakFind(A, m+1, hi) // Case 2 (and Case 4): go right
  else:
      return PeakFind(A, lo, m-1) // Case 3: go left
```

#### Iterative version (presented by a student and discussed in class)

```
PeakFindIter(A[0..n-1]):
  low = 0; high = n - 1
  while low < high:
      mid = floor((low + high) / 2)
      if A[mid] < A[mid+1]:
          low = mid + 1           // right neighbour bigger: peak exists on the right
      else:
          high = mid              // A[mid] >= A[mid+1]: peak exists in [low..mid]
  return low                      // low == high: this index is a peak
```

The instructor accepted that this code works. However, he insisted the class must be able to explain *why* it returns a peak when `low == high`, and *why* it runs in $`\log n`$ time. Both points are explained below.

#### Correctness argument

**Key claim (case 2):** if $`A[m+1] > A[m]`$, then the right part $`A[m+1..n]`$ contains a peak of the original array.

*Reason:* start at $`m+1`$ and keep walking right as long as the next element is strictly larger.
- If you stop at some index $`j`$, then $`A[j] \ge A[j+1]`$. Also $`A[j] > A[j-1]`$, because you either walked uphill to reach $`j`$ or $`j = m+1`$ with $`A[m+1] > A[m]`$. So $`A[j]`$ is a peak.
- If you never stop, you reach $`A[n]`$, which is larger than $`A[n-1]`$. A corner element that is $`\ge`$ its only neighbour is a peak.

Either way, a peak lies in the right half. Case 3 is symmetric.

**Subtlety: why the peak found in a half is a peak of the whole array.** Consider the boundary element $`A[m+1]`$ of the right subarray. Inside the subarray it is a "corner". In the full array it also has the left neighbour $`A[m]`$, but we already know $`A[m+1] > A[m]`$. So if the recursion reports it, it really is a peak of the whole array.

**Loop invariant (iterative version):**
- The range $`[low, high]`$ always contains a peak of the original array.
- If $`low > 0`$, then $`A[low] > A[low-1]`$.
- If $`high < n-1`$, then $`A[high] \ge A[high+1]`$.

When $`low = high`$, the single remaining element is $`\ge`$ both its outside neighbours, so it is a peak.

**Answering a student's doubt:** "What if going left misses a bigger peak on the right?" This does not matter. We need *a* peak, not the largest or a specific one. Every element satisfying the definition is a correct answer.

**Another clarification:** in case 2, $`A[m+1]`$ is not automatically the answer. If $`A[m+2] > A[m+1]`$, then $`A[m+1]`$ is not a peak. That is why we recurse on the half rather than returning the neighbour.

#### Time complexity

Each step does $`O(1)`$ comparisons and then recurses on at most half the elements. There is no combine step and no backtracking:

```math
T(n) = T\!\left(\frac{n}{2}\right) + \Theta(1)
```

Unrolling gives $`T(n) = \Theta(1) \cdot \log_2 n + T(1)`$, so

```math
T(n) = \Theta(\log n)
```

After $`k`$ steps the remaining size is $`n / 2^{k}`$. This reaches $`1`$ when $`k = \log_2 n`$, so at most $`\log_2 n`$ middle elements are inspected. The worst case is $`O(\log n)`$, and you can stop earlier if case 1 occurs.

**Space:**
- The iterative version uses $`O(1)`$ extra space.
- The recursive version uses $`O(\log n)`$ stack space, or $`O(1)`$ with tail-call elimination.

**Why not $`n \log n`$ like merge sort?** The instructor asked this, and a student answered that sorting must combine the halves again, which takes another $`n`$ iterations. Merge sort also halves the problem, but it must solve **both** halves and **merge** them, which costs $`n`$ per level. Peak finding throws one half away entirely and does constant work per level.

#### Trace on the lecture example (my own trace, not done live in class)

$`A = [2, 5, 1, 3, 4, 6, 3, 2, 1]`$, using 1-indexed positions $`1..9`$ and the three-case version.

1. $`lo = 1`$, $`hi = 9`$, so $`m = 5`$ and $`A[5] = 4`$. Its neighbours are $`A[4] = 3`$ and $`A[6] = 6`$. Since $`6 > 4`$, this is **case 2**: discard $`[1..5]`$ and recurse on $`[6..9] = [6, 3, 2, 1]`$.
2. $`lo = 6`$, $`hi = 9`$, so $`m = 7`$ and $`A[7] = 3`$. Its neighbours are $`A[6] = 6`$ and $`A[8] = 2`$. The left neighbour is bigger and the right is smaller, so this is **case 3**: recurse on $`[6..6]`$.
3. $`lo = hi = 6`$, so $`m = 6`$ and $`A[6] = 6`$. In the full array its neighbours are $`4`$ and $`3`$, so it is a peak (**case 1**). Return index $`6`$, value $`6`$.

Only 3 elements were examined as midpoints, versus up to 9 for the linear scan.

---

### 2.6 Merge sort (brief revisit)

**Problem:** sort an array of $`n`$ numbers, for example in ascending order.

**Idea (philosophy):** suppose we somehow already have the two halves sorted:

```math
x_1 \le x_2 \le \dots \le x_{n/2} \qquad \text{and} \qquad y_1 \le y_2 \le \dots \le y_{n/2}
```

Producing one sorted list of all $`n`$ elements from these is then easy and costs only $`O(n)`$. Merge sort recursively splits the array into halves, then into quarters, and so on down to single elements, which are trivially sorted. It then merges back up.

**Merge step (the "two stacks" analogy):** you have two sorted stacks of items. Look at the two top items, take the smaller one, and place it on the output pile. Repeat until both stacks are empty.

Example narrated in class:
- Compare $`x_1`$ with $`y_1`$. Suppose $`y_1`$ is smaller: output $`y_1`$ and cross it off.
- Compare $`x_1`$ with $`y_2`$. Suppose $`y_2`$ is smaller: output it.
- Compare $`x_1`$ with $`y_3`$. Suppose $`x_1`$ is smaller: output it, and continue the same way.

Every comparison outputs one element, so merging $`n`$ total elements takes $`O(n)`$.

```
MergeSort(A, lo, hi):
  if lo >= hi: return
  m = floor((lo + hi) / 2)
  MergeSort(A, lo, m)
  MergeSort(A, m+1, hi)
  Merge(A, lo, m, hi)

Merge(A, lo, m, hi):        // A[lo..m] and A[m+1..hi] are sorted
  i = lo; j = m+1; B = empty list
  while i <= m and j <= hi:
      if A[i] <= A[j]: append A[i] to B; i = i + 1
      else:            append A[j] to B; j = j + 1
  append remaining A[i..m] and A[j..hi] to B
  copy B back into A[lo..hi]
```

**Correctness:**
- By induction, the two recursive calls return sorted halves.
- Merge always outputs the smallest remaining element, which is at the front of one of the two sorted halves. So the output is sorted.

**Time complexity derivation:**

```math
T(n) = 2\,T\!\left(\frac{n}{2}\right) + \Theta(n)
```

Recursion-tree view, as described on the board:
- The levels of splitting are $`n \to n/2, n/2 \to n/4, \dots \to 1`$, giving $`\log_2 n`$ levels.
- At every level the merges together touch all $`n`$ elements, so each level costs $`n`$ operations.
- Total cost is $`n`$ per level times $`\log n`$ levels:

```math
T(n) = \Theta(n \log n)
```

**Space:** $`O(n)`$ auxiliary space for the merge buffer, plus $`O(\log n)`$ recursion stack.

**Related fact stated in class:** no comparison-based sorting algorithm can do better than $`\Theta(n \log n)`$. This was used earlier to rule out "sort then pick" for peak finding.

---

### 2.7 Summary comparison

| Algorithm | Recurrence | Subproblems kept | Combine cost | Running time |
|---|---|---|---|---|
| Binary search (sorted input) | $`T(n) = T(n/2) + \Theta(1)`$ | 1 | none | $`\Theta(\log n)`$ |
| Peak finding | $`T(n) = T(n/2) + \Theta(1)`$ | 1 | none | $`\Theta(\log n)`$ |
| Merge sort | $`T(n) = 2T(n/2) + \Theta(n)`$ | 2 | $`\Theta(n)`$ merge | $`\Theta(n \log n)`$ |

---

## 3. Emphasised Points / Things to Do

No exam date or assignment was explicitly announced. The instructor stressed the following:

- **Understand the question and definitions precisely.** Several wrong ideas came from misreading "find *a* peak" as "find the max" or "find a particular peak". Also note that $`\ge`$ means equal neighbours still count.
- **Be able to explain why the peak algorithm is correct**, not just reproduce code. In particular: why a peak must exist on the side of the larger neighbour, and why `low == high` gives a peak.
- **Be able to explain the complexity difference.** Peak finding is $`\Theta(\log n)`$ because it discards half and has no combine step. Merge sort is $`\Theta(n \log n)`$ because it has $`\log n`$ levels of $`\Theta(n)`$ merging.
- **Homework (informal):** "play with" binary search, peak finding and merge sort. Write your own pseudocode, since many valid versions exist. The instructor said the algorithm is the plain-language understanding, and the rest is just programming.
- **Next lecture:** one more divide-and-conquer example.

---

*ASR corrections applied: "band research" → binary search; "happy"/"peek" → peak; "mudsword"/"merge short" → merge sort; "log-in"/"log in" → $`\log n`$; "chatgivity" → ChatGPT; "made" → mid.*

<!-- nav -->
← [Session 1 (2026-12-02)](DSM-207-1_2026-12-02_Ranveer-Singh.md) · [All lectures](./) · [Session 3 (2026-12-09)](DSM-207-3_2026-12-09_Ranveer-Singh.md) →
<!-- /nav -->
