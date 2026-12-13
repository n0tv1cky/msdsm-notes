---
course: DSM 205
date: 2026-12-09
start: 7:00pm
session: "2"
faculty: Santanu Manna
---

<!-- nav -->
← [Session 1 (2026-12-07)](DSM-205-1_2026-12-07_Santanu-Manna.md) · [All lectures](./) · [Session 3 (2026-12-11)](DSM-205-3_2026-12-11_Santanu-Manna.md) →
<!-- /nav -->

# DSM-205 — Mathematical and Statistical Methods for Data Science 1

**Session:** DSM-205-2, 2026-12-09
**Instructor:** Santanu Manna

---

## 1. Overview

This session continued the matrix fundamentals from the previous lecture. It covered:

- the three **elementary row and column operations**;
- **determinants**: the $`2\times 2`$ formula, cofactor expansion for $`3\times 3`$, and the main properties, including the derivation of $`\det(A^{-1}) = 1/\det A`$;
- **minors, cofactors and the adjoint (adjugate)**, with their properties, and the inverse formula $`A^{-1} = \mathrm{adj}(A)/\det A`$;
- **systems of linear equations** $`A\mathbf{x}=\mathbf{b}`$ and **Cramer's rule**, with a full $`3\times 3`$ worked example;
- **complex matrices**: conjugate transpose, Hermitian, skew-Hermitian and unitary matrices;
- the **trace** of a matrix and its properties;
- a review of **vectors**, as preparation for vector norms and vector spaces in upcoming lectures. This covered addition, subtraction, scalar multiplication, components, unit vectors and the standard basis, the dot product with the angle formula and orthogonality, and the cross product via the right-hand rule.

The session ended with a homework assignment on minors, cofactors, adjoints and inverses.

---

## 2. Topics covered (in order taught)

### 2.1 Recap: augmented matrix

- Writing a matrix $`A`$ alongside another block on its right gives an **augmented matrix**.
- For example, $`[\,A \mid I_n\,]`$ is an augmented matrix. It is used when computing inverses.
- For a system $`A\mathbf{x}=\mathbf{b}`$, the augmented matrix is $`[\,A \mid \mathbf{b}\,]`$.

### 2.2 Elementary row and column operations

There are three elementary operations. They can be applied to rows (shown here) or, analogously, to columns.

1. **Interchange two rows:** $`R_i \leftrightarrow R_j`$. Example: swap row 2 and row 3.
2. **Multiply a row by a non-zero scalar:** $`R_i \to kR_i`$, with $`k \neq 0`$.
3. **Add a multiple of one row to another:** $`R_i \to R_i + kR_j`$.

**Notation.** Books write the third operation either as $`R_3 \to R_3 - 2R_1`$ or as $`R_3 = R_3 - 2R_1`$. Both mean the same thing. The row written first is the one being replaced.

**Worked example.** The first row was garbled in the audio ("1 2 1 1 1"). It is inferred as $`(1,1,1)`$ from the instructor's later remarks ("here 1 1 1 is there").

```math
A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 2 & 2 & 2 \end{pmatrix}
\xrightarrow{\;R_3 \to R_3 - 2R_1\;}
\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 0 & 0 & 0 \end{pmatrix}
```

- The instructor first said $`R_2 - 2R_1`$, then corrected it to $`R_3 - 2R_1`$.
- The reason: row 3 $`(2,2,2)`$ is exactly $`2\times`$ row 1 $`(1,1,1)`$, so this operation produces a zero row.

### 2.3 Determinants

**Notation:** $`\det(A)`$ or $`|A|`$. The determinant is defined only for **square** matrices.

**$`2\times 2`$ case:**

```math
\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc
```

**$`3\times 3`$ case (cofactor expansion along the first row):**

```math
A=\begin{pmatrix} a_{11} & a_{12} & a_{13}\\ a_{21} & a_{22} & a_{23}\\ a_{31} & a_{32} & a_{33}\end{pmatrix}
```

