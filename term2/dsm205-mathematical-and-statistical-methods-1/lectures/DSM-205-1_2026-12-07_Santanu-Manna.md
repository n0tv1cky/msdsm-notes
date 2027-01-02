---
course: DSM 205
date: 2026-12-07
start: 8:15pm
session: "1"
faculty: Santanu Manna
---

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-09)](DSM-205-2_2026-12-09_Santanu-Manna.md) →
<!-- /nav -->

# DSM-205: Mathematical and Statistical Methods for Data Science – 1
## Lecture 1 (2026-12-07): Introduction, Matrices as Data, Types of Matrices, Basic Matrix Algebra
**Instructor:** Dr. Santanu Manna (Associate Professor, Department of Mathematics)

> **About these notes:** They were reconstructed from an imperfect speech-to-text transcript. Mathematical terms garbled by the ASR have been corrected from context. Examples include "Hasenberg" → Hessenberg, "Q symmetric/excuse symmetric" → skew-symmetric, "first matrix/parsity" → sparse matrix/sparsity, and "geometrics/big 0" → zero matrix. Where a matrix entry, dimension or number had to be **inferred**, it is marked with ⚠️.

---

## 1. Overview

This was the first session of DSM-205. The course has two parts: **linear algebra** (about 10 lectures, taught first) and **calculus**. The instructor first explained why matrices matter in data science. Images and datasets can be stored as matrices: rows are samples and columns are attributes. Questions such as "which attributes are redundant?" and "can the matrix be made smaller?" are answered by linear dependence and the **rank** of a matrix. The lecture then covered the basic vocabulary of matrices:

- scalars and vectors
- zero, square, sparse and dense matrices
- diagonal, identity, triangular and Hessenberg matrices

Next came the basic matrix operations:

- equality, addition and subtraction
- scalar multiplication and matrix multiplication (including non-commutativity)
- transpose, symmetric and skew-symmetric matrices
- inverse and determinant (the $`2\times 2`$ case)
- complex matrices: Hermitian, skew-Hermitian, normal and unitary/orthogonal

The session ended by writing a linear system as $`A\mathbf{x}=\mathbf{b}`$ and introducing elementary row operations and the augmented matrix. These lead into the next lecture on row-equivalence, normal form and linear independence.

---

## 2. Topics Covered (in order)

### 2.1 Course outline (linear algebra part)
The planned sequence is:
1. Fundamentals of matrices: types and properties; vectors and special matrices.
2. Matrix algebra and linear systems: addition, multiplication, transpose, inversion, etc.
3. Vector spaces and subspaces; linear transformations and their matrices.
4. **Rank** and its applications, flagged as especially important for data science. This includes the kernel and image of a linear transformation, matrix representation, and the **rank–nullity theorem**.
5. Eigenvalues and eigenvectors.
6. Matrix factorisations, e.g. **LU decomposition**.
7. Solving systems of linear equations by direct methods (Gaussian elimination) and iterative methods.
8. **SVD** (singular value decomposition).

After this, the course moves on to calculus.

**Recommended books** (⚠️ names partly inferred from garbled audio):
- Gilbert Strang, *Linear Algebra and Its Applications*. Described as "one of the best books for this course".
- A book for engineering applications. The name was garbled; possibly Kreyszig, *Advanced Engineering Mathematics*.
- Hoffman & Kunze, *Linear Algebra*, for a more theoretical treatment.

The instructor stressed that the course covers **linear algebra as needed for data science**, not the full abstract theory.

### 2.2 Why linear algebra? Matrices as data
Linear algebra is used in mathematics, physics, computer graphics, statistics, economics, and electrical, mechanical and civil engineering.

In data science it serves three purposes:
1. **Data representation**: storing data as a matrix.
2. **Selection of variables**: deciding which attributes are needed.
3. **Identifying linear relationships**: checking whether rows or columns are linearly dependent or independent.

**Binary image example.** A black-and-white image can be written as a matrix whose entries are $`1`$ (white) or $`0`$ (black). Such matrices are usually **huge**, so operations on them are expensive.

