---
course: DSM 205
date: 2026-12-14
start: 2:45 pm
session: "4"
faculty: Parimal Kar, Santanu Manna
source: Granola transcript
---

<!-- nav -->
← [Session 3 (2026-12-11)](DSM-205-3_2026-12-11_Santanu-Manna.md) · [All lectures](./) · [Session 5 (2026-12-15)](DSM-205-5_2026-12-15_Parimal-Kar-Santanu-Manna.md) →
<!-- /nav -->

# DSM-205 Session Notes: Data Matrices, Rank, Norms, Orthogonality, Basis and Null Space

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


*Session file: DSM-205-4_2026-12-14. Instructors listed: Parimal Kar, Santanu Manna. The lecturing speaker is from the mathematics department.*

> **About this transcript.** It was recorded by a phone app in a noisy room. Large parts were in Hindi or mixed Hindi-English and were badly garbled. Several numbers and symbols had to be inferred, and each inference is flagged with ⚠️. Non-lecture talk (lunch, campus history, a campus forest and leopard discussion, scheduling a forest visit) has been left out.

---

## 1. Overview

This session was a recap and consolidation lecture. The instructor went back to the first lecture's central idea:

- **A matrix is a representation of data.** Rows are samples (instances) and columns are attributes.
- **Why this matters.** Large data matrices cost a lot of time and space to process. We want to shrink them by finding linear relations among the attributes.
- **The tools for finding those relations:**
  - linear (in)dependence and the **rank** of a matrix;
  - the **null space**, whose dimension counts the linear relations among the attributes.

Along the way the instructor reviewed vector length and **norms** ($`L_1`$, $`L_2`$/Euclidean, $`L_\infty`$), the distance between two points, unit vectors, and **orthogonal/orthonormal vectors**. He then covered **basis and span** of $`\mathbb{R}^2`$ (including the fact that a basis is not unique), set up a $`4\times 10`$ rank exercise, and gave a fully worked null-space example for a $`3\times 3`$ rank-1 matrix.

The session ended with a preview of the next lectures: systems of linear equations, and what to do (optimisation) when a system has no solution.

---

## 2. Topics Covered (in teaching order)

### 2.1 Recap: a matrix as a data representation

- A data matrix has **rows = samples/instances** and **columns = attributes/features**.
  - The instructor noted you could use the reverse convention. This course uses rows = samples.
- **Reactor example.** Each sample records three attributes of a reactor:
  - pressure $`P`$ (in Pa);
  - temperature $`T`$ (in K);
  - density $`D`$.
- There are 500 samples. Illustrative entries ⚠️ (as dictated; only a few values were given):

```math
\begin{array}{c|ccc}
\text{sample} & P & T & D\\ \hline
1 & 100 & 200 & 1000\\
2 & 200 & 250 & 2000\\
\vdots & \vdots & \vdots & \vdots\\
500 & 500 & 300 & 3000
\end{array}
```

- So the data matrix is $`A \in \mathbb{R}^{500\times 3}`$.
- **Motivation.** Running algorithms on all 500 samples costs time and space complexity. To reduce that cost we reduce the **size of the matrix**. To reduce the size, we must find **relations among the attributes**.
- **Adding a fourth attribute (viscosity $`\eta`$).**
  - The matrix becomes $`500\times 4`$.
  - From physics, density depends on pressure and temperature: $`D = f(P, T)`$.
  - So at least one attribute depends on the others. The data can be represented with at most 3 attributes, i.e. $`500\times 3`$ (possibly fewer).
  - A student corrected the instructor's "$`3\times 500`$" to $`500\times 3`$, since rows are samples. The instructor agreed: it is equivalently $`(3\times 500)^T`$.
  - ⚠️ The instructor called this a "linear relationship". Physically $`D = f(P,T)`$ need not be linear, and rank only detects *linear* dependence.

### 2.2 Linear (in)dependence → rank

- **Recall (previous lecture).** Vectors $`v_1,\dots,v_k`$ are **linearly independent** if