```math
\det A = a_{11}\,(a_{22}a_{33}-a_{23}a_{32}) \;-\; a_{12}\,(a_{21}a_{33}-a_{23}a_{31}) \;+\; a_{13}\,(a_{21}a_{32}-a_{22}a_{31})
```

- Each first-row entry multiplies the $`2\times 2`$ "block" left after deleting that entry's row and column.
- The signs alternate $`+,-,+`$.
- The instructor also described a diagonal-product ("follow the diagonals") method in which all terms are written with $`+`$. This appears to be the rule of Sarrus, which works only for $`3\times 3`$ matrices. For reference, Sarrus' rule is:

```math
\det A = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31} - a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33}
```

### 2.4 Properties of determinants

Let $`A, B`$ be $`n\times n`$ matrices and $`k`$ a scalar.

1. $`\det(I_n) = 1`$.
2. Interchanging two rows (or two columns) changes the sign of the determinant. Example: if $`\det A = 5`$, swapping two rows gives $`-5`$.
3. **Linearity in each row** (with the other rows held fixed):

```math
\det\begin{pmatrix} \mathbf{r}_1 + \mathbf{s}_1 \\ \mathbf{r}_2 \\ \vdots \\ \mathbf{r}_n\end{pmatrix}
= \det\begin{pmatrix} \mathbf{r}_1 \\ \mathbf{r}_2 \\ \vdots \\ \mathbf{r}_n\end{pmatrix}
+ \det\begin{pmatrix} \mathbf{s}_1 \\ \mathbf{r}_2 \\ \vdots \\ \mathbf{r}_n\end{pmatrix}
```

4. Multiplying one row by $`k`$ multiplies the determinant by $`k`$.
5. If two rows (or two columns) are equal, then $`\det A = 0`$.
   - Example: multiplying row 1 of the earlier matrix by 2 gives rows $`(2,2,2),(1,2,3),(2,2,2)`$.
   - Rows 1 and 3 are now identical, so the determinant is $`0`$ with no further computation.
6. For a **triangular** matrix (upper or lower), the determinant is the product of the diagonal entries: $`\det A = \prod_{i=1}^n a_{ii}`$.
7. **Singular vs non-singular** (flagged as very important):
   - $`A`$ is singular $`\iff \det A = 0`$.
   - $`A`$ is non-singular $`\iff \det A \neq 0`$.
   - $`A^{-1}`$ exists only when $`A`$ is non-singular.
8. $`\det(AB) = \det(A)\,\det(B)`$. The instructor refers to this as "property 9", so his slide numbering differs slightly from this list.
9. $`\det(A^T) = \det(A)`$.
10. If $`A`$ is invertible, then

```math
\det(A^{-1}) = \frac{1}{\det A}
```

**Proof (as given in class).** Assume $`A`$ is invertible, so $`AA^{-1} = I_n`$. Take determinants of both sides and use $`\det(AB) = \det A \det B`$ together with $`\det I_n = 1`$:

```math
\det(A)\,\det(A^{-1}) = \det(AA^{-1}) = \det(I_n) = 1
```

Since $`\det A \neq 0`$, dividing both sides by $`\det A`$ gives $`\det(A^{-1}) = 1/\det A`$.

### 2.5 Minors and cofactors

The instructor described these as very important for inverses and for later topics (he mentioned eigen-related processes).

Let $`A = [a_{ij}]`$ be an $`n\times n`$ matrix.

- **Minor** $`M_{ij}`$: the determinant of the $`(n-1)\times(n-1)`$ matrix obtained by deleting row $`i`$ and column $`j`$ of $`A`$.
- **Cofactor** $`C_{ij}`$:

```math
C_{ij} = (-1)^{i+j} M_{ij}
```

**Sign pattern.** For position $`(1,1)`$, $`(-1)^{1+1} = (-1)^2 = +1`$. The signs then alternate along rows and columns:

```math
\begin{pmatrix} + & - & + \\ - & + & - \\ + & - & + \end{pmatrix}
```

**Example.** Take

```math
A=\begin{pmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3\end{pmatrix}
```

Deleting row 1 and column 1 gives the minor of $`a_1`$:

```math
M_{11} = \det\begin{pmatrix} b_2 & b_3 \\ c_2 & c_3\end{pmatrix} = b_2c_3 - b_3c_2
```

For $`A = \begin{pmatrix} a&b&c\\ d&e&f\\ g&h&i\end{pmatrix}`$, the first-row expansion written with cofactors is

```math
\det A = a\,C_{11} + b\,C_{12} + c\,C_{13} = a(ei - fh) - b(di - fg) + c(dh - eg)
```

### 2.6 Adjoint (adjugate)

**Definition.** The adjoint (or adjugate) of a square matrix $`A`$ is the **transpose of its cofactor matrix**:

```math
\mathrm{adj}(A) = \big[C_{ij}\big]^T = \big[(-1)^{i+j}M_{ij}\big]^T
```

**Worked example ($`2\times 2`$).** The ASR was garbled here; the steps below are reconstructed and standard. Let

```math
A = \begin{pmatrix} a & b \\ c & d\end{pmatrix}
```

- Minors: $`M_{11}=d`$, $`M_{12}=c`$, $`M_{21}=b`$, $`M_{22}=a`$.
- Applying the signs $`\begin{pmatrix}+&-\\-&+\end{pmatrix}`$ gives the cofactor matrix:

```math
C = \begin{pmatrix} d & -c \\ -b & a\end{pmatrix}
```

- Taking the transpose gives the adjoint:

```math
\mathrm{adj}(A) = C^T = \begin{pmatrix} d & -b \\ -c & a\end{pmatrix}
```

**Properties of the adjoint.** Let $`A, B`$ be $`n\times n`$ matrices and $`k`$ a scalar.

1. $`A\,\mathrm{adj}(A) = \mathrm{adj}(A)\,A = \det(A)\, I_n`$.
2. $`\mathrm{adj}(\mathbf{0}) = \mathbf{0}`$ for $`n > 1`$. The audio said "for $`i`$ greater than $`m`$ 1"; $`n>1`$ is inferred.
3. $`\mathrm{adj}(I_n) = I_n`$.
4. $`\mathrm{adj}(kA) = k^{\,n-1}\mathrm{adj}(A)`$.
5. $`\mathrm{adj}(A^T) = \big(\mathrm{adj}A\big)^T`$.
6. $`\det\big(\mathrm{adj}A\big) = (\det A)^{\,n-1}`$.
7. If $`A`$ is invertible, then $`\mathrm{adj}(A) = \det(A)\,A^{-1}`$. The audio was garbled ("determinant of A is equal to determinant of A into A inverse"); this standard property is the inferred intent.
8. $`\mathrm{adj}(AB) = \mathrm{adj}(B)\,\mathrm{adj}(A)`$. Note the reversed order, as with inverses.

### 2.7 Inverse via the adjoint

**Assumption:** $`A`$ is square and $`\det A \neq 0`$. Then

```math
A^{-1} = \frac{1}{\det A}\,\mathrm{adj}(A)
```

- The instructor said "determinant of A into adjoint of A". The correct formula, as written above, *divides* by $`\det A`$.
- This follows directly from property 1: $`A\,\mathrm{adj}(A) = \det(A)\,I_n`$.
- **Key fact:** a square matrix is invertible **if and only if** $`\det A \neq 0`$, i.e. it is non-singular.
- For the $`2\times 2`$ case:

```math
\begin{pmatrix} a&b\\c&d\end{pmatrix}^{-1} = \frac{1}{ad-bc}\begin{pmatrix} d&-b\\-c&a\end{pmatrix}, \qquad ad-bc\neq 0
```

### 2.8 Systems of linear equations and Cramer's rule

**Course logistics.**

- Methods for large systems will be covered in lab or practical sessions.
- The instructor emphasised choosing methods that keep error low.
- He described Cramer's rule as the fundamental concept behind these methods.

**Setup.**

```math
A\mathbf{x} = \mathbf{b}, \quad A = [a_{ij}] \in \mathbb{R}^{n\times n}, \quad \mathbf{x} = (x_1,\dots,x_n)^T, \quad \mathbf{b} = (b_1,\dots,b_n)^T
```