If some rows or columns depend linearly on others, they are redundant. Removing them, or working with a block submatrix, reduces the size of the matrix and the storage (space complexity). This feeds into machine-learning algorithms.

**Grayscale image example.** An 8-bit grayscale image is a matrix $`I = [I_{ij}]`$, where each entry is the intensity of one pixel:

```math
I_{ij} \in \{0, 1, \dots, 255\}
```

Here $`0`$ means black and $`255`$ means white. In the image shown, the values changed gradually from the centre towards the border; the exact matrix shown on the slides is not available.

**Data matrix convention:**
- **Rows** are **samples / observations / data points** (e.g. people, products, images, experiments).
- **Columns** are **attributes / features / variables** (e.g. age, price, pixel value).
- The transposed convention (rows as variables) is also possible. The choice is a matter of convenience.

**Key questions about a data matrix:**
- Are all the attributes relevant or important?
- Are some attributes linearly related to others? If so, how can that relationship be identified?
- Can the size of the matrix be reduced?

All three are answered by **linear dependence** and the **rank of a matrix**. Rank is the number of linearly independent rows or columns, i.e. the number of independent attributes. It will be developed in later lectures. Row and column operations are the tool for exposing these dependencies.

A matrix also represents a **system of linear equations** compactly. Matrices **represent** the data; linear algebra provides the **tools** to understand and manipulate it.

### 2.3 Definition of a matrix
**Definition.** A matrix is a rectangular array of numbers, symbols or expressions arranged in rows and columns. An $`m\times n`$ matrix is written

```math
A = [a_{ij}] = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n}\\ a_{21} & a_{22} & \cdots & a_{2n}\\ \vdots & \vdots & \ddots & \vdots\\ a_{m1} & a_{m2} & \cdots & a_{mn}\end{pmatrix}, \qquad A\in\mathbb{R}^{m\times n}.
```

- $`a_{ij}`$ is the entry in **row $`i`$, column $`j`$**.
- The **order** (size) of $`A`$ is $`m\times n`$.
- In a $`3\times 3`$ matrix, $`a_{23}`$ is the entry in row 2, column 3, and $`a_{22}`$ is the entry in row 2, column 2.

**Example from class.** A $`2\times 3`$ matrix was shown (2 rows, 3 columns). The class read off $`a_{13} = 4`$ and $`a_{21} = 0`$.
⚠️ The full matrix was not readable from the audio; only these two entries were stated.

### 2.4 Scalars and vectors
- A **scalar** is a single number, e.g. $`c = 4`$.
- A **vector** is an ordered list of numbers.
- A **column vector** in $`\mathbb{R}^n`$:

```math
\mathbf{x} = \begin{pmatrix} x_1\\ x_2\\ \vdots\\ x_n\end{pmatrix}
```

- A **row vector**: $`\mathbf{x}^T = (x_1, x_2, \dots, x_n)`$.
- The transpose of a column vector is a row vector, and vice versa.
- A $`1\times 1`$ matrix is identified with a scalar.

### 2.5 Important classes of matrices

**Zero (null) matrix.** Every entry is $`0`$. It is denoted $`O`$ (or $`0`$).

**Square matrix.** The number of rows equals the number of columns, i.e. $`A\in\mathbb{R}^{n\times n}`$. Its **diagonal entries** are $`a_{11}, a_{22}, \dots, a_{nn}`$.

**Sparse vs. dense matrix.**
- A matrix is **sparse** if most of its entries are zero.
- It is **dense** if most of its entries are non-zero.
- The two measures are:

```math
\text{sparsity} = \frac{\text{number of zero entries}}{\text{total number of entries}}, \qquad \text{density} = 1 - \text{sparsity}.
```

- Sparse matrices occur in network data, document–term tables and recommendation systems. In a recommendation system, each user interacts with only a small fraction of the products.

(The transcript at one point said "sparse matrix … same number of rows and columns". That sentence describes a *square* matrix and was an ASR or slide mix-up.)

**Diagonal matrix.** A square matrix $`A=[a_{ij}]`$ is **diagonal** if

```math
a_{ij} = 0 \quad \text{whenever } i \neq j.
```