```math
c_1 v_1 + c_2 v_2 + \dots + c_k v_k = 0 \implies c_1 = c_2 = \dots = c_k = 0 .
```

  - They are **linearly dependent** if some solution has at least one $`c_i \neq 0`$.
- **Assumption for data sets.** There are many more samples than attributes: $`m`$ (rows) $`>`$ $`n`$ (columns).
- **Definition (rank).** The **rank** of a matrix $`A`$ is the number of linearly independent rows, which equals the number of linearly independent columns.
  - In the $`500\times 4`$ example, one column is expressible in terms of the others. If the remaining 3 columns are independent, $`\mathrm{rank}(A)=3`$.
- **Software.**
  - MATLAB: `rank(A)` returns the rank.
  - Mathematica and Python have equivalents, e.g. `numpy.linalg.matrix_rank(A)`.
  - The output (e.g. 2, 4, 5) is the number of linearly independent attributes.
  - A lab session was announced (see Section 3).
- **What the rank tells you about a data set:**
  1. the size of the **reduced set of variables**;
  2. the number of **independent** attributes, and hence the number of **dependent** ones;
  3. this information is **independent of the size of the data set**, provided all data come from the **same data-generation process**.
- **Practical advice.**
  - For a data set, find the linearly independent and dependent sets of columns, i.e. compute the rank.
  - If the rank is hard to compute for a huge system, find the **null space** instead. Its dimension tells you how many linear relations there are (see Section 2.8).

### 2.3 Vectors and the Euclidean ($`L_2`$) norm

- The instructor briefly recalled vector addition, subtraction and scalar multiplication from the earlier vectors lecture.
- **2-D.** A point $`x = (x_1, x_2)`$ has distance from the origin

```math
d = \|x\|_2 = \sqrt{x_1^2 + x_2^2}.
```

  - (The ASR said "square root of $`x_1`$ plus $`x_2`$ square". The squares are corrected here.)
- **3-D.** For $`x = (x_1,x_2,x_3)`$:

```math
\|x\|_2 = \sqrt{x_1^2 + x_2^2 + x_3^2}.
```

- **$`n`$-D (Euclidean space $`\mathbb{R}^n`$).**

```math
\|x\|_2 = \sqrt{\sum_{i=1}^{n} x_i^2}.
```

  - This is the **Euclidean norm** or **2-norm**, the default notion of length/distance.
  - (The ASR rendered "Euclidean" as "equilibrium".)

### 2.4 Other norms

- **1-norm:**

```math
\|x\|_1 = \sum_{i=1}^{n} |x_i| \qquad (\text{in 2-D: } |x_1| + |x_2|).
```

- **$`\infty`$-norm:**

```math
\|x\|_\infty = \max_{1\le i\le n} |x_i| \qquad (\text{in 2-D: } \max(|x_1|, |x_2|)).
```

- **Student question.** A student asked how $`|x_1|+|x_2|`$ represents a distance, given that the 2-norm is the geometric diagonal.
  - The instructor's answer was only partly recoverable. He said the 2-norm is the natural starting point for geometric distance, which is why he started there.
  - Context for your notes: $`\|x\|_1`$ is the "taxicab" distance along the axes.
- **Lecture slip.** The instructor briefly described $`\|\cdot\|_\infty`$ as "the maximum among the distances between several points". He then said this was his mistake and that he should first define distance between two points.
  - The correct definition is the one above: the largest absolute component of a single vector.
  - $`\|x-y\|_\infty = \max_i |x_i - y_i|`$ is the $`\infty`$-distance between two points.
- General $`L^p`$ spaces (functional analysis) were mentioned but explicitly **not** covered.

### 2.5 Distance between two points

- Take $`A = (x_1, y_1)`$ and $`B = (x_2, y_2)`$. Then

```math
\overrightarrow{AB} = (x_2 - x_1,\; y_2 - y_1),\qquad
d(A,B) = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}.
```

- **In 3-D** (adding $`z_1, z_2`$):

```math
d(A,B) = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2 + (z_2-z_1)^2}.
```

- **General $`n`$-D**, for $`x, y \in \mathbb{R}^n`$:

