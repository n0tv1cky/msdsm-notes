---
course: DSM 207
date: 2026-12-14
start: 12:00 pm
session: "4"
faculty: Bodhisatwa Mazumdar, Ranveer Singh
source: Granola transcript
---

<!-- nav -->
← [Session 3 (2026-12-09)](DSM-207-3_2026-12-09_Ranveer-Singh.md) · [All lectures](./) · [Session 5 (2026-12-14)](DSM-207-5_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->

# DSM-207 Algorithms: Limits of Divide & Conquer, 2D Peak Finding, and P vs NP

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


> **Note on the source:** The recording starts mid-discussion, so the opening of the lecture is missing. Much of the Hindi and Hindi-English speech was garbled. Where I inferred or corrected a term, I say so. Sections marked **Supplementary** were *not* taught in class. They are added so you can check your own work.

---

## 1. Overview

The session began by wrapping up **divide and conquer**. The instructor asked what property a problem needs for divide and conquer to work. The answer: the same question, asked on a smaller input, must give an answer that helps solve the larger input. The class recapped the divide-and-conquer problems done so far: 1D peak finding, binary search, counting inversions and merge sort.

The instructor then posed **2D peak finding** as a take-home challenge, hinted that it could appear in the exam, and explained why some naive approaches fail.

The second half was a "philosophy" detour into **P vs NP**:
- $`P`$ is the set of problems solvable in polynomial time.
- $`NP`$ is the set of problems whose proposed solutions can be verified in polynomial time.
- $`P \subseteq NP`$, and whether they are equal is open.

Examples used:
- subset-sum-to-zero (exponential brute force versus easy verification);
- primality testing (AKS moved it into $`P`$);
- shortest path (easy, via Dijkstra) versus longest simple path (no known polynomial algorithm).

The session ended by announcing that the course will next move from divide and conquer to **greedy algorithms**, with Dijkstra's algorithm as the first example.

---

## 2. Topics Covered (in order)

### 2.1 When does divide and conquer apply?

- A student's first answer was: "the big problem can be split into smaller problems down to a basic unit that is solvable." The instructor said this is necessary but not the key point.
- **The key property:** take an input of size $`n`$ and divide it, for example into halves of size $`n/2`$. Two things must hold:
  1. **The same question** can be asked on the smaller input.
  2. **The answer to the smaller question helps** answer the original one.
- If either fails, divide and conquer is of no use.
- The instructor said we will appreciate this limitation more once we study other paradigms (greedy next, and later others).

### 2.2 Recap: problems solved so far with divide and conquer

These were covered in earlier lectures and only listed here. Complexities were stated in class only for binary search, peak finding and the sort. The algorithm details below, and the bound for counting inversions, are standard reconstructions for revision.

#### (a) 1D Peak Finding

**Problem.** Given an array $`A[1..n]`$, find any index $`i`$ that is a *peak*. A peak is an element at least as large as its neighbours:

```math
A[i] \ge A[i-1] \quad\text{and}\quad A[i] \ge A[i+1]
```

- At the ends, only the one existing neighbour is compared.
- You only need to return **one** peak; any peak is fine.

**Example from class.** The array $`3, 10, 2, 1, 100, \dots`$

- $`10`$ is a peak, because $`10 \ge 3`$ and $`10 \ge 2`$.
- $`100`$ is also a peak if what follows it is smaller (the rest of the array was not stated).

**Idea.** Look at the middle element. If a neighbour is larger, a peak must exist on that neighbour's side. Recurse into that half.

```
PeakFind(A, lo, hi):
    mid = floor((lo + hi) / 2)
    if mid > lo and A[mid-1] > A[mid]:
        return PeakFind(A, lo, mid-1)
    else if mid < hi and A[mid+1] > A[mid]:
        return PeakFind(A, mid+1, hi)
    else:
        return mid            # A[mid] >= both neighbours
```

**Correctness.** Suppose $`A[mid-1] > A[mid]`$ and we walk left from $`mid-1`$.
- Either the values keep increasing until index $`lo`$, which is then a peak because it is a boundary element.
- Or at some point a value has a smaller left neighbour, and that point is a peak.

So the left half always contains a peak. The same argument works for the right.

**Complexity.**

```math
T(n) = T(n/2) + O(1) \;\Rightarrow\; T(n) = O(\log n)
```

Space is $`O(1)`$ if written iteratively.

#### (b) Binary Search

Described in class as "kind of repetition."

- **Problem:** find a key in a sorted array.
- **Idea:** compare the key with the middle element and discard half the array.
- **Complexity:**

```math
T(n) = T(n/2) + O(1) \;\Rightarrow\; O(\log n)
```

#### (c) Counting Inversions

- **Definition:** an inversion is a pair $`(i, j)`$ with $`i < j`$ and $`A[i] > A[j]`$.
- **Idea:** a modified merge sort.
  - Inversions within each half are counted recursively.
  - Cross inversions are counted during the merge. Whenever an element from the right half is placed before the remaining $`k`$ elements of the left half, add $`k`$ to the count.
- **Complexity** (standard material, not stated in class):

```math
T(n) = 2T(n/2) + O(n) \;\Rightarrow\; O(n \log n)
```

- The instructor strongly urged students to **trace the pseudocode by hand and count inversions themselves.** Hearing it once in class and forgetting it is not enough.

#### (d) Merge Sort

- The instructor asked for its time complexity. The ASR says "quick sort," but the context and the answer suggest **merge sort**.
- Answer given:

```math
T(n) = 2T(n/2) + O(n) \;\Rightarrow\; O(n\log n)
```

### 2.3 2D Peak Finding (posed as a challenge, not solved in class)

**Problem.**
- Input: an $`n \times m`$ matrix, for example with entries like $`10, 2, -1, 16, 100, 0, 5, \dots`$. The exact layout on the board is not recoverable.
- Entry $`(i,j)`$ is a **peak** if it is $`\ge`$ its four neighbours: above $`(i-1,j)`$, below $`(i+1,j)`$, left $`(i,j-1)`$ and right $`(i,j+1)`$.
- Diagonal neighbours are **not** counted in this version. A harder variant counts all 8 neighbours.

**Board diagram (described).** A grid with one cell marked $`(i,j)`$ and arrows to the cells directly above, below, left and right.

**Discussion of student ideas:**
- **Idea 1: treat each row as a 1D array, find a row peak, then check its up and down neighbours.** The instructor said this is the natural first guess. However, "blindly doing first rows and then columns" **might not give you a peak**. A row peak can be smaller than the element above or below it. This is a hint, not a solution, and something more careful is needed.
- **Idea 2: cut the matrix into $`3\times 3`$ blocks and solve each block.** The instructor rejected this.
  - A cell on the edge of a $`3\times3`$ block has fewer neighbours inside the block, for example only 2, than it has in the full grid.
  - So a block-local peak need not be a true peak.
  - In other words, **the subproblem is not the same question as the original problem**. This is exactly the divide-and-conquer property from §2.1 failing.
- The instructor deliberately did not give the solution: "Think about it… try to fail. The more you fail in algorithms, the more you will learn."

**Supplementary (not from class; try the problem yourself first).** The standard column-based algorithm:

```
Peak2D(M, columns lo..hi):
    mid = floor((lo + hi) / 2)
    r   = row index of the GLOBAL maximum in column mid        # O(n) scan
    if mid > lo and M[r][mid-1] > M[r][mid]:
        return Peak2D(M, lo..mid-1)
    else if mid < hi and M[r][mid+1] > M[r][mid]:
        return Peak2D(M, mid+1..hi)
    else:
        return (r, mid)   # >= up/down (column max) and >= left/right
```

- **Why it works:**
  - The global maximum of column $`mid`$ beats its up and down neighbours automatically.
  - If a side neighbour is larger, then the maximum of the half on that side is larger than everything in column $`mid`$. So that maximum is never beaten by anything across the cut, and the half contains a true peak of the full matrix.
- **Complexity:** $`T(m) = T(m/2) + O(n)`$, which gives $`O(n\log m)`$. For an $`n\times n`$ grid this is $`O(n \log n)`$.

### 2.4 P vs NP (philosophy detour: "not related to the algorithm, but beautiful")

**Context.** The instructor works in theoretical computer science. He noted that LLMs are being claimed to solve long-open problems. Students mentioned the Riemann hypothesis and P vs NP.

**Millennium Prize Problems:**
- The prize is **\$1 million** per problem.
- The instructor said "earlier there were 8, one solved, 7 remain." **Correction:** there were **7** problems, and **6** remain unsolved.
- The solved one is the Poincaré conjecture, by **Grigori Perelman** (Russian). He declined both the prize money and the **Fields Medal**.
- The instructor keeps Perelman's photo on his office door.
- About the Fields Medal: it is called the "Nobel of Math." It is awarded once every 4 years to mathematicians aged at most 40, which the instructor argued makes it harder to win than a Nobel.
- P vs NP is "the centre of computer science," and resolving it would be groundbreaking.

**Definition: polynomial time.** An algorithm runs in polynomial time if, for input size $`n`$, its running time is

```math
O(n^c)
```

for some constant $`c`$, where $`c`$ could be $`1, 2, 3, \dots, 1000`$, or even a million.

- Examples from the course so far:
  - binary search: $`O(\log n)`$
  - peak finding: $`O(\log n)`$
  - merge sort: $`O(n \log n)`$
- All of these are polynomial because $`\log n \le n`$, so $`O(\log n) \subseteq O(n^1)`$, and $`n\log n \le n^2`$, so $`O(n\log n) \subseteq O(n^2)`$.

**Definition: $`P`$.** The set of all problems that can be solved on a computer in polynomial time. Almost everything you will study falls into this set.

**Definition: $`NP`$.** The set of problems whose solutions can be **verified** in polynomial time.
- There is no guarantee that we can *solve* them in polynomial time.
- *Verify* means this: if someone hands you a claimed solution (a **certificate**), you can check whether it is correct in polynomial time.

**Interview warning.** **NP does *not* stand for "non-polynomial."** The N stands for **non-deterministic**, so the full name is "non-deterministic polynomial time." The instructor did not define non-determinism.
- He credited the term to Alan Turing. **Flag:** the Turing machine model is Turing's, but the nondeterministic formulation and the class $`NP`$ came later, from Rabin and Scott, and Cook and Karp.
- Side notes: the **Turing Award** is the top award in computer science, especially in theoretical CS. The film *The Imitation Game* is about Turing.

**Examples raised by students:**
- **Sudoku.** No efficient algorithm is known for the general $`n \times n`$ version, which is NP-complete.
- **Chess.** The generalised version is *harder* than NP, because even verification is hard. "There are classes beyond NP."
- **Encryption and decryption.** Mentioned, but the instructor wanted simpler examples.

#### Worked example 1: Subset sum to zero

**Problem.**
- Given 100 integers, e.g. $`-10, 2, -30, 43, 44, 51, \dots`$.
- Is there a **subset** whose sum is $`0`$? Some numbers must be picked; the empty subset does not count.

**Brute force (a student's idea).** Try all subsets.
- A student first said $`\binom{100}{3}`$. That counts only 3-element subsets.
- The correct count is $`2^{100}`$ subsets.

```math
2^{100} \approx 1.27 \times 10^{30}
```

- The instructor compared this to "more than the life of the universe" and "more than sand grains or atoms."
  - **Flag:** it exceeds the age of the universe in seconds ($`\approx 4\times10^{17}`$) and the number of sand grains on Earth ($`\approx 10^{19}`$).
  - It is *less* than the number of atoms in the observable universe ($`\approx 10^{80}`$).
- Either way, brute force is infeasible even for just 100 numbers.

**Student idea: split into positives and negatives and balance them.**
- Observations: there is no solution if all numbers are positive, and the problem is trivial if $`0`$ is in the list.
- These handle special cases only. An algorithm must work for **every** input, not just special ones.

**Status.**
- No polynomial-time algorithm is known.
- A polynomial algorithm for it would prove $`P = NP`$, because this problem is NP-complete.
- The instructor joked that a polynomial algorithm would earn you a faculty post at MIT (or here, "guaranteed") plus \$1 million.

**Verification is easy.**
- If someone gives you a subset, just add its elements and check that the sum is $`0`$.
- This takes $`O(n)`$ time, so the problem is in $`NP`$.

**Supplementary (not from class):** a dynamic-programming algorithm runs in time polynomial in $`n`$ and the *magnitude* of the numbers (pseudo-polynomial). That is not polynomial in the input size.

#### Relationship between P and NP

**Board diagram (described).** Three options were drawn for the sets $`P`$ and $`NP`$: disjoint, overlapping, or $`P`$ inside $`NP`$.

**Answer: $`P \subseteq NP`$.**
- If you can solve a problem in polynomial time, you can verify a given answer in polynomial time: just solve it and compare.
- So every problem in $`P`$ is also in $`NP`$.

**The P vs NP question.** Is $`P = NP`$? In other words, is every problem that is quickly verifiable also quickly solvable?
- Even one problem in $`NP`$ that can *never* be solved in polynomial time would mean $`P \ne NP`$.
- The question has been open for roughly 50–60 years.

#### Worked example 2: Primality testing (AKS)

**Problem.** Given a number, decide whether it is prime.

**History.**
- Until about 2002–2003, no polynomial-time algorithm was known.
- **Manindra Agrawal** (ASR: "Madinder Agarwal"), now director of IIT Kanpur, with his students **Kayal and Saxena**, gave the first polynomial-time algorithm.
- This is the **AKS** primality test: announced in 2002 and published in 2004. The instructor said 2003.
- It was called the breakthrough of the previous ~40 years.

**Lesson.** Good mathematics can move a problem from "in $`NP`$, not known to be in $`P`$" into $`P`$.
- **Flag:** the transcript says "will become NP." The intended meaning is "will move into $`P`$."
- Also, primality was already known to be in $`NP`$. AKS showed it is in $`P`$.

#### Worked example 3: Shortest path vs longest path

**Setup.**
- **Board diagram (described):** a road network of 6 cities labelled 1–6.
- Edges are roads weighted by distance, for example $`55`$ km and $`100`$ km.

**Shortest path**, e.g. from city 6 to city 3:
- This is what GPS does.
- It is solved in a fraction of a second, so it is in $`P`$.

**Longest simple path:**
- The longest route that **does not repeat any city**. Without this rule you could loop forever.
- The number of simple paths is **finite but enormous**.
- A student estimated the count as about $`n!`$ for $`n`$ nodes. The instructor agreed and noted $`n!`$ grows even faster than $`2^n`$.

**Student idea rejected: greedily take the heaviest edge at each node.**
- This does not give the longest path.
- For example, it can trap you early and miss heavy routes elsewhere.

**Status.** No polynomial-time algorithm is known for the longest path, so it is hard in the NP sense. A polynomial algorithm would again mean \$1 million.

**Supplementary nuance.** A student brought up the **critical path** used in project scheduling, where you look for the longest sequence of tasks. That is the longest path in a **DAG** (a graph with no cycles), which *is* solvable in polynomial time. The hardness applies to general graphs.

#### Dijkstra's algorithm: preview of greedy algorithms

**Anecdote.**
- Dijkstra designed his shortest-path algorithm in about 20 minutes while sitting in a café in the Netherlands (Amsterdam, 1956).
- He was tired of shopping with his fiancée (the instructor said "wife").
- A student said he wrote it on a tissue paper. **Flag:** Dijkstra himself said he designed it *without* pencil and paper.
- The algorithm is only a few lines. The instructor said its acceptance took 2–3 years. It was published in 1959.

**Importance.** Dijkstra's algorithm is an example of a **greedy algorithm**, the **next paradigm** in the course after divide and conquer.

**Key remark.** **Greediness does not always work, but it works for Dijkstra.** The longest-path greedy attempt above is a case where it fails.

**Supplementary sketch** (to be covered properly in a later lecture):

```
Dijkstra(G, w, s):            # non-negative edge weights
    dist[v] = infinity for all v; dist[s] = 0
    Q = priority queue of all vertices keyed by dist
    while Q not empty:
        u = ExtractMin(Q)      # greedy choice: closest unfinished vertex
        for each edge (u, v):
            if dist[u] + w(u,v) < dist[v]:
                dist[v] = dist[u] + w(u,v); DecreaseKey(Q, v)
```

- With a binary heap it runs in $`O((V+E)\log V)`$ time.

---

## 3. Exam / Assignment Pointers

- **Peak finding is exam material.** The instructor said "I can give you one nice question in the exam" right before introducing the **2D peak** problem.
  - Work out a correct 2D algorithm yourself.
  - Be ready to explain why naive row-then-column and block-partition approaches fail.
  - A harder variant counts diagonal neighbours.
- **Know the divide-and-conquer applicability criterion:** the same question on a smaller input, with an answer that helps the larger one.
- **Practise counting inversions by hand** using the pseudocode. The instructor stressed that this course requires hands-on practice, not last-minute reading.
- **Know the complexities** $`O(\log n)`$ (binary search, 1D peak) and $`O(n\log n)`$ (merge sort), and why they are polynomial.
- **P vs NP** (described as philosophy, but interview-relevant):
  - Definitions of $`P`$ and $`NP`$.
  - Why $`P \subseteq NP`$.
  - **Never say NP means "non-polynomial."**
- **Next topic:** greedy algorithms, starting with Dijkstra's shortest-path algorithm.

<!-- nav -->
← [Session 3 (2026-12-09)](DSM-207-3_2026-12-09_Ranveer-Singh.md) · [All lectures](./) · [Session 5 (2026-12-14)](DSM-207-5_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->
