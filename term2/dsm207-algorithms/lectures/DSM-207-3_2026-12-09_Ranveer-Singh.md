---
course: DSM 207
date: 2026-12-09
start: 7:00pm
session: "3"
faculty: Ranveer Singh
---

<!-- nav -->
← [Session 2 (2026-12-05)](DSM-207-2_2026-12-05_Bodhisatwa-Mazumdar.md) · [All lectures](./) · [Session 4 (2026-12-14)](DSM-207-4_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->

# DSM-207 Algorithms: Session Notes

**Session:** DSM-207-3, 2026-12-09
**Instructor:** Ranveer Singh
**Topic:** Divide and Conquer (continued), Counting Inversions

> **About these notes:** They come from a noisy ASR transcript. ASR errors have been corrected. For example, "mud sort" / "mod sort" / "merge short" is **merge sort**, "subarages" / "summaries" is **subarrays**, and "salary" is **array**. Parts of the lecture were in another language and did not transcribe, and there was a short audio dropout. Anything I reconstructed or inferred is marked **[inferred]**.

---

## 1. Overview

The session opened with a recap of the divide-and-conquer examples from the previous two lectures: binary search on a sorted array, finding a (single) peak, and merge sort. It then introduced a new problem, **counting the number of inversions** in an array. An inversion is a pair of positions $`i < j`$ with $`A[i] > A[j]`$.

The instructor first had the class define inversions precisely, stressing that the two elements do **not** have to be adjacent. Next came the brute-force algorithm, which checks every element against everything to its right and runs in $`O(n^2)`$.

The key building block followed. Given two **sorted** arrays, all inversions *between* them can be counted in linear time during the standard merge step. When the front of the left array is larger than the front of the right array, the right element forms an inversion with *every* element still remaining on the left.

Plugging this "merge-and-count" step into merge sort gives a full divide-and-conquer algorithm that counts inversions in $`O(n \log n)`$. It was traced on the array $`[7, 3, 5, 1, 6, 2, 8, 4]`$, which has **14** inversions. The session ended with an explanation of why the running time is $`n \log n`$ (a product) and not $`n + \log n`$, and a strong request to revise merge sort.

---

## 2. Topics Covered (in order)

### 2.1 Recap of Divide and Conquer (previous lectures)

**Binary search in a sorted array**
- *Problem:* find a given number in a large sorted array.
- *Naive approach:* scan every entry, $`O(n)`$.
- *Divide and conquer:* compare with the middle element, then keep only the left or the right half. Each step halves the search space, so it takes $`O(\log n)`$ steps.

**Peak finding**
- *Problem:* find **one** peak (any peak, not all peaks). A peak is an entry that is not smaller than its adjacent entries.
- *Naive approach:* check every entry against its neighbours, $`O(n)`$ in the worst case.
- *Divide and conquer:* look at the middle element and move toward a larger neighbour. This takes $`O(\log n)`$ steps.

**Merge sort**
- *Problem:* sort numbers given in arbitrary order.
- Insertion sort and selection sort effectively compare all pairs. There are about $`n^2`$ pairs, so they take $`O(n^2)`$.
- Merge sort takes $`O(n \log n)`$.
- **Correction made in class:** the answer is $`n \log n`$, **not** $`n + \log n`$. The instructor stressed that these are very different quantities.

---

### 2.2 Definition: Inversion (Inversion Pair)

**Definition.** Let $`A[0..n-1]`$ be an array. A pair of indices $`(i, j)`$ is an **inversion** (inversion pair) if

```math
i < j \quad \text{and} \quad A[i] > A[j].
```

- Intuition: in sorted (increasing) order, smaller elements come first. An inversion is a pair whose relative order is "mismatched".
- **Important clarification:** the two positions do **not** need to be adjacent. Nothing in the definition requires $`j = i + 1`$.
  - For example, $`(7, 5)`$ at indices $`0`$ and $`2`$ is an inversion.
  - A student raised exactly this question, and the instructor pointed back to the definition.

**Running example** (indices $`0`$ to $`7`$, $`n = 8`$):

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| value | 7 | 3 | 5 | 1 | 6 | 2 | 8 | 4 |

Examples identified in class:
- **Inversions:** $`(7,3)`$, $`(5,1)`$, $`(6,2)`$, $`(8,4)`$, and the non-adjacent pair $`(7,5)`$.
- **Not an inversion:** $`(3,5)`$, because 3 comes before 5 and $`3 < 5`$.

**Problem statement.** Given an array of $`n`$ numbers, compute the **total number** of inversions.

> The instructor emphasised that the task is to **count** inversions, not to sort the array. Sorting is only used as a tool, because it makes the counting fast.

---

### 2.3 Algorithm 1: Brute Force

**Idea.** For each element, count how many elements to its right are smaller than it. Then add up the counts.

```
BRUTE-FORCE-INVERSIONS(A[0..n-1]):
1. count ← 0
2. for i ← 0 to n-2:
3.     for j ← i+1 to n-1:
4.         if A[i] > A[j]:
5.             count ← count + 1
6. return count
```

**Correctness.** Every pair $`(i, j)`$ with $`i < j`$ is examined exactly once. It is counted if and only if $`A[i] > A[j]`$, which is exactly the definition.

**Example (as done in class, element 7).** To the right of 7 are $`3, 5, 1, 6, 2, 8, 4`$. All except 8 are smaller, so 7 contributes **6** inversions. Counting it took $`n - 1 = 7`$ comparisons.

Full per-element breakdown **[computed for verification]**:

| element | smaller elements to its right | count |
|---|---|---|
| 7 | 3, 5, 1, 6, 2, 4 | 6 |
| 3 | 1, 2 | 2 |
| 5 | 1, 2, 4 | 3 |
| 1 | — | 0 |
| 6 | 2, 4 | 2 |
| 2 | — | 0 |
| 8 | 4 | 1 |
| 4 | — | 0 |
| **Total** | | **14** |

**Time complexity.**
- The element at position $`i`$ is compared with $`n - 1 - i`$ elements.
- Total comparisons:

```math
(n-1) + (n-2) + \cdots + 1 + 0 = \sum_{k=1}^{n-1} k = \frac{n(n-1)}{2} = \Theta(n^2).
```

- In class, students first answered "$`n`$" and "$`n-1`$". The instructor pointed out that $`n - 1`$ comparisons are needed **for the element 7 alone**.

**Space complexity.** $`O(1)`$ extra.

**Goal set by the instructor:** find something faster than $`n^2`$, without comparing everyone with everyone.

---

### 2.4 Key Subproblem: Counting Inversions Between Two Sorted Arrays

**Setting.** Two arrays, each sorted in increasing order:

```math
L = (a_1, a_2, \dots, a_k), \qquad R = (b_1, b_2, \dots, b_l).
```

**Observations.**
- Inside $`L`$ there are **0** inversions, because $`L`$ is sorted. The same holds for $`R`$.
- If we concatenate them as $`L`$ followed by $`R`$, there can be many inversions. These are pairs $`(a_i, b_j)`$ with $`a_i > b_j`$.
- The instructor claimed these can be counted in **linear time**, $`O(k + l)`$.

**A first student idea (correct, but not linear).** Compare each element of $`L`$ with every element of $`R`$. On the example below this gives $`0 + 1 + 2 + 3 = 6`$. However, it costs $`k \cdot l`$ comparisons, which is quadratic.

**The linear idea: piggy-back on the merge step of merge sort.**
- Always look at the **frontiers** (the current front elements) of $`L`$ and $`R`$.
- **If $`\text{front}(L) \le \text{front}(R)`$:** this is not an inversion. Move $`\text{front}(L)`$ to the output.
- **If $`\text{front}(L) > \text{front}(R)`$:** this is an inversion.
  - Because $`L`$ is sorted, **every remaining element of $`L`$** is $`\ge \text{front}(L) > \text{front}(R)`$.
  - So $`\text{front}(R)`$ forms an inversion with *all* remaining elements of $`L`$.
  - Add (number of remaining elements in $`L`$) to the count, then move $`\text{front}(R)`$ to the output.
- When one array becomes empty, copy the rest of the other array. No more inversions are counted at this point.

```
MERGE-AND-COUNT(L[0..p-1], R[0..q-1]):      // L and R each sorted
1.  i ← 0, j ← 0, count ← 0, M ← empty list
2.  while i < p and j < q:
3.      if L[i] ≤ R[j]:
4.          append L[i] to M;  i ← i + 1
5.      else:                               // L[i] > R[j]: inversion
6.          count ← count + (p − i)         // R[j] is smaller than ALL of L[i..p-1]
7.          append R[j] to M;  j ← j + 1
8.  append remaining L[i..p-1] (or R[j..q-1]) to M
9.  return (count, M)
```

> **Note on the formula in line 6:** in class a student described the amount added as "$`n`$ minus $`i`$", and the instructor corrected it ("mid minus $`i`$, not $`n`$ minus $`i`$"). The exact expression depends on indexing **[inferred]**:
> - With the left half stored separately as $`L[0..p-1]`$, the amount is $`p - i`$.
> - With $`L`$ stored as $`A[lo..mid]`$ inside the original array (inclusive), the amount is $`mid - i + 1`$.
> - With the left half stored as $`A[lo..mid-1]`$, the amount is $`mid - i`$.
>
> In every case it means "the number of elements still remaining in the left subarray".

**Worked example (traced in class).** $`L = (1, 3, 5, 7)`$, $`R = (2, 4, 6, 8)`$.

| step | front of $`L`$ | front of $`R`$ | inversion? | added | output so far |
|---|---|---|---|---|---|
| 1 | 1 | 2 | no ($`1 < 2`$) | 0 | 1 |
| 2 | 3 | 2 | **yes** ($`3 > 2`$); 3, 5, 7 all remain, so $`(3,2), (5,2), (7,2)`$ | **3** | 1, 2 |
| 3 | 3 | 4 | no | 0 | 1, 2, 3 |
| 4 | 5 | 4 | **yes**; 5, 7 remain, so $`(5,4), (7,4)`$ | **2** | 1, 2, 3, 4 |
| 5 | 5 | 6 | no | 0 | 1, 2, 3, 4, 5 |
| 6 | 7 | 6 | **yes**; only 7 remains, so $`(7,6)`$ | **1** | 1, …, 6 |
| 7 | 7 | 8 | no | 0 | 1, …, 7 |
| 8 | (empty) | 8 | copy the rest | 0 | 1, …, 8 |

Cross inversions: $`3 + 2 + 1 = \mathbf{6}`$.

**Why it is linear.** Every comparison moves one element to the output. The total work is therefore $`O(k + l)`$, the same as the ordinary merge. The only extra work is one addition per step.

**Correctness of the counting rule.**
- When $`R[j]`$ is output because $`L[i] > R[j]`$, the remaining elements $`L[i], \dots, L[p-1]`$ are all $`> R[j]`$, since $`L`$ is sorted. So we add exactly that many inversions involving $`R[j]`$.
- Elements of $`L`$ that were already output satisfied $`L[i'] \le`$ (the right frontier at that time) $`\le R[j]`$, so they are **not** inversions with $`R[j]`$.
- Hence each cross inversion $`(a, b)`$ is counted exactly once, at the moment $`b`$ leaves $`R`$.
- **Ties:** with "$`\le`$", equal elements are taken from the left first. This is correct, because equal values are not inversions (the definition requires strict $`>`$) **[standard detail, not discussed in class]**.

---

### 2.5 Algorithm 2: Divide-and-Conquer Inversion Counting (Sort-and-Count)

**Idea.** Every inversion $`(i, j)`$ in $`A`$ falls into exactly one of three cases:
1. **Left inversion:** both $`i, j`$ are in the left half.
2. **Right inversion:** both $`i, j`$ are in the right half.
3. **Split (cross) inversion:** $`i`$ is in the left half and $`j`$ is in the right half.

The algorithm proceeds as follows:
- Count cases 1 and 2 recursively. Each recursive call also returns its half **sorted**.
- Count case 3 with MERGE-AND-COUNT, which needs both halves sorted.
- The result is merge sort that also counts inversions "on the fly".

```
SORT-AND-COUNT(A[lo..hi]):
1.  if hi − lo + 1 ≤ 1:
2.      return (0, A[lo..hi])                    // 0 or 1 element: no inversions
3.  mid ← ⌊(lo + hi) / 2⌋
4.  (cL, L) ← SORT-AND-COUNT(A[lo..mid])         // left inversions, sorted left half
5.  (cR, R) ← SORT-AND-COUNT(A[mid+1..hi])       // right inversions, sorted right half
6.  (cS, M) ← MERGE-AND-COUNT(L, R)              // split inversions, merged array
7.  return (cL + cR + cS, M)
```

**Correctness argument.**
- The three cases partition all inversions, so every inversion is counted exactly once.
- Cases 1 and 2 are correct by induction on $`n`$.
- **Sorting a half does not change the number of split inversions.** A split inversion depends only on *which half* each element lies in. Every left-half element still precedes every right-half element after the halves are sorted internally.
- So counting split inversions between the *sorted* halves gives the same number as between the original halves. MERGE-AND-COUNT counts this correctly (Section 2.4).
- The base case of one element has 0 inversions.

**Worked example (traced in class).** $`A = [7, 3, 5, 1, 6, 2, 8, 4]`$.

Recursion tree, described in words:
- **Root:** $`[7,3,5,1,6,2,8,4]`$.
- **Level 1:** $`[7,3,5,1]`$ and $`[6,2,8,4]`$.
- **Level 2:** $`[7,3]`$, $`[5,1]`$, $`[6,2]`$, $`[8,4]`$.
- **Leaves (level 3):** the eight single elements.

Results are merged back upward:

*Merging single elements into pairs (bottom level):*

| merge | sorted result | inversions |
|---|---|---|
| $`[7] + [3]`$ | $`[3, 7]`$ | 1 |
| $`[5] + [1]`$ | $`[1, 5]`$ | 1 |
| $`[6] + [2]`$ | $`[2, 6]`$ | 1 |
| $`[8] + [4]`$ | $`[4, 8]`$ | 1 |

Subtotal: **4**.

*Merging pairs into blocks of four:*
- $`[3, 7] + [1, 5]`$: count **3**.
  - Fronts 3 vs 1: $`3 > 1`$, and both 3 and 7 remain, so add 2. These are $`(3,1)`$ and $`(7,1)`$.
  - Fronts 3 vs 5: no inversion. Output 3.
  - Fronts 7 vs 5: $`7 > 5`$, add 1. This is $`(7,5)`$.
  - Result: $`[1, 3, 5, 7]`$.
- $`[2, 6] + [4, 8]`$: count **1**.
  - Fronts 2 vs 4: no inversion. Output 2.
  - Fronts 6 vs 4: $`6 > 4`$, add 1. This is $`(6,4)`$.
  - Fronts 6 vs 8: no inversion. Output 6, then copy 8.
  - Result: $`[2, 4, 6, 8]`$.

Running total: $`4 + 3 + 1 = \mathbf{8}`$.

*Top merge:*
- $`[1,3,5,7] + [2,4,6,8]`$: count **6**, as traced in Section 2.4.

**Total:** $`4 + 4 + 6 = \mathbf{14}`$. This matches the brute-force count. The instructor said you can verify the 14 manually.

---

### 2.6 Time and Space Complexity of Sort-and-Count

**Recurrence.** Each call does two recursive calls on halves plus a linear merge-and-count:

```math
T(n) = 2\,T\!\left(\frac{n}{2}\right) + \Theta(n), \qquad T(1) = \Theta(1).
```

**Recursion-tree derivation (the instructor's explanation).**
- **Number of levels.** Start with $`n`$ elements, then halves of size $`n/2`$, then $`n/4`$, and so on. We reach single elements when $`n / 2^k = 1`$, i.e. after

```math
k = \log_2 n
```

halving steps.
  - Example: $`n = 8`$ gives sizes $`8 \to 4 \to 2 \to 1`$, which is $`\log_2 8 = 3`$ levels.
- **Work per level.**
  - At any level the subarrays together contain all $`n`$ elements.
  - Merging two sorted lists means repeatedly comparing the two frontiers and moving one element out. That costs work proportional to the total number of elements being merged.
  - So each level costs $`\Theta(n)`$ in total, including the extra counting.
  - Example: the bottom level has $`n/2`$ pairs, each costing about 2 operations, for $`n`$ in total.
  - The level above merges two lists of size $`n/2`$ (or several smaller pairs), again $`n`$ in total.
- **Total:**

```math
T(n) = \underbrace{\Theta(n)}_{\text{per level}} \times \underbrace{\log_2 n}_{\text{levels}} = \Theta(n \log n).
```

**Why a product and not a sum ($`n + \log n`$)?** A student asked this.
- The $`\Theta(n)`$ merging cost is paid **at every one of the** $`\log n`$ **levels**, not just once.
- Halving alone, as in binary search, would give $`\log n`$ steps. But here each step also does $`n`$ work, so the costs multiply.

**Space.**
- $`\Theta(n)`$ auxiliary space for the merged arrays.
- $`O(\log n)`$ recursion stack depth.
- (Standard merge sort analysis; this was not explicitly discussed.)

**Comparison:**

| algorithm | time | extra space |
|---|---|---|
| Brute force | $`\Theta(n^2)`$, exactly $`\frac{n(n-1)}{2}`$ comparisons | $`O(1)`$ |
| Merge-and-count (two sorted arrays of sizes $`k`$, $`l`$) | $`\Theta(k + l)`$ | $`\Theta(k + l)`$ |
| Sort-and-Count (divide and conquer) | $`\Theta(n \log n)`$ | $`\Theta(n)`$ |

---

## 3. Emphasised for Exams and Assignments

No explicit exam announcement was made. The instructor did stress the following repeatedly:

- **Revise merge sort thoroughly.** This was said several times: "Please revise merge sort again", "Don't assume you have understood merge sort." Once merge sort is understood, inversion counting is "super easy", because it is merge sort plus one counting line.
- **$`n \log n \neq n + \log n`$.** Be able to explain why the cost multiplies: $`\log n`$ levels, each costing $`n`$.
- **Inversions need not be adjacent.** Use the exact definition: $`i < j`$ and $`A[i] > A[j]`$.
- **Know the key trick.** When the left frontier is greater than the right frontier, add the number of elements **remaining in the left subarray** (the "mid $`- i`$" term), not just 1.
- **The task is counting, not sorting.** Sorting is the means that makes cross-counting linear.
- **Practise by hand.** "This course is very different from other courses. Unless you make your hands dirty, you will not be able to understand." Work small examples yourself. Re-deriving the 14 inversions of $`[7,3,5,1,6,2,8,4]`$ is a good exercise.

<!-- nav -->
← [Session 2 (2026-12-05)](DSM-207-2_2026-12-05_Bodhisatwa-Mazumdar.md) · [All lectures](./) · [Session 4 (2026-12-14)](DSM-207-4_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->