```math
d(x,y) = \|x - y\|_2 = \sqrt{\sum_{i=1}^{n} (x_i - y_i)^2}.
```

### 2.6 Unit vectors

- **Definition.** A unit vector has length 1. To normalise a nonzero vector $`a`$:

```math
\hat a = \frac{a}{\|a\|_2}.
```

- **Class example** ⚠️ (numbers inferred from the students' answers "three by …"):
  - Take $`a = (3, 4)`$.
  - Its length is $`\|a\|_2 = \sqrt{9+16} = 5`$ ("5 units", not just "5", since it is the length of a vector).
  - Its unit vector is

```math
\hat a = \left(\tfrac{3}{5},\ \tfrac{4}{5}\right).
```

  - (The ASR has "eigen vector" here. From context, the instructor meant *unit vector*.)

### 2.7 Orthogonal and orthonormal vectors

- **Definition (orthogonal).** $`a, b \in \mathbb{R}^n`$ are orthogonal if and only if

```math
a\cdot b = \sum_{i=1}^{n} a_i b_i = 0 .
```

- **Definition (orthonormal).** Orthogonal vectors that each have unit magnitude:

```math
a\cdot b = 0,\quad \|a\|_2 = \|b\|_2 = 1 .
```

- **Note.** Every orthonormal set is orthogonal. The converse is **not** true.

**Worked example** ⚠️ ($`v_2`$ inferred):

- Take

```math
v_1 = \begin{pmatrix}1\\-2\\4\end{pmatrix},\qquad v_2 = \begin{pmatrix}2\\5\\2\end{pmatrix}.
```

- ⚠️ Why $`v_2 = (2,5,2)^T`$: the board dictation sounded like $`(2,5,4)`$. However, the class's squared-length computation was "$`4 + 25 + 4 = 33`$", and $`(2,5,2)`$ also makes the dot product zero, matching the class's "yes, orthogonal". With $`(2,5,4)`$ the dot product would be $`8`$ and the vectors would *not* be orthogonal.
- **Step 1 – orthogonality.**

```math
v_1\cdot v_2 = 1(2) + (-2)(5) + 4(2) = 2 - 10 + 8 = 0 \quad\Rightarrow\quad v_1 \perp v_2 .
```

- **Step 2 – lengths.**

```math
\|v_1\|_2 = \sqrt{1 + 4 + 16} = \sqrt{21},\qquad \|v_2\|_2 = \sqrt{4 + 25 + 4} = \sqrt{33}.
```

- **Step 3 – orthonormal pair.**

```math
u_1 = \frac{v_1}{\|v_1\|_2} = \frac{1}{\sqrt{21}}\begin{pmatrix}1\\-2\\4\end{pmatrix},\qquad
u_2 = \frac{v_2}{\|v_2\|_2} = \frac{1}{\sqrt{33}}\begin{pmatrix}2\\5\\2\end{pmatrix}.
```

### 2.8 Basis, span, and non-uniqueness of a basis

- **Definitions (in $`\mathbb{R}^2`$).**
  - A set of linearly independent vectors is a **basis** if every vector in the space can be written as a linear combination of them.
  - The **span** of $`v_1,\dots,v_k`$ is the set of all linear combinations:

```math
\mathrm{span}\{v_1,\dots,v_k\} = \{c_1v_1 + \dots + c_kv_k : c_i \in \mathbb{R}\}.
```

  - A set whose span is the whole space is a **spanning set**. (The ASR rendered this as "scanning set".)

**Standard basis** $`v_1 = (1,0)^T`$, $`v_2 = (0,1)^T`$:

```math
\begin{pmatrix}3\\5\end{pmatrix} = 3\begin{pmatrix}1\\0\end{pmatrix} + 5\begin{pmatrix}0\\1\end{pmatrix},\qquad
\begin{pmatrix}2\\1\end{pmatrix} = 2\begin{pmatrix}1\\0\end{pmatrix} + 1\begin{pmatrix}0\\1\end{pmatrix}.
```

- So every vector of $`\mathbb{R}^2`$ is a combination of $`v_1, v_2`$, and they form a basis of $`\mathbb{R}^2`$.

**Another basis** $`u_1 = (1,1)^T`$, $`u_2 = (1,-1)^T`$:

- Write $`(2,1)^T = c_1u_1 + c_2u_2`$. This gives the system

```math
c_1 + c_2 = 2,\qquad c_1 - c_2 = 1 .
```

- Solving: adding the equations gives $`2c_1 = 3`$, so $`c_1 = \tfrac32`$ and $`c_2 = \tfrac12`$.
- **Check:**

```math
\tfrac32\begin{pmatrix}1\\1\end{pmatrix} + \tfrac12\begin{pmatrix}1\\-1\end{pmatrix}
= \begin{pmatrix}\tfrac32 + \tfrac12\\[2pt] \tfrac32 - \tfrac12\end{pmatrix} = \begin{pmatrix}2\\1\end{pmatrix}. \checkmark
```

- A student asked how to find the constants. The answer: set up and solve the linear system, as above.
- **Conclusion.** $`\{u_1,u_2\}`$ is also a basis of $`\mathbb{R}^2`$. **A basis is not unique.**
- The instructor linked this to the null space: the underlying question is how many linearly independent vectors you can find.

### 2.9 Rank exercise: a $`4\times 10`$ data matrix (10 attributes)

- The instructor dictated the following columns ⚠️ (noisy; verify against the shared notes):

| column | entries |
|---|---|
| 1 | $`(6, 5, 8, 7)^T`$ ⚠️ |
| 2 | $`(1, 2, 3, 4)^T`$ |
| 3 | $`(9, 4, 17, \,?)^T`$ ⚠️ only three entries were heard |
| 4 | $`(-3, 1, 1, 1)^T`$ |
| 5 | $`(3, -1, -1, -1)^T`$ |
| 6 | $`(14, 4, 12, 17)^T`$ |
| 7 | $`(11, 8, 13, 18)^T`$ |
| 8 | $`(7, 0, 1, 2)^T`$ |
| 9 | $`(2, -3, -4, -5)^T`$ |
| 10 | $`(7, 7, 11, 15)^T`$ |

- **Task.** Find the rank, i.e. the number of linearly independent attributes among the 10.
- The rank was **not computed in class**.
- Observations you can already make:
  - Column 5 $`= -`$Column 4, so these two are linearly dependent.
  - Since there are only 4 rows, $`\mathrm{rank}(A) \le 4`$. At least 6 of the 10 columns must therefore be linear combinations of the others.
  - ⚠️ Speculative: if column 1's last entry was actually 11 (possibly misheard as 7), then column 10 = column 1 + column 2.
- **Follow-up question posed:** how do we identify *which* linear relations exist among the attribute groups? Answer: via the **null space** (continued next lecture).

### 2.10 Null space

- **Setting.** Let $`A`$ be an $`m\times n`$ data matrix with entries $`a_{ij}`$.
- **Definition.** A vector $`\beta = (\beta_1,\dots,\beta_n)^T`$ is in the **null space** of $`A`$ if $`A\beta = \mathbf{0}`$. Row by row this means

```math
\sum_{j=1}^{n} a_{ij}\,\beta_j = 0 \quad\text{for every } i = 1,\dots,m,
```

  or in full,

```math
a_{11}\beta_1 + a_{12}\beta_2 + \dots + a_{1n}\beta_n = 0,\ \ \dots,\ \ a_{m1}\beta_1 + \dots + a_{mn}\beta_n = 0 .
```

- **Interpretation.** Each null-space vector $`\beta`$ is a linear relation among the columns (attributes). The **dimension of the null space** (the nullity) equals the **number of independent linear relations among the attributes**.
- **Rank–nullity theorem.** For $`A\in\mathbb{R}^{m\times n}`$:

```math
\dim \mathrm{Null}(A) = n - \mathrm{rank}(A).
```

  - The ASR rendered this as "one minus rank of the matrix". From context, $`n - \mathrm{rank}`$ is meant.

**Worked example:**

- Take

```math
A = \begin{pmatrix}1 & 2 & 3\\ 2 & 4 & 6\\ 3 & 6 & 9\end{pmatrix}.
```

- $`A`$ is **symmetric** ($`A^T = A`$) and **not skew-symmetric**.
- **Step 1 – set up $`A\beta = 0`$** with $`\beta = (\beta_1,\beta_2,\beta_3)^T`$:

```math
\begin{pmatrix}1 & 2 & 3\\ 2 & 4 & 6\\ 3 & 6 & 9\end{pmatrix}\begin{pmatrix}\beta_1\\ \beta_2\\ \beta_3\end{pmatrix} = \begin{pmatrix}0\\0\\0\end{pmatrix}.
```

- **Step 2 – write the linear system:**

```math
\beta_1 + 2\beta_2 + 3\beta_3 = 0,\quad 2\beta_1 + 4\beta_2 + 6\beta_3 = 0,\quad 3\beta_1 + 6\beta_2 + 9\beta_3 = 0 .
```

  - The 2nd and 3rd equations are $`2\times`$ and $`3\times`$ the first.
  - So only **one** independent equation remains: $`\beta_1 + 2\beta_2 + 3\beta_3 = 0`$.
- **Step 3 – choose free parameters.** One equation cannot fix all three unknowns, so two free parameters are needed. Let $`\beta_2 = s`$ and $`\beta_3 = t`$. Then

```math
\beta_1 = -2s - 3t .
```

- **Step 4 – write the solution in vector form:**

```math
\beta = \begin{pmatrix}-2s - 3t\\ s\\ t\end{pmatrix}
= s\begin{pmatrix}-2\\1\\0\end{pmatrix} + t\begin{pmatrix}-3\\0\\1\end{pmatrix},\qquad s,t\in\mathbb{R}.
```

- **Step 5 – conclusion:**

```math
\mathrm{Null}(A) = \mathrm{span}\left\{\begin{pmatrix}-2\\1\\0\end{pmatrix},\ \begin{pmatrix}-3\\0\\1\end{pmatrix}\right\}.
```

  - Rows (and columns) 2 and 3 are multiples of $`(1,2,3)`$, so $`\mathrm{rank}(A) = 1`$.
  - Then $`\dim\mathrm{Null}(A) = 2 = 3 - 1`$, which is consistent with rank–nullity.
  - In data terms: 3 attributes, only 1 independent, and 2 linear relations among them.
- The instructor said he would revisit this example, including the step-by-step hand solution, later.

### 2.11 Preview: systems of linear equations and optimisation

- A linear system may have:
  - a unique solution;
  - infinitely many solutions;
  - no solution.
- In pure mathematics, "no solution" is simply reported. In data science you cannot stop there: given a data set, you must **find the best (optimal) approximate solution**.
- The next lectures cover:
  - systems of linear equations;
  - then inconsistent/unsolvable systems and the **optimisation** approach to them.

---

## 3. Announcements and Exam/Assignment Notes

- **Nothing was explicitly flagged as exam-important** in the recoverable audio.
- Themes that were stressed repeatedly and are likely to matter:
  - rank = number of linearly independent rows or columns;
  - dimension of the null space = number of linear relations among the attributes ($`n - \mathrm{rank}`$);
  - a basis is not unique;
  - orthonormal $`\Rightarrow`$ orthogonal, but not conversely.
- **Lab class.** Planned for Wednesday, using MATLAB/Mathematica/Python (e.g. computing `rank(A)`).
- **Exercise to attempt.** Compute the rank of the $`4\times 10`$ matrix in Section 2.9, once the exact entries are confirmed from the shared notes.
- **Class notes.** The instructor mentioned that a "cheat sheet" / step-by-step notes file, prepared from his board work, was uploaded and shared. He plans to revise it to add more definitions and theory.

<!-- nav -->
← [Session 3 (2026-12-11)](DSM-205-3_2026-12-11_Santanu-Manna.md) · [All lectures](./) · [Session 5 (2026-12-15)](DSM-205-5_2026-12-15_Parimal-Kar-Santanu-Manna.md) →
<!-- /nav -->
