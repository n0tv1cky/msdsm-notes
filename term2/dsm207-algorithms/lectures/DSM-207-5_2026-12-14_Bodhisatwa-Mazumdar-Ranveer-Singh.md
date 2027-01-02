---
course: DSM 207
date: 2026-12-14
start: 4:00 pm
session: "5"
faculty: Bodhisatwa Mazumdar, Ranveer Singh
source: Granola transcript
---

<!-- nav -->
← [Session 4 (2026-12-14)](DSM-207-4_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) · [All lectures](./) · [Session 7 (2026-12-15)](DSM-207-7_2026-12-15_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->

# DSM-207 (Algorithms): Optimization Problems and Greedy Algorithms (Coin Change, Activity Selection)

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


**Instructor:** Bodhisatwa Mazumdar / Ranveer Singh (as listed in the session file)

> **Transcript quality:** The recording starts mid-sentence, so the opening of the lecture is missing. Much of the Hindi and mixed Hindi-English discussion is garbled. Where a value or step had to be inferred, it is marked **(inferred)**. Where content could not be recovered, the notes say so.

---

## 1. Overview

The session defines **optimization problems**: problems where you must find the minimum or maximum value of some function or task. It uses the **Travelling Salesman Problem (TSP)** as a motivating example. It then introduces **greedy algorithms**, which are one possible *approach* to solving optimization problems. At each step a greedy algorithm makes the locally best choice and never goes back.

Two problems are examined:

1. **Coin change (minimum number of coins).** The obvious "largest coin first" greedy works for the Indian coin set $`\{1,2,5,10,20\}`$. Counterexamples show it is **not correct in general**. The instructor postponed the correct method to a lecture two or three sessions later.
2. **Activity selection.** The class proposed several strategies: trying all combinations, shortest duration first, and latest-ending first. The instructor gave the correct greedy: **sort by finishing time and repeatedly pick the next compatible activity**. It was traced on two examples. The instructor asserted it is always optimal and left the proof as something to think about.

The class ended with a discussion of **when to stop looking for faster algorithms**. The answer is lower-bound proofs, for example $`\Omega(n\log n)`$ for comparison sorting. The instructor also stressed that time complexity counts operations as $`n \to \infty`$, independent of hardware speed.

---

## 2. Topics covered (in order taught)

### 2.1 Optimization problems and TSP

**Optimization problem.** You are given a function or task and must find its **minimum or maximum** value.

**Travelling Salesman Problem (TSP).**
- There are $`n`$ cities connected by roads, and each road has a weight (distance or cost).
- Start from a given city. The instructor's example was Indore.
- Visit **every other city exactly once**, then return to the starting city. The start city therefore appears twice in the route.
- Among all such tours (Hamiltonian cycles), find the one with **minimum total weight**.

**Link to the earlier session.** The morning lecture covered shortest paths, where the source and destination are different cities. TSP is described as an "extension" in which source and destination coincide and every city must be covered. The instructor remarked that a fast TSP solver would also let us solve shortest-path-type problems. This was recorded as said; it was an informal remark.

**Key distinction the instructor stressed:**
- The *problem* is an optimization problem.
- *Greedy* is one approach or algorithm design technique for solving it. Divide-and-conquer, seen earlier, is another.
- No single approach works for every problem.

### 2.2 Greedy algorithm: the idea

At each step, pick the choice that looks **locally best**, commit to it, and **never backtrack**.

A greedy choice that is locally best does not automatically give a globally optimal answer. Correctness needs a **proof**. A single counterexample is enough to show a greedy algorithm is incorrect.

---

### 2.3 Coin change (minimum number of coins)

**Problem statement.**
- You have coin denominations $`c_1, c_2, \dots, c_k`$, with an unlimited supply of each.
- You have a target amount $`A`$.
- Make exactly $`A`$ using the **minimum number of coins**, or report that it is impossible.

**Worked example 1: coins $`\{1, 2, 5, 10, 20\}`$, target $`A = 63`$.**
- The worst case uses sixty-three 1-coins.
- The class found $`63 = 20+20+20+2+1`$, which uses **5 coins**.
- An alternative a student proposed, $`20+20+10+10+2+1`$, also makes 63 but uses **6 coins**, so it is worse.
- No 4-coin solution exists, so the minimum is 5.

**Greedy idea (proposed by students).** Use the largest coin as many times as possible without exceeding the remaining amount, then move to the next largest coin, and so on. A student suggested computing this with division and remainder (mod) instead of repeated subtraction.

```
GREEDY-COIN(c[1..k], A):
    sort c in decreasing order
    count = 0
    for i = 1 to k:
        q = floor(A / c[i])      # how many of coin c[i] fit
        count = count + q
        A = A mod c[i]           # remaining amount
    if A == 0: return count
    else:      return "not possible"
```

**Trace on $`\{1,2,5,10,20\}`$ with $`A = 63`$.**

| Coin | Coins taken | Remaining amount | Note |
|---|---|---|---|
| 20 | $`\lfloor 63/20\rfloor = 3`$ | $`63 \bmod 20 = 3`$ | A fourth 20 would give 80 |
| 10 | 0 | 3 | 10 exceeds 3 |
| 5 | 0 | 3 | 5 exceeds 3 |
| 2 | 1 | 1 | Taking two 2s would give 64 |
| 1 | 1 | 0 | Done |

Total: $`3+1+1 = 5`$ coins, which is optimal here.

**Complexity of the greedy.**
- Sorting takes $`O(k\log k)`$.
- The loop takes $`O(k)`$, with one division and one mod per denomination.
- Total time is $`O(k \log k)`$. Extra space is $`O(1)`$ beyond the sorted list.

**Is it correct? No, not in general.**

*Counterexample 1 (a student's).*
- Coins $`\{3, 4, 5, 10, 17\}`$, target $`A = 19`$.
- Greedy takes 17, since $`17 \le 19`$, leaving 2.
- No coin is $`\le 2`$, so greedy gets stuck and reports "not possible".
- But $`19 = 10 + 5 + 4`$ uses 3 coins. (The transcript also mentions a version with two 5s; $`10+5+4`$ is the valid 3-coin sum.)
- So the greedy is **wrong**: it fails to find a solution that exists.

*Counterexample 2 (instructor's) (inferred).*
- The garbled trace suggests coins $`\{1, 3, 4\}`$ and target $`A = 6`$.
- Greedy takes one 4. A second 4 would give 8, which overshoots. Adding 3 would give 7, which also overshoots. So greedy adds 1 and 1.
- Greedy result: $`4+1+1`$, which is **3 coins**.
- Optimal: $`3+3`$, which is **2 coins**. The instructor noted the optimum uses a "multiple" of a smaller coin.
- Lesson: "being greedy here is very bad."

**Discussion points.**
- Students suggested patching the greedy by trying the second-largest coin when the largest fails, or by checking other combinations. The instructor warned that patching case by case is not an algorithm. You must think "holistically", about something that works for every input.
- The algorithm must report "not possible" when no solution exists, and give the minimum when one does.
- The instructor **deferred the correct solution to a lecture two or three sessions later**. (In standard curricula this is solved with dynamic programming. That is an inference; it was not stated in class.)

---

### 2.4 Activity selection (interval scheduling)

**Problem statement.**
- There are $`n`$ activities $`a_1, \dots, a_n`$.
- Activity $`a_i`$ has start time $`s_i`$ and finish time $`f_i`$, with $`s_i < f_i`$.
- Select the **maximum number** of activities such that **no two overlap**.
- Convention stated in class: activities that only touch do **not** overlap. If one activity ends exactly when another starts ($`f_i = s_j`$), both may be selected. So $`a_j`$ is compatible with an already chosen $`a_i`$ (where $`f_i \le f_j`$) if $`s_j \ge f_i`$.

**Worked example 1 (time axis 1 to 9).** The board diagram is a horizontal time axis 1–9, with each activity drawn as a horizontal bar.

| Activity | Start | Finish |
|---|---|---|
| $`A_1`$ | 1 | 3 |
| $`A_2`$ | 2 | 4 |
| $`A_3`$ | 1 | 7 |
| $`A_4`$ | 8 | 9 |
| $`A_5`$ | ≈4–5 **(inferred)** | before 7 **(inferred)** |

The values for $`A_5`$ are not audible. From the trace, $`A_5`$ finishes after $`A_2`$ and before $`A_3`$, and it is compatible with both $`A_1`$ and $`A_2`$.

Maximum number of activities: **3**. Two optimal sets exist: $`\{A_1, A_4, A_5\}`$ or $`\{A_2, A_4, A_5\}`$. $`A_3`$ overlaps almost everything.

**Strategies students proposed, and why they were rejected.**

1. *Try all combinations and check for overlap.* Correct but exponential. The instructor's comment: "whenever combinations come in, things become very complex and very costly."
2. *Sum durations and discard combinations whose total exceeds the 9-hour window.* A duration total does not tell you whether activities overlap, and this is still combinatorial.
3. *Shortest duration first.* Duration is irrelevant; the shortest activity can sit in the middle and block others. A concrete counterexample (added, not from class): intervals $`[1,5], [4,7], [6,10]`$. Shortest-first picks $`[4,7]`$, which blocks both others, giving 1 activity. The optimum is $`[1,5]`$ and $`[6,10]`$, giving 2.
4. *Latest-ending first.* This amounts to the mirror image of the right idea, but it was not developed cleanly.
5. *Sort by end time ascending and pick non-overlapping ones.* This is the correct one. The instructor added: "we don't need minimum duration."

**Idea of the correct greedy.** Always pick the activity that **finishes earliest** among those still compatible. Finishing early leaves the most room for the remaining activities. You never look back.

```
ACTIVITY-SELECTION(s[1..n], f[1..n]):
    sort activities so that f[1] <= f[2] <= ... <= f[n]
    S = {a1}                  # earliest-finishing activity is always taken
    last = f[1]               # finish time of the last selected activity
    for j = 2 to n:
        if s[j] >= last:      # starts at/after the last selected one ends
            S = S ∪ {aj}
            last = f[j]
        # else: overlaps, skip it (never reconsider)
    return S                  # |S| is the maximum number of activities
```

**Trace on example 1.**
- Sorted by finish time: $`A_1(3), A_2(4), A_5(<7), A_3(7), A_4(9)`$.
- $`A_1`$: selected; last $`= 3`$.
- $`A_2`$: $`s_2 = 2 < 3`$, overlaps, rejected.
- $`A_5`$: starts at or after 3, selected.
- $`A_3`$: $`s_3 = 1`$ is before $`A_5`$'s end, overlaps, rejected.
- $`A_4`$: $`s_4 = 8`$ is at or after the last end, selected.
- Result: $`\{A_1, A_5, A_4\}`$, which is **3 activities** and optimal.

**Worked example 2 (time axis 1 to 10, six activities $`A_1,\dots,A_6`$).** The exact intervals drawn on the board are **not recoverable** from the audio. The sequence of decisions is partly recoverable:

1. Sort by finish time. $`A_5`$ finishes first, so it is selected.
2. Next is $`A_4`$. Its start does not overlap $`A_5`$ (possibly touching), so it is selected.
3. Next is $`A_2`$. Its start is before the last selected finish time, so it is rejected.
4. $`A_3`$ and $`A_6`$ have the **same finish time**, and they clash with each other. You may pick **either** one; ties are broken arbitrarily. The class picked $`A_3`$, so $`A_6`$ is rejected.
5. Next is $`A_1`$. It does not clash, so it is selected.

Result: **4 activities out of 6**. The instructor challenged the class to find 5 and asserted it is impossible. Other optimal solutions exist, for example one using $`A_6`$ instead of $`A_3`$, but every solution has at most 4 activities.

**A student's question on ties.** What if several activities have different starts but the same end time? The algorithm proceeds the same way and picks any one of them. Different tie choices may give different *sets*, but the optimal *count* is the same.

**Correctness argument.** The instructor asserted optimality ("I have taught this many times; it will always give the optimal") and asked the class to think about **why**. The proof below is the standard exchange argument, added here for completeness; it was not given in class.

- *Greedy choice.* Let $`a_1`$ have the earliest finish time. Take any optimal solution $`O`$, and let $`a_k`$ be its earliest-finishing activity. Since $`f_1 \le f_k`$, replacing $`a_k`$ with $`a_1`$ keeps every other activity in $`O`$ compatible, because they all start at or after $`f_k \ge f_1`$. The result is still optimal and contains $`a_1`$.
- *Optimal substructure.* After choosing $`a_1`$, the rest of an optimal solution must be an optimal solution to the subproblem of activities with $`s_j \ge f_1`$. That is exactly what the algorithm solves next.
- By induction, the greedy set has maximum size.

**Complexity.**
- Sorting by finish time: $`O(n \log n)`$.
- A single left-to-right scan with one comparison per activity and no backtracking: $`O(n)`$.
- Total time:

```math
T(n) = O(n\log n) + O(n) = O(n \log n)
```

  If the activities are already sorted by finish time, it is $`\Theta(n)`$.
- Space: $`O(n)`$ for the input and output; $`O(1)`$ extra for the scan, apart from the sort.

**Why this is "greedy".** At every step it takes the locally best choice, "whichever finishes first", and commits to it. Unlike the coin problem, here the greedy is provably optimal.

---

### 2.5 When do we stop optimizing? Lower bounds and the meaning of complexity

**The question (from a student).** How do we know an algorithm is optimal, and when should we stop searching for a faster one?

**Answer: a proof of a lower bound.**

*Sorting.*
- Brute force (checking all orderings) is hopeless.
- Insertion sort takes $`O(n^2)`$.
- Better algorithms reach $`O(n\log n)`$.
- There is a proof that no comparison-based sorting algorithm can do better than $`\Omega(n \log n)`$. Once such a proof exists, we stop.
- The instructor said this kind of lower-bound reasoning could appear in the exam (partly garbled).

*Matrix multiplication.*
- The instructor said the naive method is $`O(n^3)`$, it has been reduced to about $`O(n^{2.36})`$, and "AI models" have recently pushed it to $`n^{2.25}`$, which has supposedly been proven best possible.
- ⚠️ **Treat this with caution; it appears to be a misstatement.** The best known exponent is $`\omega < 2.372`$. There is **no** proven $`n^{2.25}`$ bound and no proof that any exponent above 2 is optimal. The only trivial lower bound is $`\Omega(n^2)`$.
- The recent AI results (for example AlphaTensor and AlphaEvolve) reduced the number of multiplications for specific small matrix sizes. They did not establish the asymptotic exponent.

**Model of computation.** Optimality claims are relative to a model. The instructor mentioned the Turing machine: unlimited memory, read/write, and basic arithmetic. Under that assumption a bound is the best possible. Other models, such as photonic or quantum computers, are built on different assumptions, and their results start from those assumptions.

**Time complexity counts operations, not wall-clock speed.**
- A faster computer executes the same number of operations more quickly, but the complexity does not change.
- For example, checking all $`2^{100}`$ subsets is meaningless on a small computer and on a supercomputer alike. A faster machine only shaves off some years.
- Complexity is asymptotic: we care about behaviour when $`n`$ is very large, not about small inputs.

---

## 3. Exam and assignment pointers

- **Think about why earliest-finish-time greedy is optimal** for activity selection. The instructor explicitly left this as an exercise. Also try to construct a counterexample; the instructor's position is that none exists.
- **Know counterexamples to greedy coin change:**
  - $`\{3,4,5,10,17\}`$ with $`A=19`$: greedy fails to find the 3-coin solution $`10+5+4`$.
  - $`\{1,3,4\}`$ with $`A=6`$ **(inferred)**: greedy gives 3 coins, optimal is 2.
- **The coin-change problem will be revisited** in about two or three lectures with a correct method.
- **Lower bounds:** the instructor indicated that the $`\Omega(n\log n)`$ sorting lower bound, and the idea of proving that an algorithm cannot be beaten, could appear in the exam. This remark was partly garbled.
- **General principle likely to be tested:** a greedy algorithm needs a proof of correctness, and one counterexample is enough to show it is wrong. Local optimality does not imply global optimality.

<!-- nav -->
← [Session 4 (2026-12-14)](DSM-207-4_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) · [All lectures](./) · [Session 7 (2026-12-15)](DSM-207-7_2026-12-15_Bodhisatwa-Mazumdar-Ranveer-Singh.md) →
<!-- /nav -->