If $`\det A \neq 0`$, the system has a **unique solution**. The instructor said unique, finite and infinite solution cases will be discussed later.

**Cramer's rule.** Let $`A_j`$ be the matrix obtained from $`A`$ by replacing its $`j`$-th column with $`\mathbf{b}`$. Then

```math
x_j = \frac{\det(A_j)}{\det(A)}, \qquad j = 1,\dots,n
```

For three unknowns $`(x,y,z)`$:

- $`A_1`$: $`\mathbf{b}`$ in column 1, followed by the $`y`$- and $`z`$-columns.
- $`A_2`$: the $`x`$-column, then $`\mathbf{b}`$, then the $`z`$-column.
- $`A_3`$: the $`x`$- and $`y`$-columns, then $`\mathbf{b}`$.

**Worked example.** The coefficient entries were read from garbled audio. They were inferred and then verified against the stated $`\det A = 5`$ and the stated solution $`(4,-2,3)`$.

```math
\begin{aligned}
x + y + z &= 5\\
x - 2y - 3z &= -1\\
2x + y - z &= 3
\end{aligned}
\qquad
A = \begin{pmatrix} 1&1&1\\ 1&-2&-3\\ 2&1&-1\end{pmatrix},\quad
\mathbf{b} = \begin{pmatrix}5\\-1\\3\end{pmatrix}
```

*Step 1: $`\det A`$.*

```math
\det A = 1\big((-2)(-1)-(-3)(1)\big) - 1\big((1)(-1)-(-3)(2)\big) + 1\big((1)(1)-(-2)(2)\big) = 5 - 5 + 5 = 5 \neq 0
```

*Step 2: $`\det A_1`$ (replace column 1 by $`\mathbf{b}`$).*

```math
\det\begin{pmatrix} 5&1&1\\ -1&-2&-3\\ 3&1&-1\end{pmatrix} = 5(2+3) - 1(1+9) + 1(-1+6) = 25 - 10 + 5 = 20
```

*Step 3: $`\det A_2`$ (replace column 2 by $`\mathbf{b}`$).*

```math
\det\begin{pmatrix} 1&5&1\\ 1&-1&-3\\ 2&3&-1\end{pmatrix} = 1(1+9) - 5(-1+6) + 1(3+2) = 10 - 25 + 5 = -10
```

*Step 4: $`\det A_3`$ (replace column 3 by $`\mathbf{b}`$).*

```math
\det\begin{pmatrix} 1&1&5\\ 1&-2&-1\\ 2&1&3\end{pmatrix} = 1(-6+1) - 1(3+2) + 5(1+4) = -5 - 5 + 25 = 15
```

*Step 5: apply Cramer's rule.*

```math
x = \frac{20}{5} = 4,\qquad y = \frac{-10}{5} = -2,\qquad z = \frac{15}{5} = 3
```

*Check:*

- $`4 - 2 + 3 = 5`$ ✓
- $`4 + 4 - 9 = -1`$ ✓
- $`8 - 2 - 3 = 3`$ ✓

The system has a unique solution.

### 2.9 Complex matrices: Hermitian, skew-Hermitian, unitary

**Complex numbers.** A complex number is $`z = a + ib`$, and its conjugate is $`\bar z = a - ib`$.

**Conjugate transpose.** Denoted $`A^*`$ or $`A^H`$:

```math
A^* = A^H = \big(\bar A\big)^T
```

Here $`\bar A`$ means conjugating every entry of $`A`$.

The complex analogues of symmetric matrices are:

| Type | Definition | Real analogue |
|---|---|---|
| Hermitian | $`A^* = A`$ | symmetric, $`A^T = A`$ |
| Skew-Hermitian | $`A^* = -A`$ | skew-symmetric, $`A^T = -A`$ |
| Unitary | $`A^*A = AA^* = I`$, i.e. $`A^{-1} = A^*`$ | orthogonal, $`A^{-1} = A^T`$ |

**Worked example.** The matrix was inferred from the audio ("1, plus $`i`$, 2 minus $`i`$, minus 1").

