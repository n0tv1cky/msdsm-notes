---
course: DSM 205
date: 2026-12-11
start: 7:00 pm
session: "3"
faculty: Santanu Manna
---

<!-- nav -->
← [Session 2 (2026-12-09)](DSM-205-2_2026-12-09_Santanu-Manna.md) · [All lectures](./) · [Session 4 (2026-12-14)](DSM-205-4_2026-12-14_Parimal-Kar-Santanu-Manna.md) →
<!-- /nav -->

# DSM-205: Vector Spaces, Span, and Linear Independence

**Session:** DSM-205-3, 2026-12-11. **Instructor:** Santanu Manna

---

## 1. Overview

The session opened with a review of two homework problems from the previous class on determinants, cofactors, adjoints and inverses. One matrix has an identical first and third row, so it is singular for every value of the parameter $`a`$. The other has determinant $`1`$, so its inverse equals its adjoint.

The instructor then recapped vectors and scalars: magnitude, direction, and the dot product formula $`\mathbf{a}\cdot\mathbf{b} = |\mathbf{a}||\mathbf{b}|\cos\theta`$, including a derivation using angles measured from the $`x`$-axis.

The main part of the lecture introduced:
- vector spaces over the field $`\mathbb{R}`$ and their axioms,
- the abelian-group definition of a vector space,
- vector subspaces, with examples and a non-example,
- linear combinations, with a worked numerical example,
- the span of a set of vectors and the idea of a basis (introduced informally),
- linear dependence and independence, with a worked example in $`\mathbb{R}^3`$.

The next lecture will cover the basis of a vector space and then systems of linear equations.

---

## 2. Topics Covered (in order)

### 2.1 Homework review: determinant, adjoint, inverse

**Problem 2: a matrix with parameter $`a`$.** The question was to find the values of $`a`$ for which $`A^{-1}`$ exists, then compute $`\det A`$, $`\mathrm{adj} A`$ and $`A^{-1}`$.

The transcript gives the first row as $`(1, a, 1)`$ and the third row as $`(1, a, 1)`$. The second row starts with $`a, 1, \dots`$, but its third entry is not recoverable from the audio, so it is written as $`\ast`$ below:

```math
A = \begin{pmatrix} 1 & a & 1 \\ a & 1 & \ast \\ 1 & a & 1 \end{pmatrix}
```

- **Fact used:** if two rows of a square matrix are identical, then $`\det A = 0`$.
- Rows 1 and 3 are identical, so $`\det A = 0`$ for **every** value of $`a`$.
- Therefore $`A^{-1}`$ **never exists**.
- Because no valid value of $`a`$ exists, the follow-up parts (cofactors, adjoint, $`A^{-1}`$) cannot be completed. The adjoint can be formed symbolically, but $`A^{-1} = \frac{1}{\det A}\mathrm{adj}A`$ is undefined.

**Problem 1: a numeric $`3\times 3`$ matrix.**
- The matrix entries were only partly audible: "1, 2, 3, 2, 5, 3, 5 …". The full matrix and the cofactor matrix cannot be reliably reconstructed from the transcript, so check your own copy of the problem.
- Confirmed in class:
  - $`\det A = 1`$.
  - The cofactor matrix $`C`$ was computed. Its first entry is $`4`$. The remaining entries are garbled in the audio.
  - $`\mathrm{adj} A = C^{T}`$.
  - Since $`\det A = 1`$:

```math
A^{-1} = \frac{1}{\det A}\,\mathrm{adj}A = \mathrm{adj}A = C^{T}
```
  - Verification:

```math
A A^{-1} = A^{-1}A = I_3
```
    This held in class.

**Lab note:** In the lab or tutorial, students will write code to compute cofactors, the adjoint and the inverse for large matrices ($`100\times 100`$, $`200\times 200`$, or even $`1000\times 1000`$).

### 2.2 Notation questions raised by a student

**The superscript $`T`$ in the shared notes.** It always means **transpose**. Writing a vector as a transposed row is a compact way of writing a column vector:

