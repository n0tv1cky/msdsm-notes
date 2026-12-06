---
course: DSM 207
date: 2026-12-02
start: 7:00pm
session: "1"
faculty: Ranveer Singh
---

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-05)](DSM-207-2_2026-12-05_Bodhisatwa-Mazumdar.md) →
<!-- /nav -->

# DSM-207 Algorithms, Lecture 1 (2026-12-02, Ranveer Singh): Course Introduction and Binary Search

## 1. Overview

This was the first session of DSM-207. The instructor started by placing the course within computer science. Some problems have no algorithm at all; these are called **undecidable** problems. Some problems are easy to state but have no known fast algorithm. These are **NP-hard** problems, and the examples given were zero-sum subset and longest path. Most of the course is about **fast** algorithms. The class then defined **time complexity** as the number of elementary operations an algorithm performs on an input of size $`n`$, and gave a working definition of an **algorithm**. The main technical content was **searching a sorted array**:

- naive linear search,
- linear search with early stopping,
- **binary search**, introduced as the first example of the **divide-and-conquer** paradigm.

Two worked traces were done on an 11-element sorted array. One was a successful search for 36 and the other an unsuccessful search for 25. The worst-case number of comparisons was derived from the recurrence $`P(n) = 1 + P(n/2)`$, which gives $`\Theta(\log n)`$. The instructor stressed that this course is more mathematical than the earlier Data Structures course. Algorithms will come with **proofs of correctness** and complexity derivations.

## 2. Topics covered (in order taught)

### 2.1 What computers can and cannot solve

- **Undecidable problems.** For these problems no algorithm exists, and none *can* exist. The instructor said there are in fact more such problems than solvable ones. This was mentioned for general knowledge only.
- **NP-hard problems.** These *can* be solved by a computer. However, no fast (efficient) algorithm is known. The reason is not that they have many constraints. They are often very simple to state with no constraints at all.
  - **Example 1: zero-sum subset (a variant of Subset Sum).**
    - You are given 100 numbers, which may be positive or negative.
    - Question: does there exist a subset whose elements sum to $`0`$?
    - It is trivial to state, but no known fast algorithm solves it in general.
  - **Example 2: shortest path vs. longest path.**
    - GPS finds a shortest route, e.g. Indore to Delhi through intermediate cities, in a fraction of a second.
    - Finding the **longest (simple) path** between two cities is NP-hard.
    - Even a network of about 50 cities would take an enormous amount of time.
    - A possible use case mentioned was military or other specialised contexts.
- **The course goal:** solve problems correctly *and quickly*. "Time is money."

### 2.2 Time complexity

The class built this definition up through discussion.

- **Elementary operations** are the basic things a computer does, the same things you would do in a copybook:
  - comparison (is $`a > b`$?),
  - addition, subtraction, multiplication,
  - insertion and deletion.
  - Searching reduces to comparisons.
- **Time complexity** of an algorithm is the total number of elementary operations it performs, as a function of the input size $`n`$.
- This is written in order notation, e.g. $`O(n)`$, $`O(\log n)`$, $`O(n^3)`$. It describes how the operation count grows with $`n`$.

### 2.3 Definition of an algorithm

An **algorithm** is a finite **sequence** (not merely a *set*) of instructions. It takes a given input to a desired output **in a finite amount of time**.

- The instructor singled out "finite amount of time" as the crucial part. A procedure that may run forever is not an algorithm.
- Every algorithm studied in the course will be examined through its structure:
  1. initialisation,
  2. the main steps,
  3. **termination**, followed by the output (yes/no or the computed answer).

### 2.4 Searching in a sorted array: running example

**The array used.** It has 11 elements, indices $`0`$ to $`10`$, sorted ascending:

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| value | 4 | 9 | 13 | 18 | 22 | 27 | 31 | 36 | 42 | 47\* | 53 |

\* *Inferred value.* Only 4 to 36 were read aloud. The value 42 at index 8 appears in the trace. The value 53 is mentioned as the last element. Index 9 was never stated, and 47 is a guess. It does not affect any of the traces below.

#### (a) Linear search (naive)

**Problem.** Given an array $`A[0..n-1]`$ and a key $`x`$, report whether $`x`$ is in $`A`$ (and where).

**Idea.** Scan left to right and compare each element with $`x`$. Stop when you find it. If you reach the end, report "not present".

```
LINEAR-SEARCH(A, n, x):
1. for i = 0 to n-1:
2.     if A[i] == x: return i
3. return NOT_FOUND
```

**Example: search for 36.**
- Compare with 4, 9, 13, 18, 22, 27 and 31; none match.
- Then compare with 36, which matches.
- Total: **8 comparisons** (index 7).

**Worst case.** Searching for the last element (53) or an absent large value (e.g. 60) means scanning everything. That is $`n`$ comparisons, so $`O(n)`$.
- The lecture said "10 comparisons" for 53 at one point and "11" at another. With 11 elements, the correct count is **11**.

