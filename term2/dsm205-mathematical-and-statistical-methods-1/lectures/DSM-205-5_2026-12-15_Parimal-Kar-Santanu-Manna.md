---
course: DSM 205
date: 2026-12-15
start: 2:45 pm
session: "5"
faculty: Parimal Kar, Santanu Manna
source: Granola transcript
---

<!-- nav -->
← [Session 4 (2026-12-14)](DSM-205-4_2026-12-14_Parimal-Kar-Santanu-Manna.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->

# DSM-205: Mathematical and Statistical Methods for Data Science – 1

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


**Session:** DSM-205-5, 2026-12-15 (Instructors: Parimal Kar, Santanu Manna)

> **Transcript quality note:** The recording starts partway through the lesson, so the earlier material is missing. Most of the rest is logistics and informal conversation. Only two parts have teaching content:
> 1. The end of a worked example: solving a homogeneous linear system for a vector $`\beta`$.
> 2. A short spoken introduction to direct and iterative methods for systems of linear equations.
>
> Where I had to reconstruct something, it is flagged with **[inferred]**.

---

## 1. Overview

The recording opens near the end of a worked example. The class is finding a non-trivial solution vector $`\beta = (\beta_1, \beta_2, \beta_3)^T`$ of a homogeneous linear system. The final answer is a one-parameter family $`\beta = k\,(-2, 1, 0)^T`$.

The instructor then moves from matrices and rank, covered in earlier sessions, to solving simultaneous linear equations. He recalls that the relation between the number of equations, the number of unknowns and the rank decides how many solutions exist. He then describes two families of solution methods:

- **Direct methods.**
- **Iterative methods.** Two variants are described: one that updates all unknowns only after a full sweep, and one that uses each new value immediately within the same sweep. These are the standard Jacobi and Gauss–Seidel methods, although they are not named in the recording.

He also previews that, for systems with **no solution**, an **optimisation technique** will be introduced later. A MATLAB practical session was announced for the next day.

---

## 2. Topics covered (in order)

### 2.1 Worked example (partial): solving a homogeneous system for $`\beta`$

**Context [inferred].** The opening words ("$`A\beta = 0`$, $`\beta = (\beta_1, \beta_2, \beta_3)`$") suggest the goal was a non-zero vector satisfying

```math
A\beta = \mathbf{0}, \qquad \beta = (\beta_1, \beta_2, \beta_3)^T .
```

This could be a null-space computation, or an eigenvector computation of the form $`(A - \lambda I)\beta = 0`$. The full matrix $`A`$ is **not recoverable** from the recording.

**Equations stated in the recording.** After reducing the system, the relations obtained were

```math
\beta_1 + 2\beta_2 = 0, \qquad \beta_3 = 0 .
```

**Why $`\beta_3 = 0`$ (clarified after a student's question) [partly inferred].**

- A row with entries $`3, 6, 1`$ is mentioned. This gives the equation

```math
3\beta_1 + 6\beta_2 + \beta_3 = 0 .
```

- The instructor's explanation was to substitute the known relation into this equation so that the $`\beta_1`$ terms cancel.
- The consistent reading is to rewrite it as

```math
3(\beta_1 + 2\beta_2) + \beta_3 = 0 .
```

- Since $`\beta_1 + 2\beta_2 = 0`$, this leaves $`\beta_3 = 0`$.
- *(The recording says "$`\beta_1 + \beta_2`$" at this point. I have taken it as $`\beta_1 + 2\beta_2`$, because that is the only version consistent with the rest of the example.)*

**Solving for $`\beta`$.**

1. From $`\beta_1 + 2\beta_2 = 0`$, we get $`\beta_1 = -2\beta_2`$.
2. We already have $`\beta_3 = 0`$.
3. Therefore

```math
\beta = \begin{pmatrix} -2\beta_2 \\ \beta_2 \\ 0 \end{pmatrix}.
```

   The recording says "minus 2 beta 1"; the first entry must be $`-2\beta_2`$.
4. Let the free variable be $`\beta_2 = k`$, where $`k \in \mathbb{R}`$ is arbitrary. Then

```math
\beta = k \begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix}, \qquad k \in \mathbb{R}.
```

**Check.**

- First relation: $`-2 + 2(1) = 0`$. ✓
- Row $`(3, 6, 1)`$: $`3(-2) + 6(1) + 0 = 0`$. ✓

The solution is written as a **column vector** (a transpose of a row vector). The instructor wrote it as a row vector with a transpose only to save space.

**Unrecoverable part.** A second part of the discussion ("replacing $`\beta_1`$ by $`\beta_2`$ … $`\beta_2 - \beta_2`$ …", again with "$`\beta_2 = k`$") appears to be a second vector or a re-derivation. It is too garbled to reconstruct.

---

### 2.2 New topic: systems of linear equations

**Setting.** A matrix is now read as the coefficient matrix of a system of simultaneous linear equations:

```math
A\mathbf{x} = \mathbf{b}, \qquad A \in \mathbb{R}^{m \times n},\ \mathbf{x} \in \mathbb{R}^{n},\ \mathbf{b} \in \mathbb{R}^{m}.
```

**Recall from earlier sessions.**

- Whether the system has no solution, exactly one solution, or infinitely many is decided by the number of equations, the number of unknowns, and the rank.
- The standard criterion is to compare $`\mathrm{rank}(A)`$ with $`\mathrm{rank}([A \mid \mathbf{b}])`$ and with $`n`$. This test is not restated in this recording.

#### (a) Direct methods

- These produce the solution in a finite number of steps.
- Standard examples, not named in the recording, are Gaussian elimination and LU decomposition.
- The instructor remarked that direct methods can accumulate considerable error. This is presumably rounding error in large computations **[inferred]**.

#### (b) Iterative methods

- Start from an initial guess and repeatedly improve it, step by step, until the values settle.
- The example initial guess used was

```math
(x_1, x_2, x_3) = (1, 1, 1).
```

**Variant 1: simultaneous updating (Jacobi method) [name inferred].**

- Substitute the current guess into the equations to compute new values of $`x_1, x_2, x_3`$.
- Only at the next step replace the old values with the new ones.
- For a square system with $`a_{ii} \neq 0`$, the update is

```math
x_i^{(k+1)} = \frac{1}{a_{ii}}\left( b_i - \sum_{j \neq i} a_{ij}\, x_j^{(k)} \right), \qquad i = 1, \dots, n.
```

- The instructor noted that this approach still gave considerable error, which is what led to a modified method.

**Variant 2: immediate updating (Gauss–Seidel method) [name inferred].**

- Within the same step, as soon as a new $`x_1`$ is computed, it replaces the old $`x_1`$ (for example, the initial $`1`$) when computing $`x_2`$.
- Likewise, the new $`x_1`$ and new $`x_2`$ are both used when computing $`x_3`$.
- The update is

```math
x_i^{(k+1)} = \frac{1}{a_{ii}}\left( b_i - \sum_{j < i} a_{ij}\, x_j^{(k+1)} - \sum_{j > i} a_{ij}\, x_j^{(k)} \right).
```

- The instructor's point: because new values are used immediately, within the same step, this variant gives less error.

**Scope stated by the instructor.**

- The course will not cover all these numerical methods in depth.
- The focus is on understanding linear systems.
- If a system has **no solution**, an **optimisation technique** will be introduced to find a "best" solution. This is presumably least squares, $`\min_{\mathbf{x}} \|A\mathbf{x} - \mathbf{b}\|^2`$ **[inferred]**.
- This will be done mathematically first, followed by practical problems.

---

## 3. Important for exams / assignments

- **No explicit exam remarks** appear in the recoverable transcript.
- **Practical (lab) session, next day:**
  - The session is in MATLAB, starting around 9:30–10:00 am.
  - Bring a laptop if you have one; lab systems are also available.
  - If MATLAB is not installed, MATLAB Online can be used with the institute email account.
  - The instructor said he would set practical problems based on this material, i.e. linear systems and iterative methods.
- **Worth practising:**
  - Reducing $`A\beta = 0`$ and writing the general solution as $`k \times`$ (a fixed vector).
  - Hand-computing one or two iterations of the Jacobi and Gauss–Seidel methods from the starting guess $`(1, 1, 1)`$.

<!-- nav -->
← [Session 4 (2026-12-14)](DSM-205-4_2026-12-14_Parimal-Kar-Santanu-Manna.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->