The diagonal entries themselves may or may not be zero. If all of them are also zero, the diagonal matrix is the zero matrix.

**Identity matrix.** $`I_n`$ is the diagonal matrix with every diagonal entry equal to $`1`$ and every other entry $`0`$. For any compatible matrix $`A`$:

```math
AI = A, \qquad IA = A.
```

**Triangular matrices.** Diagonalisation was described as another important concept in data science, and upper and lower triangular matrices are the two shapes of matrix involved in it. Let $`A=[a_{ij}]`$ be square.
- $`A`$ is **upper triangular** if $`a_{ij}=0`$ for $`i>j`$, i.e. all entries below the diagonal are zero. Examples are $`a_{21}, a_{31}, a_{32}`$ in the $`3\times3`$ case.
- $`A`$ is **lower triangular** if $`a_{ij}=0`$ for $`i<j`$, i.e. all entries above the diagonal are zero.
- The diagonal entries play no role in either definition.

For a triangular matrix, the determinant is the product of the diagonal entries:

```math
\det A = \prod_{i=1}^{n} a_{ii}.
```

**Hessenberg matrices.** Let $`A=[a_{ij}]`$ be square.
- $`A`$ is **upper Hessenberg** if $`a_{ij} = 0`$ for $`i > j+1`$. Everything strictly below the first subdiagonal is zero.
- $`A`$ is **lower Hessenberg** if $`a_{ij} = 0`$ for $`j > i+1`$. Everything strictly above the first superdiagonal is zero.
- The example shown had three forced zeros, which corresponds to a $`4\times 4`$ matrix (⚠️ size inferred). The zeros are at $`(3,1)`$, $`(4,1)`$ and $`(4,2)`$:

```math
H = \begin{pmatrix} * & * & * & *\\ * & * & * & *\\ 0 & * & * & *\\ 0 & 0 & * & *\end{pmatrix}
```

- Hessenberg forms arise in numerical eigenvalue algorithms.

### 2.6 Basic matrix operations

**(a) Equality.** $`A = B`$ if and only if $`A`$ and $`B`$ have the same order and $`a_{ij} = b_{ij}`$ for all $`i,j`$. For $`2\times2`$ matrices this means:

```math
a_{11}=b_{11},\; a_{12}=b_{12},\; a_{21}=b_{21},\; a_{22}=b_{22}.
```

*Worked example* (⚠️ placement of entries inferred). Suppose

```math
\begin{pmatrix} x & 2\\ 3 & y\end{pmatrix} = \begin{pmatrix} 5 & 2\\ 3 & -1\end{pmatrix}.
```

The off-diagonal entries already match ($`2=2`$, $`3=3`$). Equating the diagonal entries gives $`x = 5`$ and $`y = -1`$.

**(b) Addition and subtraction.** These are defined only when $`A`$ and $`B`$ have the **same order**, and they act entry-wise:

```math
(A+B)_{ij} = a_{ij}+b_{ij}, \qquad (A-B)_{ij} = a_{ij}-b_{ij}.
```

**(c) Scalar multiplication.** For a scalar $`\lambda`$, $`(\lambda A)_{ij} = \lambda a_{ij}`$.

*Example:*

```math
A=\begin{pmatrix}1&2\\3&4\end{pmatrix} \;\Rightarrow\; \lambda A = \begin{pmatrix}\lambda & 2\lambda\\ 3\lambda & 4\lambda\end{pmatrix}.
```

**(d) Matrix multiplication.** Let $`A`$ be $`m\times n`$ and $`B`$ be $`n\times p`$; the matrices need not be square. Then $`AB`$ is defined, has order $`m\times p`$, and its entries are

```math
(AB)_{ij} = \sum_{k=1}^{n} a_{ik}\,b_{kj}.
```

**Condition:** the number of columns of the first matrix must equal the number of rows of the second. The "inner" dimensions must match, and the "outer" dimensions give the size of the result:

```math
(m\times \underline{n})\cdot(\underline{n}\times p) = m\times p.
```

*Worked example.* Let

```math
A = \begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}\ (2\times 3), \qquad B=\begin{pmatrix}7&8\\9&10\\11&12\end{pmatrix}\ (3\times 2).
```