#### (b) Linear search with early stopping (uses sortedness)

**Idea (suggested by a student).** Because $`A`$ is sorted, once you meet an element **greater than** $`x`$, every later element is also greater. So $`x`$ cannot be present and you can stop.

**Example: is 5 present?**
- Compare with 4; it is less than 5, so continue.
- Compare with 9; it is greater than 5, so stop and report "not present".

**Worst case is still $`O(n)`$.** For example, searching for 60 still compares against every element.

#### (c) Binary search (divide and conquer)

**Divide-and-conquer paradigm.**
1. Break a big problem into smaller sub-problems, e.g. by halving repeatedly.
2. Keep going until each sub-problem's answer is obvious.
3. Combine the sub-answers into the answer to the original problem.

For a problem of size $`n`$, you solve a left half and/or a right half and combine. The instructor noted that divide and conquer does not always help. It is one of **three paradigms** the course will cover, and it is the simplest.

**Problem.** Given a sorted array $`A[0..n-1]`$ and a key $`x`$, find an index $`m`$ with $`A[m] = x`$, or report that $`x`$ is absent.

**Idea.** Keep an interval $`[l, h]`$ that must contain $`x`$ if $`x`$ is present. Probe the middle element.
- If $`A[m] < x`$, then $`x`$ can only be to the right, so discard the left half.
- If $`A[m] > x`$, discard the right half.
- If they are equal, you are done.

Each probe throws away about half of the remaining candidates.

**Pseudocode (iterative).** Here $`l`$ is the low index, $`h`$ the high index and $`m`$ the middle index.

```
BINARY-SEARCH(A, n, x):
1. l = 0;  h = n - 1
2. while l <= h:
3.     m = floor((l + h) / 2)
4.     if A[m] == x:  return m          // found
5.     else if A[m] < x:  l = m + 1     // x can only be in right half; h unchanged
6.     else:              h = m - 1     // x can only be in left half; l unchanged
7. return NOT_FOUND                     // interval became empty
```

ASR fix: the transcript said "we will now search from the middle element" when updating $`l`$. The standard update, consistent with the traces, is $`l = m+1`$, mirroring $`h = m - 1`$.

**Correctness argument (loop invariant).**
- *Invariant:* if $`x`$ occurs in $`A`$, then it occurs in $`A[l..h]`$.
- *Initialisation:* $`[l,h] = [0, n-1]`$ is the whole array, so the invariant holds.
- *Maintenance:*
  - If $`A[m] < x`$, sortedness gives $`A[i] \le A[m] < x`$ for all $`i \le m`$. So $`x`$ can only lie in $`A[m+1..h]`$.
  - If $`A[m] > x`$, the symmetric argument shows $`x`$ can only lie in $`A[l..m-1]`$.
  - If $`A[m] = x`$, we return a correct index.
- *Termination:* each iteration strictly shrinks $`h - l + 1`$, so the loop ends in finitely many steps. This is the "finite time" requirement for an algorithm.
- If the loop exits with $`l > h`$, the interval is empty. By the invariant, $`x`$ is not in $`A`$, so returning NOT_FOUND is correct.

**Worked trace 1: search for $`x = 36`$ (successful, 4 comparisons).**

| probe | $`l`$ | $`h`$ | $`m`$ | $`A[m]`$ | outcome |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 27 | $`27 < 36`$, so go right: $`l = 6`$ |
| 2 | 6 | 10 | 8 | 42 | $`42 > 36`$, so go left: $`h = 7`$ |
| 3 | 6 | 7 | 6 | 31 | $`31 < 36`$, so go right: $`l = 7`$ |
| 4 | 7 | 7 | 7 | 36 | **found** at index 7 |

- After probe 1, the elements 4, 9, 13, 18, 22 and 27 are "thrown in the garbage".
- After probe 2, only two candidates (31 and 36) remain. The midpoint is "not exactly the middle" because of the floor.
- Result: **4 comparisons**, versus 8 for linear search.

**Worked trace 2: search for $`x = 25`$ (unsuccessful, 4 comparisons).** The lecture's index sequence was $`(0,10) \to (0,4) \to (3,4) \to (4,4)`$.

| probe | $`l`$ | $`h`$ | $`m`$ | $`A[m]`$ | outcome |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 27 | $`25 < 27`$, so go left: $`h = 4`$ |
| 2 | 0 | 4 | 2 | 13 | $`25 > 13`$, so go right: $`l = 3`$ |
| 3 | 3 | 4 | 3 | 18 | $`25 > 18`$, so go right: $`l = 4`$ |
| 4 | 4 | 4 | 4 | 22 | $`22 \ne 25`$, so $`l = 5 > h = 4`$: **stop, not present** |

- ASR fix: the transcript said "25 is more than 30" at probe 2. It should read "25 is more than **13**".
- So 4 probes certify that 25 is not among the 11 entries.