```math
A = \begin{pmatrix} 1 & 2+i \\ 2-i & -1\end{pmatrix}
\;\Rightarrow\;
\bar A = \begin{pmatrix} 1 & 2-i \\ 2+i & -1\end{pmatrix}
\;\Rightarrow\;
A^* = \bar A^T = \begin{pmatrix} 1 & 2+i \\ 2-i & -1\end{pmatrix} = A
```

Since $`A^* = A`$, the matrix $`A`$ is **Hermitian**. Note that the diagonal entries of a Hermitian matrix are always real.

### 2.10 Trace of a matrix

**Definition.** For a square matrix $`A`$, the trace is the sum of the diagonal entries:

```math
\mathrm{tr}(A) = \sum_{i=1}^n a_{ii}
```

**Example.** For a matrix with diagonal entries $`1, 2, 0`$, the trace is $`\mathrm{tr}(A) = 1 + 2 + 0 = 3`$. The rest of the matrix was not read out.

**Properties:**

- $`\mathrm{tr}(A) = \mathrm{tr}(A^T)`$
- $`\mathrm{tr}(A+B) = \mathrm{tr}(A) + \mathrm{tr}(B)`$
- $`\mathrm{tr}(kA) = k\,\mathrm{tr}(A)`$
- $`\mathrm{tr}(AB) = \mathrm{tr}(BA)`$, whenever both products are defined.

### 2.11 Review of vectors (preparation for vector norms)

**What a vector is.** A vector is a quantity with **magnitude and direction**. Example: a car moving in a given direction at some speed. In linear algebra, a vector of length $`n`$ is an ordered $`n`$-tuple, or equivalently an $`n\times 1`$ column matrix.

**Addition.**

- **Triangle law:** for triangle $`ABC`$, $`\vec{AB} + \vec{BC} = \vec{AC}`$.
- **Parallelogram view:** copying $`\mathbf{u}`$ and $`\mathbf{v}`$ to form a parallelogram shows that $`\mathbf{u}+\mathbf{v} = \mathbf{v}+\mathbf{u}`$. The sum is the same either way.

**Scalar multiplication.** $`k\mathbf{u}`$ scales the length by $`|k|`$. For $`k>0`$ the direction is unchanged; for example, $`2\mathbf{u}`$ is twice as long as $`\mathbf{u}`$ and points the same way. If $`k<0`$, the direction reverses.

**Subtraction.** $`\mathbf{u} - \mathbf{v} = \mathbf{u} + (-\mathbf{v})`$, where $`-\mathbf{v}`$ has the same length as $`\mathbf{v}`$ and the opposite direction.

**Components.**

- In 2D: $`\mathbf{u} = (u_1, u_2)`$.
- In 3D: $`\mathbf{u} = (u_1,u_2,u_3)`$, drawn as an arrow from the origin to that point.

**Unit vectors and standard basis.** A unit vector has magnitude 1. The standard basis of $`\mathbb{R}^3`$ is:

```math
\hat{i} = (1,0,0),\quad \hat{j} = (0,1,0),\quad \hat{k} = (0,0,1)
```

These lie along the $`x`$, $`y`$ and $`z`$ axes respectively. Any 3D vector can be written as $`\mathbf{a} = a_1\hat i + a_2\hat j + a_3\hat k`$. A more formal treatment of "basis" will come with vector spaces.

**Dot (scalar) product.** For $`\mathbf{a} = a_1\hat i + a_2\hat j + a_3\hat k`$ and $`\mathbf{b} = b_1\hat i + b_2\hat j + b_3\hat k`$:

```math
\mathbf{a}\cdot\mathbf{b} = a_1b_1 + a_2b_2 + a_3b_3 = |\mathbf{a}|\,|\mathbf{b}|\cos\theta
```

Here $`\theta`$ is the angle between the vectors.

- Two vectors give a **scalar**.
- The angle between them is

```math
\cos\theta = \frac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{a}|\,|\mathbf{b}|}
```