The inner dimensions are both $`3`$, so $`AB`$ exists and is $`2\times 2`$. In class only the size was stated; the entries below were computed for these notes (⚠️):

```math
AB = \begin{pmatrix} 1\cdot7+2\cdot9+3\cdot11 & 1\cdot8+2\cdot10+3\cdot12\\ 4\cdot7+5\cdot9+6\cdot11 & 4\cdot8+5\cdot10+6\cdot12\end{pmatrix} = \begin{pmatrix}58 & 64\\ 139 & 154\end{pmatrix}.
```

**(e) Matrix–vector products.**
- If $`A`$ is $`m\times n`$ and $`\mathbf{x}`$ is $`n\times 1`$, then $`A\mathbf{x}`$ is an $`m\times 1`$ column vector.
- If $`\mathbf{r}`$ is $`1\times m`$, then $`\mathbf{r}A`$ is a $`1\times n`$ row vector.

The transcript said "$`m\times m`$" here; this was corrected to the general compatible sizes.

A row vector times a column vector gives a **scalar** (a $`1\times1`$ matrix):

```math
\begin{pmatrix} a & b\end{pmatrix}\begin{pmatrix} c\\ d\end{pmatrix} = ac+bd.
```

A column vector times a row vector gives a **matrix** (the outer product):

```math
\begin{pmatrix} c\\ d\end{pmatrix}\begin{pmatrix} a & b\end{pmatrix} = \begin{pmatrix} ca & cb\\ da & db\end{pmatrix}.
```

Changing the order changes the size and shape of the result.

*Student question:* "Is $`ac+bd`$ also a $`1\times1`$ matrix?" *Answer:* Yes. A $`1\times1`$ matrix is identified with a scalar.

**(f) Properties of matrix multiplication.** Assume the sizes are compatible.
- **Associativity:**

```math
A(BC) = (AB)C
```

- **Left distributivity:**

```math
A(B+C) = AB + AC
```

- **Right distributivity:**

```math
(A+B)C = AC + BC
```

- **Identity:**

```math
AI = IA = A
```

- **Not commutative:** in general $`AB \neq BA`$, even when both products exist. The two products may have different orders, or one may exist while the other does not.

*Example* (⚠️ $`A`$ and $`B`$ inferred from the stated products). Take

```math
A=\begin{pmatrix}1&1\\0&1\end{pmatrix}, \qquad B=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
```

Then

```math
AB = \begin{pmatrix}2&1\\1&1\end{pmatrix}, \qquad BA=\begin{pmatrix}1&1\\1&2\end{pmatrix},
```

so $`AB\neq BA`$.

### 2.7 Transpose
For $`A = [a_{ij}]`$ of order $`m\times n`$, the transpose $`A^T`$ is the $`n\times m`$ matrix obtained by interchanging rows and columns:

```math
(A^T)_{ij} = a_{ji}.
```

*Example:*

```math
A=\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix} \;\Rightarrow\; A^T = \begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}.
```

**Properties:**

```math
(A^T)^T = A, \qquad (A+B)^T = A^T + B^T, \qquad (AB)^T = B^T A^T.
```

The order **reverses** in the transpose of a product.

### 2.8 Symmetric and skew-symmetric matrices
These definitions apply to a **real square** matrix $`A`$.

**Symmetric:** $`A^T = A`$, i.e. $`a_{ij} = a_{ji}`$. The off-diagonal entries mirror each other across the diagonal; the diagonal itself is unrestricted.

*Example* (⚠️ entries inferred from "two three … three five"):

```math
A = \begin{pmatrix}2&3\\3&5\end{pmatrix},\quad A^T = \begin{pmatrix}2&3\\3&5\end{pmatrix} = A.
```

So $`A`$ is symmetric.

**Skew-symmetric:** $`A^T = -A`$, i.e. $`a_{ij} = -a_{ji}`$.