**In-class question 1: what are the minimum and maximum numbers of comparisons for this 11-element array?**
- **Minimum is 1.** If $`x = 27`$, the very first middle probe finds it.
- **Maximum is 4**, for *any* key, present or absent.
- Check: $`\lfloor \log_2 11 \rfloor + 1 = 3 + 1 = 4`$.

**In-class question 2: what about searching for 3?**
- The class answered "4, unsuccessful", describing a path 27, then left, then 9, and so on.
- With the floor midpoint used above, the trace is:
  - $`m=5`$ gives 27, so $`h=4`$;
  - $`m=2`$ gives 13, so $`h=1`$;
  - $`m=0`$ gives 4, so $`h=-1`$ and the search stops.
- That is **3 probes, unsuccessful**.
- A ceiling midpoint would probe 27, 13, 9, 4, which is 4 probes. *The discrepancy is probably due to midpoint rounding.* Either way, the search is unsuccessful and needs at most 4 probes.

**Why $`\log n`$ (intuition).** Each probe halves the candidate range. For $`n = 32`$:

```math
32 \to 16 \to 8 \to 4 \to 2 \to 1
```

That is $`5 = \log_2 32`$ halvings to reach one element, and one more constant-time comparison finishes the search.
- The lecture said "in 5 steps we come to 1". The exact worst-case probe count from the formula below is $`\log_2 32 + 1 = 6`$.
- Practical scale: about 1000 linear comparisons become about 10 binary-search comparisons. The instructor called this an "exponential jump".

**Formal derivation (recurrence).** Let $`P(n)`$ be the maximum number of comparisons binary search makes on an input of size $`n`$. Each comparison happens at a midpoint.

```math
P(0) = 0
```

```math
P(n) = 1 + P\left(\left\lfloor n/2 \right\rfloor\right), \quad n \ge 1
```

The $`1`$ is the comparison at the middle element, and $`P(\lfloor n/2 \rfloor)`$ covers the surviving half. Then:

- Base step: $`P(1) = 1 + P(0) = 1`$.
- Assume $`n = 2^k`$ and unroll:

```math
P(2^k) = 1 + P(2^{k-1}) = 2 + P(2^{k-2}) = \cdots = k + P(2^0) = k + P(1) = k + 1
```

- After $`k`$ unrollings the exponent has dropped from $`k`$ to $`0`$, since it falls by 1 each step.
- Since $`k = \log_2 n`$:

```math
P(n) = \log_2 n + 1
```

- For general $`n`$, the worst case is $`\lfloor \log_2 n \rfloor + 1`$. This gives $`4`$ for $`n = 11`$.

**Complexity summary.**

| algorithm | time (worst case) | time (best case) | extra space |
|---|---|---|---|
| Linear search | $`\Theta(n)`$ | $`\Theta(1)`$ | $`O(1)`$ |
| Linear search with early stop (sorted) | $`\Theta(n)`$ | $`\Theta(1)`$ | $`O(1)`$ |
| Binary search (iterative) | $`\Theta(\log n)`$ | $`\Theta(1)`$ | $`O(1)`$ |

- Space for binary search was not discussed in the lecture. The iterative version uses only $`l`$, $`h`$ and $`m`$, hence $`O(1)`$. A recursive version would use $`O(\log n)`$ stack space.
- Requirement: the array must be **sorted**. Ascending or descending both work if the comparisons are flipped accordingly.

## 3. Exam, assignment and course notes

- **No explicit exam topics were announced** in this session.
- **Homework-style instruction (strongly encouraged):**
  - Implement binary search yourself in any language.
  - Make your own sorted array, ascending or descending, and test many keys, both present and absent.
  - "Make your hands dirty." Do not just read the code.
  - Any standard pseudocode online may be used as a reference.
- **Course style:** expect **proofs of correctness** and **complexity derivations via recurrences** for every algorithm. Be ready to derive $`P(n) = \log_2 n + 1`$ by unrolling.
- **Upcoming:**
  - More divide-and-conquer examples (2–3 of them) will follow.
  - **Merge sort will be covered algorithmically.** The class had only seen the names of bubble, selection and merge sort in Data Structures, not the algorithms.
  - The course covers **three algorithmic paradigms** in total. Divide and conquer is the first.
- **Admin:** the class representative is to send the instructor the list of topics already covered in Data Structures. The instructor will share the slides or notes.

### ASR corrections applied

| transcript | corrected to |
|---|---|
| "shortest part / longest part" | shortest **path** / longest **path** |
| "boundary search" | **binary** search |
| "divide-convert / divided in concurs" | **divide and conquer** |
| "psi jn" | input **size $`n`$** |
| "area" | **array** |
| "2 rest of our k" | $`2^k`$ ("2 raised to the power $`k`$") |
| "P and A / p and a" | $`P(n)`$ |
| "mergeshow" | merge sort (the instructor meant binary search here) |
| "indoor" | Indore |

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-05)](DSM-207-2_2026-12-05_Bodhisatwa-Mazumdar.md) →
<!-- /nav -->