```math
\alpha\mathbf{u} = (\alpha u_1, \alpha u_2, \dots, \alpha u_n)^{T}
```

The entries are separated by commas, not plus signs.

**The symbol $`\|\cdot\|_2`$.** This is the **2-norm** (Euclidean norm). The instructor deferred its definition until after vector spaces and bases. For reference, the standard definition (not yet covered in class) is:

```math
\|\mathbf{x}\|_2 = \sqrt{x_1^2 + x_2^2 + \cdots + x_n^2}
```

### 2.3 Recap: vectors and scalars

**Vector:** a quantity with both magnitude and direction. For $`\mathbf{v} = (v_x, v_y)`$:
- **Magnitude** (the length of the vector):

```math
|\mathbf{v}| = \sqrt{v_x^2 + v_y^2}
```
- **Direction**, given as an angle $`\phi`$ measured from the $`x`$-axis:

```math
\phi = \tan^{-1}\!\left(\frac{v_y}{v_x}\right)
```
  These formulas were written on the board but are inferred here from context.
- Examples: force, velocity, momentum, displacement.

**Scalar:** a quantity with magnitude only, and no direction.
- Examples: energy, temperature, power.

**Scalar times vector:** multiplying a vector by a scalar stretches or shrinks its length. A negative scalar also reverses its direction.

**Two kinds of vector multiplication:**
1. **Scalar (dot) product:** $`\mathbf{a}\cdot\mathbf{b}`$. The result is a scalar.
2. **Vector (cross) product:** $`\mathbf{a}\times\mathbf{b}`$. The result is a vector.

### 2.4 The dot product and the angle between vectors

**Properties.** The dot product is commutative:

```math
\mathbf{a}\cdot\mathbf{b} = \mathbf{b}\cdot\mathbf{a}
```

If $`\theta`$ is the angle between $`\mathbf{a}`$ and $`\mathbf{b}`$, then:

```math
c = \mathbf{a}\cdot\mathbf{b} = |\mathbf{a}|\,|\mathbf{b}|\cos\theta
```

**Extreme values:**
- When $`\theta = 0`$, $`\cos 0 = 1`$, so $`c = |\mathbf{a}||\mathbf{b}|`$. This is the **maximum** value.
- When $`\theta = 90^\circ`$, $`c = 0`$. The vectors are orthogonal.
- **Correction to what was said in class:** the instructor described $`\theta = 90^\circ`$ as giving the "minimum". Strictly, the minimum value $`-|\mathbf{a}||\mathbf{b}|`$ occurs at $`\theta = 180^\circ`$. At $`90^\circ`$ the dot product is zero, which is its minimum *magnitude*.

**Derivation using angles from the $`x`$-axis.** Let $`\mathbf{a}`$ make angle $`\alpha`$ with the $`x`$-axis and $`\mathbf{b}`$ make angle $`\beta`$, so the angle between them is $`\phi = \alpha - \beta`$. Write $`a = |\mathbf{a}|`$ and $`b = |\mathbf{b}|`$. Then:

```math
\mathbf{a} = (a\cos\alpha,\ a\sin\alpha), \qquad \mathbf{b} = (b\cos\beta,\ b\sin\beta)
```

The proof proceeds in four steps:

1. Write the dot product in components:

```math
\mathbf{a}\cdot\mathbf{b} = a_x b_x + a_y b_y
```
2. Substitute the components:

```math
\mathbf{a}\cdot\mathbf{b} = (a\cos\alpha)(b\cos\beta) + (a\sin\alpha)(b\sin\beta)
```
3. Factor out $`ab`$ and apply the identity $`\cos(\alpha-\beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta`$:

```math
\mathbf{a}\cdot\mathbf{b} = ab\,(\cos\alpha\cos\beta + \sin\alpha\sin\beta) = ab\cos(\alpha - \beta)
```
4. Since $`\alpha - \beta = \phi`$:

```math
\mathbf{a}\cdot\mathbf{b} = ab\cos\phi
```