Taking $`i=j`$ gives $`a_{ii} = -a_{ii}`$, so **every diagonal entry must be $`0`$**. The off-diagonal entries can be non-zero. An illustrative example (⚠️ the class example's numbers were not stated):

```math
K = \begin{pmatrix}0&2\\-2&0\end{pmatrix}.
```

**Important result.** Every square matrix $`A`$ can be written as the sum of a symmetric matrix and a skew-symmetric matrix:

```math
A = \underbrace{\tfrac{1}{2}(A + A^T)}_{\text{symmetric}} + \underbrace{\tfrac{1}{2}(A - A^T)}_{\text{skew-symmetric}}.
```

*Check:* $`\left[\tfrac12(A+A^T)\right]^T = \tfrac12(A^T+A)`$, so the first part is symmetric. Also $`\left[\tfrac12(A-A^T)\right]^T = \tfrac12(A^T - A) = -\tfrac12(A-A^T)`$, so the second part is skew-symmetric. (The explicit formula is the standard one; the lecture stated the result.)

### 2.9 Inverse of a matrix
**Definition.** A square matrix $`A`$ ($`n\times n`$) is **invertible** if there exists a matrix $`A^{-1}`$ such that

```math
AA^{-1} = A^{-1}A = I.
```

- A square matrix with **no** inverse is called **singular**.
- An invertible matrix is called **non-singular**.
- When the inverse exists, it is **unique**.
- $`A`$ is invertible if and only if $`\det A \neq 0`$.
- Note that matrix "division" $`I/A`$ or $`1/A`$ is **not** defined. The informal "$`1/A`$" said in class should be read as $`A^{-1}`$.

**General formula:**

```math
A^{-1} = \frac{1}{\det A}\,\mathrm{adj}(A).
```

Here $`\mathrm{adj}(A)`$ is the adjoint (adjugate): the transpose of the cofactor matrix. The adjoint will be covered properly later. If $`\det A = 0`$, the factor $`1/\det A`$ is undefined, so the inverse does not exist.

**$`2\times 2`$ case.** Let

```math
A = \begin{pmatrix} a & b\\ c & d\end{pmatrix}.
```

Its determinant is

```math
\det A = ad - bc.
```

If $`ad-bc\neq 0`$, then

```math
A^{-1} = \frac{1}{ad-bc}\begin{pmatrix} d & -b\\ -c & a\end{pmatrix}.
```

**Worked example.** Let

```math
A = \begin{pmatrix} 2 & 1\\ 1 & 1\end{pmatrix}.
```

- Determinant: $`\det A = 2\cdot1 - 1\cdot1 = 1 \neq 0`$, so the inverse exists.
- Inverse:

```math
A^{-1} = \frac{1}{1}\begin{pmatrix} 1 & -1\\ -1 & 2\end{pmatrix} = \begin{pmatrix} 1 & -1\\ -1 & 2\end{pmatrix}.
```

- Verification:

```math
AA^{-1} = \begin{pmatrix} 2-1 & -2+2\\ 1-1 & -1+2\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix} = I.
```

**Solving matrix equations.** If $`A\mathbf{x} = \mathbf{b}`$ and $`A`$ is invertible, multiply both sides **on the left** by $`A^{-1}`$:

```math
A^{-1}A\mathbf{x} = A^{-1}\mathbf{b} \;\Rightarrow\; I\mathbf{x} = A^{-1}\mathbf{b} \;\Rightarrow\; \mathbf{x} = A^{-1}\mathbf{b}.
```

**Remark** (practical computation): this formula is conceptually important. For large numerical problems, however, computing $`A^{-1}`$ explicitly is often **less stable and less efficient** than using a suitable linear-system solver.

Left and right inverses were mentioned briefly. For a square matrix, if one exists then both exist and they are equal.

**Inverse identities** (assuming the inverses exist):

```math
(AB)^{-1} = B^{-1}A^{-1}, \qquad (A^T)^{-1} = (A^{-1})^T, \qquad (A^{-1})^{-1} = A.
```

As with the transpose, the order reverses for a product.

### 2.10 Complex matrices
For a complex number $`z = a + ib`$ with $`a,b\in\mathbb{R}`$, the conjugate is $`\bar z = a - ib`$.

For a complex matrix $`A`$:
- The **conjugate** $`\bar A`$ replaces each entry by its complex conjugate.
- The **conjugate transpose** (Hermitian transpose) is $`A^H = \bar{A}^T`$.

| Type | Condition | Real analogue |
|---|---|---|
| Hermitian | $`A^H = A`$ | symmetric ($`A^T = A`$) |
| Skew-Hermitian | $`A^H = -A`$ | skew-symmetric ($`A^T=-A`$) |
| Normal | $`A^H A = A A^H`$ | – |
| Unitary | $`A^H A = A A^H = I`$ | orthogonal ($`Q^TQ = QQ^T = I`$) |

For a real matrix, conjugation has no effect, so $`A^H = A^T`$. A real unitary matrix is called **orthogonal**:

```math
Q^T Q = Q Q^T = I.
```

*Example:*

```math
Q = \begin{pmatrix}0&-1\\1&0\end{pmatrix}, \quad Q^TQ = \begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix} = \begin{pmatrix}1&0\\0&1\end{pmatrix} = I.
```

So $`Q`$ is orthogonal; its columns are **orthonormal** vectors. Orthogonality and orthonormality will be explained geometrically in the vector-space lectures.

### 2.11 Linear systems in matrix form
A system of $`m`$ linear equations in $`n`$ unknowns,

```math
\begin{aligned}
a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n &= b_1\\
a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n &= b_2\\
&\;\;\vdots\\
a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n &= b_m
\end{aligned}
```

is written compactly as

```math
A\mathbf{x} = \mathbf{b},
```

with the following sizes:
- $`A\in\mathbb{R}^{m\times n}`$ is the **coefficient matrix**.
- $`\mathbf{x}\in\mathbb{R}^{n}`$ is the unknown vector, of size $`n\times1`$. This was a class question, answered "$`n \times 1`$".
- $`\mathbf{b}\in\mathbb{R}^{m}`$ is the right-hand side, of size $`m\times 1`$.

(The transcript said $`\mathbf{b}\in\mathbb{R}^n`$, which is only correct when $`m=n`$.)

**Geometric view ($`2\times2`$):** each equation is a line in the $`xy`$-plane, and the intersection point of the lines is the solution.

### 2.12 Elementary row operations and the augmented matrix
These are used to test linear dependence and to solve systems. There are three allowed **elementary row operations**:
1. **Interchange** two rows: $`R_i \leftrightarrow R_j`$.
2. **Multiply** a row by a non-zero scalar: $`R_i \to cR_i`$, with $`c\neq 0`$.
3. **Add** a multiple of one row to another: $`R_i \to R_i + cR_j`$.

The **augmented matrix** of $`A\mathbf{x}=\mathbf{b}`$ is $`[A \mid \mathbf{b}]`$. Row operations on $`[A\mid\mathbf{b}]`$ produce an equivalent system with **exactly the same solution set**. Matrices related by row operations are called **row equivalent**.

⚠️ The class example's augmented matrix was read out as the numbers "2, 3, 4, 2, 7, 5, 0", but the exact system could not be reconstructed from the audio.

**Next lecture:** row equivalence and the **normal form** of a matrix. These will be used to identify linear relationships and to count the independent rows and columns (rank).

---

## 3. Exam / Assignment Pointers
No specific exam or assignment was announced. The instructor emphasised the following:
- **Rank** and linear dependence/independence are among the most important concepts of the course for data science, and the motivation for the whole linear-algebra part.
- **Every square matrix is the sum of a symmetric and a skew-symmetric matrix.** This was called a "very, very important result" used in many problems.
- **Matrix multiplication is not commutative.** Know the size rule $`(m\times n)(n\times p) = m\times p`$.
- **Order reversal** in $`(AB)^T = B^TA^T`$ and $`(AB)^{-1} = B^{-1}A^{-1}`$.
- **Invertibility:** $`A`$ is invertible if and only if $`\det A\neq 0`$. Know the $`2\times2`$ inverse formula and how to verify $`AA^{-1}=I`$.
- **Practical note:** use linear solvers rather than explicit inverses for large problems.

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-09)](DSM-205-2_2026-12-09_Santanu-Manna.md) →
<!-- /nav -->