- **Orthogonality:** if $`\theta = \pi/2`$ ($`90^\circ`$), then $`\cos\theta = 0`$, so $`\mathbf{a}\cdot\mathbf{b} = 0`$. Conversely, $`\mathbf{a}\cdot\mathbf{b}=0`$ for non-zero vectors means they are **orthogonal**.

**Cross (vector) product.**

- $`\mathbf{a}\times\mathbf{b}`$ is a **vector**.
- Its direction is **perpendicular to the plane** containing $`\mathbf{a}`$ and $`\mathbf{b}`$, given by the **right-hand rule**: fingers along $`\mathbf{a}`$, curl towards $`\mathbf{b}`$, and the thumb points along $`\mathbf{a}\times\mathbf{b}`$.
- The instructor gave no formula in class; the standard formula is added here for reference:

```math
\mathbf{a}\times\mathbf{b} = \det\begin{pmatrix}\hat i & \hat j & \hat k\\ a_1&a_2&a_3\\ b_1&b_2&b_3\end{pmatrix}, \qquad |\mathbf{a}\times\mathbf{b}| = |\mathbf{a}||\mathbf{b}|\sin\theta
```

The instructor will share a document listing vector properties and will give a dot and cross product example to solve.

---

## 3. Exam, assignment and logistics notes

**Flagged as important in class:**

- Singular $`\iff \det A = 0`$.
- An inverse exists only for non-singular matrices.
- Minors and cofactors.
- Adjoint-based inverse: $`A^{-1} = \mathrm{adj}(A)/\det A`$.

**Homework (solutions to be discussed next lecture).**

**Problem 1.** Let

```math
A = \begin{pmatrix} 1 & 2 & 3\\ 2 & 5 & 7\\ 1 & 3 & 5\end{pmatrix}
```

1. Find all minors and cofactors of $`A`$.
2. Find $`\mathrm{adj}(A)`$.
3. Verify that $`A\,\mathrm{adj}(A) = \det(A)\, I_3`$.
4. Determine $`A^{-1}`$.
5. Compute $`A A^{-1}`$. The expected result is $`I_3`$.

*Self-check (not given in class):* expanding along row 1 gives $`\det A = 1(25-21) - 2(10-7) + 3(6-5) = 1`$.

**Problem 2.**

- The matrix was dictated as "1 $`a`$ 1 $`a`$ 1 $`a`$ …", which is ambiguous in the audio.
- The instructor said it is the same kind of problem as Problem 1 with one arbitrary number $`a \in \mathbb{R}`$. Confirm the exact matrix with the instructor or the shared material.
- Tasks:
  1. Determine the values of $`a`$ for which $`A^{-1}`$ exists, i.e. $`\det A \neq 0`$.
  2. Calculate $`\det A`$ and $`\mathrm{adj}(A)`$.
  3. Find $`A^{-1}`$.
- *Possible interpretation (inferred):* if $`A = \begin{pmatrix}1&a&a\\a&1&a\\a&a&1\end{pmatrix}`$, then $`\det A = (1-a)^2(1+2a)`$, so $`A^{-1}`$ exists for $`a \neq 1`$ and $`a \neq -\tfrac12`$.
- Beware: the literal reading $`\begin{pmatrix}1&a&1\\a&1&a\\1&a&1\end{pmatrix}`$ has two equal rows, so it is singular for every $`a`$.

**Optional extra practice.** Repeat Problem 1's steps on a $`4\times 4`$ matrix of your choice.

**Upcoming:**

- A tutorial problem set will follow after these two problems are reviewed.
- **Next lecture:** finish the fundamentals, then start **vector norms** and **vector spaces**.
- **Lab and practical sessions:** numerical methods for large linear systems.

**Materials:** the instructor will share the lecture videos (both a clean version and the annotated one) and a document with the vector properties.

<!-- nav -->
← [Session 1 (2026-12-07)](DSM-205-1_2026-12-07_Santanu-Manna.md) · [All lectures](./) · [Session 3 (2026-12-11)](DSM-205-3_2026-12-11_Santanu-Manna.md) →
<!-- /nav -->