**Conclusion:** the formula does not change when the angle is computed as a difference of angles measured from a common axis.

### 2.5 Vector space

**Intuition.** A "space" is a structure: a set of objects (numbers or data) together with algebraic operations that relate them. It is written $`(V, +, \cdot)`$ over a field $`F`$. Here $`F = \mathbb{R}`$, and only real spaces are considered for now.

The instructor's analogy: a structure needs a base to stand on, and the **field** is that base.

**The two operations:**
- **$`+`$ (vector addition):** takes two vectors and returns a vector. Subtraction is simply adding a negative.
- **$`\cdot`$ (scalar multiplication):** takes one scalar $`\alpha \in F`$ and one vector and returns a vector.

**Axioms.** Let $`\mathbf{a}, \mathbf{b}, \mathbf{c} \in \mathbb{R}^n`$ and $`\alpha, \beta \in \mathbb{R}`$.

| # | Property | Statement |
|---|---|---|
| 1 | Closure under addition | $`\mathbf{a} + \mathbf{b} \in \mathbb{R}^n`$ |
| 2 | Closure under scalar multiplication | $`\alpha\mathbf{a} \in \mathbb{R}^n`$ |
| 3 | Commutativity of addition | $`\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}`$ |
| 4 | Associativity of addition | $`(\mathbf{a}+\mathbf{b})+\mathbf{c} = \mathbf{a}+(\mathbf{b}+\mathbf{c})`$ |
| 5 | Additive identity | there exists $`\mathbf{0}\in\mathbb{R}^n`$ with $`\mathbf{a}+\mathbf{0} = \mathbf{a}`$ |
| 6 | Additive inverse | for every $`\mathbf{a}\in\mathbb{R}^n`$ there exists $`-\mathbf{a}\in\mathbb{R}^n`$ with $`\mathbf{a} + (-\mathbf{a}) = \mathbf{0}`$ |
| 7 | Scalar identity | $`1\cdot\mathbf{a} = \mathbf{a}`$ for all $`\mathbf{a}\in\mathbb{R}^n`$ |
| 8 | Distributivity over scalar addition | $`(\alpha+\beta)\mathbf{a} = \alpha\mathbf{a} + \beta\mathbf{a}`$ |
| 9 | Distributivity over vector addition | $`\alpha(\mathbf{a}+\mathbf{b}) = \alpha\mathbf{a} + \alpha\mathbf{b}`$ |

Properties 1 and 2 are called the **closure properties**. One further standard axiom was not stated in class but belongs in the full list:

```math
(\alpha\beta)\mathbf{a} = \alpha(\beta\mathbf{a})
```

**Definition (vector space).** A set $`V`$ is a **vector space over a field $`F`$** if:
1. $`(V, +)`$ is an **abelian group**, meaning it satisfies closure, associativity, identity, inverse and commutativity under addition; and
2. scalar multiplication $`F \times V \to V`$ satisfies closure, the scalar identity, both distributive laws, and compatibility $`(\alpha\beta)\mathbf{v} = \alpha(\beta\mathbf{v})`$.

In particular, any $`\mathbf{a}, \mathbf{b} \in V`$ must satisfy all of these properties.

### 2.6 Vector subspace

**Definition.** Let $`V`$ be a vector space over $`F`$, and let $`W \subseteq V`$. Then $`W`$ is a **(vector) subspace** of $`V`$ if $`W`$ is itself a vector space under the same addition and scalar multiplication inherited from $`V`$.

In practice, it suffices to check that $`W \neq \emptyset`$ (equivalently, $`\mathbf{0}\in W`$), that $`W`$ is closed under addition, and that $`W`$ is closed under scalar multiplication.

**Example 1 (subspace).**

```math
W = \{(x, 0, 0) : x \in \mathbb{R}\} \subseteq \mathbb{R}^3
```

$`W`$ is a subspace of $`\mathbb{R}^3`$:
- Each element has three components, so $`W\subseteq\mathbb{R}^3`$.
- $`x`$ can be any real number.
- Sums and real multiples of vectors of the form $`(x,0,0)`$ are again of that form.

The instructor once misspoke this as "$`\mathbb{R}^3`$ is a subspace of $`\mathbb{R}`$"; the correct statement is that $`W`$ is a subspace of $`\mathbb{R}^3`$.

**Example 2 (not a subspace).**

```math
W = \{(x, y, z) : x, y, z \in \mathbb{Z}\}
```

$`W`$ is **not** a subspace of $`\mathbb{R}^3`$ because it is **not closed under scalar multiplication** by real scalars. For instance:

```math
\tfrac12\,(1,0,0) = (0.5, 0, 0) \notin W
```

A student summarised the idea correctly: points of $`\mathbb{R}^3`$ can have non-integer coordinates such as $`1.1`$ or $`2.2`$, but $`W`$ allows only integers. Note that $`W`$ *is* closed under addition; closure under scalar multiplication is what fails.

**Example 3 (trivial subspaces).**
- The zero subspace $`\{\mathbf{0}\}`$ is a subspace of any vector space $`V`$.
- $`\mathbb{R}^n`$ is a subspace of itself.

Elementary practice problems on subspaces will be given.

### 2.7 Linear combination

**Definition.** Let $`\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k \in V`$ and let $`\alpha_1, \alpha_2, \dots, \alpha_k \in F`$. The vector

```math
\alpha_1\mathbf{v}_1 + \alpha_2\mathbf{v}_2 + \cdots + \alpha_k\mathbf{v}_k
```

is called a **linear combination** of $`\mathbf{v}_1, \dots, \mathbf{v}_k`$. Each scalar $`\alpha_i`$ multiplies its own vector $`\mathbf{v}_i`$.

**Worked example in $`\mathbb{R}^3`$.** The vectors and scalars are:

```math
\mathbf{v}_1 = \begin{pmatrix}1\\2\\3\end{pmatrix},\quad
\mathbf{v}_2 = \begin{pmatrix}1\\-2\\1\end{pmatrix},\quad
\mathbf{v}_3 = \begin{pmatrix}3\\1\\1\end{pmatrix},\quad
\mathbf{v}_4 = \begin{pmatrix}2\\0\\1\end{pmatrix}
```

```math
\alpha_1 = 0,\quad \alpha_2 = -2,\quad \alpha_3 = 3,\quad \alpha_4 = 1
```

The linear combination is:

```math
0\begin{pmatrix}1\\2\\3\end{pmatrix} - 2\begin{pmatrix}1\\-2\\1\end{pmatrix} + 3\begin{pmatrix}3\\1\\1\end{pmatrix} + 1\begin{pmatrix}2\\0\\1\end{pmatrix}
```

Computing component by component:
- 1st component: $`0 - 2 + 9 + 2 = 9`$
- 2nd component: $`0 + 4 + 3 + 0 = 7`$
- 3rd component: $`0 - 2 + 3 + 1 = 2`$

So the result is:

```math
\begin{pmatrix}9\\7\\2\end{pmatrix}
```

**Discrepancy to check:** the instructor's final answer was $`(9, 7, 6)^T`$. That answer is obtained if $`\mathbf{v}_2 = (1, -2, -1)^T`$, since then the 3rd component is $`0 + 2 + 3 + 1 = 6`$. The transcript reads $`\mathbf{v}_2`$ as "1, −2, 1" when first stated, but the later read-out is garbled. Check $`\mathbf{v}_2`$ against the board or slides.

### 2.8 Span

**Idea.** Start with a small set of vectors. Taking *all* their linear combinations generates a whole family of vectors. Collecting all of these into one set gives the **span**. The instructor stressed that span is very important in data science.

**Definition.**

```math
W = \mathrm{span}\{\mathbf{v}_1, \dots, \mathbf{v}_m\} = \{\alpha_1\mathbf{v}_1 + \alpha_2\mathbf{v}_2 + \cdots + \alpha_m\mathbf{v}_m : \alpha_i \in F\}
```

**Example 1: span of a single vector.** Let $`\mathbf{v} = (1, 2)`$. Then:

```math
\mathrm{span}\{\mathbf{v}\} = \{a\mathbf{v} : a\in\mathbb{R}\} = \{(a, 2a) : a \in \mathbb{R}\}
```

- $`a = 1`$ gives $`(1,2)`$, $`a = 2`$ gives $`(2,4)`$, $`a = 3`$ gives $`(3,6)`$, and so on.
- Each scalar only extends or shrinks the vector along the same direction.
- So the span is the line through the origin in the direction of $`(1,2)`$.

**Example 2: spanning $`\mathbb{R}^2`$.** Take $`V = \mathbb{R}^2`$, which contains elements such as $`(2,1)`$, $`(3,5)`$, $`(1,2)`$, $`(4,2)`$, $`(1,3)`$, $`(3,1)`$, $`(4,4)`$, and so on. Let:

```math
\mathbf{v}_1 = \begin{pmatrix}1\\0\end{pmatrix},\qquad \mathbf{v}_2 = \begin{pmatrix}0\\1\end{pmatrix}
```

Any element can be written as $`a_1\mathbf{v}_1 + a_2\mathbf{v}_2`$ with $`a_1, a_2\in F`$:

```math
\begin{pmatrix}2\\1\end{pmatrix} = 2\begin{pmatrix}1\\0\end{pmatrix} + 1\begin{pmatrix}0\\1\end{pmatrix} \quad (a_1 = 2,\ a_2 = 1)
```

```math
\begin{pmatrix}3\\5\end{pmatrix} = 3\begin{pmatrix}1\\0\end{pmatrix} + 5\begin{pmatrix}0\\1\end{pmatrix} \quad (a_1 = 3,\ a_2 = 5)
```

Hence $`\{\mathbf{v}_1, \mathbf{v}_2\}`$ is a **spanning set** of $`V`$.

**Basis (informal; formal treatment next lecture).**
- Because every vector in $`V`$ can be built from $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$, they are called **basis vectors** of $`V`$.
- **A basis is not unique.** Other sets of vectors can also represent every element of $`V`$ through linear combinations.

### 2.9 Linear dependence

**Definition.** The vectors $`\mathbf{v}_1, \dots, \mathbf{v}_k \in V`$ are **linearly dependent** if there exist scalars $`\alpha_1, \dots, \alpha_k \in F`$, **not all zero**, such that:

```math
\alpha_1\mathbf{v}_1 + \alpha_2\mathbf{v}_2 + \cdots + \alpha_k\mathbf{v}_k = \mathbf{0}
```

The instructor briefly said "linearly independent" at this point; the statement belongs to *dependence*.

**Consequence: one vector is a combination of the others.** Suppose the vectors are dependent and $`\alpha_i \neq 0`$ for some $`i`$.

1. Move the $`i`$-th term to the right-hand side:

```math
\alpha_1\mathbf{v}_1 + \cdots + \alpha_{i-1}\mathbf{v}_{i-1} + \alpha_{i+1}\mathbf{v}_{i+1} + \cdots + \alpha_k\mathbf{v}_k = -\alpha_i\mathbf{v}_i
```
2. Divide both sides by $`-\alpha_i`$, which is allowed since $`\alpha_i \neq 0`$:

```math
\mathbf{v}_i = -\frac{\alpha_1}{\alpha_i}\mathbf{v}_1 - \cdots - \frac{\alpha_{i-1}}{\alpha_i}\mathbf{v}_{i-1} - \frac{\alpha_{i+1}}{\alpha_i}\mathbf{v}_{i+1} - \cdots - \frac{\alpha_k}{\alpha_i}\mathbf{v}_k
```

The instructor initially omitted the minus sign on the right-hand side of step 1. A student asked why the minus signs appear, and the instructor corrected it: the minus signs come from moving $`\alpha_i\mathbf{v}_i`$ across the equality.

### 2.10 Linear independence

**Definition.** The vectors $`\mathbf{v}_1, \dots, \mathbf{v}_k`$ are **linearly independent** if:

```math
\alpha_1\mathbf{v}_1 + \cdots + \alpha_k\mathbf{v}_k = \mathbf{0} \;\Longrightarrow\; \alpha_i = 0 \text{ for all } i
```

That is, the only linear combination equal to $`\mathbf{0}`$ is the trivial one.

**Worked example in $`\mathbb{R}^3`$.** The instructor first started with $`(1,0,0), (0,1,0), (0,0,1)`$, then switched to a less trivial set:

```math
\mathbf{v}_1 = \begin{pmatrix}1\\1\\0\end{pmatrix},\quad
\mathbf{v}_2 = \begin{pmatrix}1\\0\\1\end{pmatrix},\quad
\mathbf{v}_3 = \begin{pmatrix}0\\1\\1\end{pmatrix}
```

**Step 1. Set up the equation.** Set the linear combination equal to the zero vector:

```math
\alpha_1\begin{pmatrix}1\\1\\0\end{pmatrix} + \alpha_2\begin{pmatrix}1\\0\\1\end{pmatrix} + \alpha_3\begin{pmatrix}0\\1\\1\end{pmatrix} = \begin{pmatrix}0\\0\\0\end{pmatrix}
```

**Step 2. Equate components.** Comparing each row gives three equations:

```math
\begin{aligned}
\alpha_1 + \alpha_2 &= 0 \\
\alpha_1 + \alpha_3 &= 0 \\
\alpha_2 + \alpha_3 &= 0
\end{aligned}
```

**Step 3. Solve.**
- Adding all three equations gives $`2(\alpha_1+\alpha_2+\alpha_3) = 0`$, so $`\alpha_1+\alpha_2+\alpha_3 = 0`$.
- Subtracting each equation from this sum gives $`\alpha_3 = 0`$, $`\alpha_2 = 0`$ and $`\alpha_1 = 0`$.

**Conclusion.** Since $`\alpha_1 = \alpha_2 = \alpha_3 = 0`$ is the only solution, $`\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3`$ are **linearly independent**.

**Cross-check (not done in class).** The matrix with these vectors as columns has nonzero determinant, which confirms independence:

```math
\det\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix} = 1(0-1) - 1(1-0) + 0 = -2 \neq 0
```

---

## 3. Important for Exams and Assignments

**Homework takeaway.** If two rows (or columns) of a square matrix are identical, then $`\det A = 0`$ and $`A^{-1}`$ does not exist, whatever the parameter values. When $`\det A = 1`$:

```math
A^{-1} = \mathrm{adj}A = C^{T}
```

**Lab or tutorial.** You will write code to compute cofactors, the adjoint and the inverse for large matrices ($`100\times100`$ up to $`1000\times1000`$). Make sure you understand the hand method first.

**Practice problems.** Elementary problems on vector spaces and subspaces will be given. Practise checking:
- closure under addition,
- closure under scalar multiplication,
- that the zero vector is in the set.

The integer-lattice set $`\{(x, y, z) : x, y, z \in \mathbb{Z}\}`$ is the standard trap: it is not closed under real scalar multiplication.

**Emphasised as important for data science:** span.

**Upcoming topics:**
1. Basis of a vector space (formal treatment).
2. Systems of linear equations.
3. Triangular (elimination) methods for solving them.
4. When a system has no exact solution, as is common with data, finding approximate solutions with **optimisation**.

The 2-norm $`\|\cdot\|_2`$ and distance will also be defined after bases.

**Items to verify against the board or slides:**
- The full entries of homework Problem 1.
- The second row of homework Problem 2.
- The sign of the third component of $`\mathbf{v}_2`$ in the linear-combination example, which determines whether the result is $`(9,7,2)^T`$ or $`(9,7,6)^T`$.

<!-- nav -->
← [Session 2 (2026-12-09)](DSM-205-2_2026-12-09_Santanu-Manna.md) · [All lectures](./) · [Session 4 (2026-12-14)](DSM-205-4_2026-12-14_Parimal-Kar-Santanu-Manna.md) →
<!-- /nav -->
