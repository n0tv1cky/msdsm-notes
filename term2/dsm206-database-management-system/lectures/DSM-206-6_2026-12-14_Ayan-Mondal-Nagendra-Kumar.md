---
course: DSM 206
date: 2026-12-14
start: 10:45 am
session: "6"
faculty: Ayan Mondal, Nagendra Kumar
source: Granola transcript
---

<!-- nav -->
← [Session 5 (2026-12-10)](DSM-206-5_2026-12-10_Nagendra-Kumar.md) · [All lectures](./) · [Session 7 (2026-12-15)](DSM-206-7_2026-12-15_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 (Database Management Systems): Relational Algebra, Basic and Derived Operations

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


*Session file: DSM-206-6, 2026-12-14. These notes come from a noisy phone transcript with much garbled Hindi and mixed Hindi-English speech. The start of the class was a research-project pitch and is left out here. Where a table value was not audible, it has been reconstructed from the standard textbook example (Silberschatz, Korth & Sudarshan) that the slides clearly follow. Every such value is marked **[inferred]**.*

---

## 1. Overview

The session began with a short revision of the relational model: tables, tuples, attributes, atomic values, relation instances, and the keys (super, candidate, primary, foreign). It then introduced **relational algebra**, the procedural query language behind SQL.

The instructor covered the **six basic operations**:

- projection $`\pi`$
- selection $`\sigma`$
- union $`\cup`$
- set difference $`-`$
- Cartesian product $`\times`$
- rename $`\rho`$

Each came with a worked example. Two in-class exercises followed: a selection-then-projection query, and a discussion of why the order of operators matters.

The class then showed how **derived operations** are built from the basic ones:

- **Intersection** as $`R - (R - S)`$.
- A classic puzzle: finding the **maximum value** of a column using only basic operators, via rename plus self-Cartesian product.
- **Division**, for "for all / every" queries, built step by step from projection, product and difference.

Join, the third derived operation, was named but not covered. The session ended with a practice assignment in MySQL.

---

## 2. Topics covered (in order)

### 2.1 Revision: the relational model

- **RDBMS** stores data in **tables (relations)**.
  - **Rows** are called **tuples** or **records**.
  - **Columns** are called **attributes**.
- Example relation: `instructor(ID, name, dept_name, salary)`. A sample row has ID `10101`.
- **Atomic values:** each cell holds exactly **one** value. You never store two values in one cell.
- **Relation schema:** $`R(A_1, A_2, \dots, A_n)`$, for example `instructor(ID, name, dept_name, salary)`.
- **Relation instance:** the set of values in the table at a particular moment in time.
- **Tuple:** an element $`t`$ of relation $`R`$, i.e. one row.
- **Tuples are unordered.** A relation is a set, so there is no inherent row order.
- Why this chapter matters: SQL grew out of this theoretical background, so relational algebra gives the formal basis for SQL queries.

### 2.2 Revision: keys

- Let $`K \subseteq R`$ be a set of attributes.
- **Superkey:** a set of attributes that uniquely identifies each tuple.
- **Candidate key:** a *minimal* superkey. A relation can have many candidate keys.
- **Primary key:** the candidate key chosen by the designer. It must be **unique and not null**, which makes it a more restrictive definition.
- **Foreign key:** an attribute in one table that **references the primary key** of another table.
  - The table holding the foreign key is the **referencing** table.
  - The table being pointed to is the **referenced** table.
- Referential actions on delete and update were recalled from an earlier class. The transcript garbles the names; they were probably ON DELETE / ON UPDATE behaviour such as CASCADE. **[garbled — not recoverable]**

### 2.3 Procedural vs non-procedural languages

| Type | What you specify | Example |
|---|---|---|
| **Procedural** | *What* to do **and how** to do it | **Relational algebra** |
| **Non-procedural (declarative)** | Only *what* to do | e.g. SQL, relational calculus |

### 2.4 Basic vs derived operations

- **Six basic operations:** projection ($`\pi`$), selection ($`\sigma`$), union ($`\cup`$), set difference ($`-`$), Cartesian product ($`\times`$), rename ($`\rho`$).
  - They are "unit" operations: none of them can be expressed using the others.
- **Derived operations:** join, intersection ($`\cap`$), division ($`\div`$).
  - Each can be expressed in terms of the basic operations.
- **Closure property:** the input to every relational-algebra operation is a relation, and the output is also a relation. This is why operations can be nested.

### 2.5 Projection $`\pi`$

- Projection **retrieves columns**.
- The output contains **distinct tuples only**, because relations are sets and duplicates are removed.
- Notation:

```math
\pi_{A_1, A_2, \dots, A_k}(R)
```

**Worked example.** Relation $`R(A, B, C)`$. The $`B`$ values are **[inferred]** from the textbook.

| $`A`$ | $`B`$ | $`C`$ |
|---|---|---|
| $`\alpha`$ | 10 | 1 |
| $`\alpha`$ | 20 | 1 |
| $`\beta`$ | 30 | 1 |
| $`\beta`$ | 40 | 2 |

Query:

```math
\pi_{A, C}(R)
```

Projecting $`A`$ and $`C`$ first gives $`(\alpha,1), (\alpha,1), (\beta,1), (\beta,2)`$. The duplicate $`(\alpha, 1)`$ is then written once:

| $`A`$ | $`C`$ |
|---|---|
| $`\alpha`$ | 1 |
| $`\beta`$ | 1 |
| $`\beta`$ | 2 |

**In-class exercise.** Given a relation $`R`$ with (at least) the columns `name` and `address`, evaluate:

```math
\pi_{name,\ address}(R)
```

- The rows included Ram, Sam–Delhi, Mohan–Chennai and Rahul–Hyderabad.
- The **Ram** row appeared **twice** with the same address. The address was unclear in the audio **[inferred/garbled]**.
- Answer: **4 distinct records**. The repeated Ram row is listed once.

### 2.6 Selection $`\sigma`$

- Selection **selects rows (tuples)** that satisfy a given condition, called a predicate.
- Memory aid: **projection picks columns, selection picks rows.**
- Notation:

```math
\sigma_{P}(R)
```

- The predicate $`P`$ can combine comparisons with $`\wedge`$ (and), $`\vee`$ (or) and $`\neg`$ (not).
  - Comparison operators are $`=, \neq, <, \le, >, \ge`$.
  - A student asked about the "and" symbol; the instructor confirmed that $`\wedge`$ means both conditions must hold.

**Worked example.** Relation $`R(A, B, C, D)`$. Rows 2 and 3 are **[inferred]** from the textbook; rows 1 and 4 were read aloud.

| $`A`$ | $`B`$ | $`C`$ | $`D`$ |
|---|---|---|---|
| $`\alpha`$ | $`\alpha`$ | 1 | 7 |
| $`\alpha`$ | $`\beta`$ | 5 | 7 |
| $`\beta`$ | $`\beta`$ | 12 | 3 |
| $`\beta`$ | $`\beta`$ | 23 | 10 |

Query:

```math
\sigma_{A = B \,\wedge\, D > 5}(R)
```

Checking each row:

- Row 1: $`A = B`$ ✓ and $`7 > 5`$ ✓ → **kept**.
- Row 2: $`A \ne B`$ → rejected.
- Row 3: $`A = B`$, but $`3 \not> 5`$ → rejected.
- Row 4: $`A = B`$ ✓ and $`10 > 5`$ ✓ → **kept**.

Result:

| $`A`$ | $`B`$ | $`C`$ | $`D`$ |
|---|---|---|---|
| $`\alpha`$ | $`\alpha`$ | 1 | 7 |
| $`\beta`$ | $`\beta`$ | 23 | 10 |

### 2.7 Exercise: combining selection and projection

**Task:** retrieve the name of the student whose roll number is 3.

The `Student` table had columns like `roll_no`, `name`, `age`. The row with roll number 3 was $`(3, \text{A}, 19)`$. The `name` column contained A, B, A. The remaining rows were not audible **[partially inferred]**.

**Correct query:**

```math
\pi_{name}\big(\sigma_{roll\_no = 3}(Student)\big)
```

It is evaluated inside-out:

1. The inner $`\sigma_{roll\_no = 3}(Student)`$ returns the row $`(3, \text{A}, 19)`$.
2. The outer $`\pi_{name}`$ then returns **A**.

**Why the order cannot be swapped:**

```math
\sigma_{roll\_no = 3}\big(\pi_{name}(Student)\big) \quad \text{(invalid)}
```

- $`\pi_{name}(Student)`$ returns only the `name` column, with values {A, B}.
- The `roll_no` attribute no longer exists, so the selection condition cannot be applied.
- Rule of thumb: apply the selection (filtering) first, then project.

### 2.8 Union $`\cup`$

$`R \cup S`$ returns all tuples that appear in $`R`$, in $`S`$, or in both. **Duplicates are eliminated.**

**Conditions (union compatibility):**

1. $`R`$ and $`S`$ must have the **same number of attributes** (same arity). For example, a 3-column relation $`(A,B,C)`$ cannot be unioned with a 2-column relation $`(A,B)`$.
2. Corresponding attribute **domains must be compatible**.

**Worked example.** The numeric values are **[inferred]** from the textbook; the Greek letters and several numbers were read aloud.

$`R(A,B)`$:

| $`A`$ | $`B`$ |
|---|---|
| $`\alpha`$ | 1 |
| $`\alpha`$ | 2 |
| $`\beta`$ | 1 |

$`S(A,B)`$:

| $`A`$ | $`B`$ |
|---|---|
| $`\alpha`$ | 2 |
| $`\beta`$ | 3 |

Result of $`R \cup S`$. The tuple $`(\alpha, 2)`$ appears in both relations and is kept only once:

| $`A`$ | $`B`$ |
|---|---|
| $`\alpha`$ | 1 |
| $`\alpha`$ | 2 |
| $`\beta`$ | 1 |
| $`\beta`$ | 3 |

### 2.9 Set difference $`-`$

- $`R - S`$ returns the tuples that are **in $`R`$ but not in $`S`$**: take $`R`$ and remove what it has in common with $`S`$.
- The same compatibility conditions as union apply: same arity and compatible domains.

Using the same $`R`$ and $`S`$ as above:

| $`R - S`$ | | $`S - R`$ | |
|---|---|---|---|
| $`A`$ | $`B`$ | $`A`$ | $`B`$ |
| $`\alpha`$ | 1 | $`\beta`$ | 3 |
| $`\beta`$ | 1 | | |

**Set difference is NOT commutative:**

```math
R - S \neq S - R
```

The instructor said to remember this through the example above for exam and interview questions.

### 2.10 Intersection $`\cap`$ (derived)

- $`R \cap S`$ returns the tuples **common** to both relations.
- It is not a basic operation. It is derived from set difference:

```math
R \cap S = R - (R - S)
```

**Reasoning (Venn diagram):**

- $`R - S`$ contains everything in $`R`$ *except* the common part.
- Subtracting that from $`R`$ therefore leaves exactly the common part.
- Classroom analogy: *all students* − *students absent* = *students present*.

**An equivalent form** was proposed by a student and accepted:

```math
R \cap S = S - (S - R)
```

**Intersection IS commutative:**

```math
R \cap S = S \cap R
```

With the example relations, both sides give $`\{(\alpha, 2)\}`$.

### 2.11 Cartesian (cross) product $`\times`$

- $`R \times S`$ pairs **every row of $`R`$ with every row of $`S`$**.
- **Columns:** all columns of $`R`$ followed by all columns of $`S`$.
- **Rows:**

```math
|R \times S| = |R| \cdot |S|
```

- Purpose: combine tables when an answer cannot be obtained from a single table.
  - Example given: getting the name of a student who studies course 1 needs the student table and the enrolment table together.
  - The usual pattern is a product followed by a selection condition.

**Worked example.** The numbers and letters were partially read aloud. The transcript mentions only columns "A, B, C, D", but the textbook example also has an $`E`$ column **[inferred]**.

$`R(A,B)`$:

| $`A`$ | $`B`$ |
|---|---|
| $`\alpha`$ | 1 |
| $`\beta`$ | 2 |

$`S(C,D,E)`$:

| $`C`$ | $`D`$ | $`E`$ |
|---|---|---|
| $`\alpha`$ | 10 | a |
| $`\beta`$ | 10 | a |
| $`\beta`$ | 20 | b |
| $`\gamma`$ | 10 | b |

$`R \times S`$ has $`2 \times 4 = 8`$ rows:

| $`A`$ | $`B`$ | $`C`$ | $`D`$ | $`E`$ |
|---|---|---|---|---|
| $`\alpha`$ | 1 | $`\alpha`$ | 10 | a |
| $`\alpha`$ | 1 | $`\beta`$ | 10 | a |
| $`\alpha`$ | 1 | $`\beta`$ | 20 | b |
| $`\alpha`$ | 1 | $`\gamma`$ | 10 | b |
| $`\beta`$ | 2 | $`\alpha`$ | 10 | a |
| $`\beta`$ | 2 | $`\beta`$ | 10 | a |
| $`\beta`$ | 2 | $`\beta`$ | 20 | b |
| $`\beta`$ | 2 | $`\gamma`$ | 10 | b |

### 2.12 Rename $`\rho`$

- Rename gives a relational-algebra expression $`E`$ a new name $`x`$:

```math
\rho_{x}(E)
```

- Its main use is comparing a table with **itself** (a self-product), as in the next example.

### 2.13 Worked problem: maximum value of a column using only basic operators

**Problem:** relational algebra has no `MAX` operator. Find the maximum value of column $`B`$ in $`R(A, B)`$. In the example, the $`B`$ values were 1 and 2.

**Hint given:** rename $`R`$ as $`S`$, take $`R \times S`$, then compare $`R.B`$ with $`S.B`$. Values in one column cannot be compared "vertically", but after a self-product each pair of values sits side by side in one row.

**Query:**

```math
\pi_{B}(R) \;-\; \pi_{R.B}\Big(\sigma_{R.B < S.B}\big(R \times \rho_{S}(R)\big)\Big)
```

**Step-by-step with $`B \in \{1, 2\}`$:**

1. $`R \times \rho_S(R)`$ produces all pairs $`(R.B, S.B)`$: $`(1,1), (1,2), (2,1), (2,2)`$. Note that each value is also compared with itself.
2. Apply $`\sigma_{R.B < S.B}`$:
   - $`1 < 1`$? No.
   - $`1 < 2`$? **Yes.**
   - $`2 < 1`$? No.
   - $`2 < 2`$? No.
   - Only $`(1, 2)`$ survives.
3. $`\pi_{R.B}`$ gives $`\{1\}`$. These are the values that are **less than some other value**, so they cannot be the maximum.
4. $`\pi_B(R) - \{1\} = \{1, 2\} - \{1\} = \{2\}`$ → **maximum = 2**.

A student generalised this: with values 1, 2, 3, 4, the subtracted set is $`\{1,2,3\}`$, and $`\{1,2,3,4\} - \{1,2,3\} = \{4\}`$.

**Intuition (marks analogy):** to find the top scorer, ask every student who scored *less than someone* to leave the room. Only the top scorer remains.

**Why the "positive" version is wrong:**

```math
\pi_{R.B}\Big(\sigma_{R.B > S.B}\big(R \times \rho_{S}(R)\big)\Big) \quad \text{(does not give max in general)}
```

- With $`\{1,2\}`$ it happens to return $`\{2\}`$.
- With $`\{1,2,3\}`$ it returns $`\{2, 3\}`$: every value greater than *some* other value.
- Marks analogy: if scores are 8, 9 and 10, both 9 and 10 stay in the room.

**Minimum:** a student noted that the same trick finds the minimum by flipping the comparison, and the instructor agreed:

```math
\pi_{B}(R) \;-\; \pi_{R.B}\Big(\sigma_{R.B > S.B}\big(R \times \rho_{S}(R)\big)\Big)
```

### 2.14 Division $`\div`$ (derived)

**When to use it:** queries containing **"all"** or **"every"**. Examples:

- students enrolled in *all* courses
- employees associated with *all* departments
- students taking *every* CS course

**Definition:** for $`A(x, y)`$ and $`B(y)`$, $`A \div B`$ returns the $`x`$ values that are associated with **every** $`y`$ value in $`B`$.

**Schema requirement:** the divisor's attributes must be a **subset** of the dividend's attributes. You cannot divide by a column that the dividend does not have.

**Informal way to find the result schema:** in $`E(SID, CID) \div C(CID)`$, the $`CID`$ "cancels", leaving $`SID`$.

**Worked example.** $`E`$ is the enrolled table and $`C`$ is the table of all courses.

$`E(SID, CID)`$:

| $`SID`$ | $`CID`$ |
|---|---|
| S1 | C1 |
| S2 | C1 |
| S1 | C2 |
| S3 | C2 |

$`C(CID)`$:

| $`CID`$ |
|---|
| C1 |
| C2 |

**Answer by inspection:** $`E \div C = \{S1\}`$.

- S1 takes both C1 and C2.
- S2 takes only C1.
- S3 takes only C2.

**Division written with basic operators:**

```math
E \div C \;=\; \pi_{SID}(E) \;-\; \pi_{SID}\Big(\big(\pi_{SID}(E) \times C\big) - E\Big)
```

**Logic:**

1. First identify the **disqualified** students: those missing at least one course.
2. Then subtract them from all students.

**Step-by-step:**

1. $`\pi_{SID}(E) = \{S1, S2, S3\}`$.
2. $`\pi_{SID}(E) \times C`$ gives every student paired with every course, i.e. the "ideal" enrolment if everyone took everything:

| $`SID`$ | $`CID`$ |
|---|---|
| S1 | C1 |
| S1 | C2 |
| S2 | C1 |
| S2 | C2 |
| S3 | C1 |
| S3 | C2 |

3. Subtract the actual $`E`$. What remains is the **missing** (student, course) pairs:

| $`SID`$ | $`CID`$ |
|---|---|
| S2 | C2 |
| S3 | C1 |

4. $`\pi_{SID}`$ of that gives $`\{S2, S3\}`$, the disqualified students.
5. $`\{S1, S2, S3\} - \{S2, S3\} = \{S1\}`$ ✓.

**Unresolved question:** at the end, a student asked whether the subset condition means every $`CID`$ value in $`E`$ must appear in $`C`$. The instructor began to answer "No", but the rest of the answer is **not recoverable** from the transcript.

### 2.15 Not covered this session

- **Join** was listed as a derived operation but was not explained.
- No normalisation, functional dependencies or transaction schedules came up in this session.

---

## 3. Exam, assignment and practice pointers

- **Set difference is not commutative; intersection is commutative.** The instructor explicitly flagged this as a likely exam and interview question.
- Memorise the **six basic operations**: $`\pi, \sigma, \cup, -, \times, \rho`$. Also know the **derived** ones: join, intersection, division.
- Be able to write:
  - $`R \cap S = R - (R - S)`$
  - the **max / min query** using rename and self-product (called "a very good question")
  - the **division** expression

  You should also be able to *explain why* each works, not just reproduce it. The instructor said the query itself can be looked up; the explanation is what matters.
- **Operator order matters:** apply selection before projection when the selection needs a column that projection would drop.
- **Practice assignment:**
  - Install **MySQL** (requested in an earlier class).
  - Create a **University database** with a `student` table, a `course` table, and a study/enrolment table.
  - The design must allow a student to take many courses and a course to have many students.
  - SQL itself will be taught right after this chapter.
- The next class continues this chapter (announced for "tomorrow, same time").

**ER description of the assignment database (from the instructor's description):**

- **Entity `Student`**, with key `student_id` plus attributes such as name. Attributes are **[inferred]**.
- **Entity `Course`**, with key `course_id` plus attributes such as title. Attributes are **[inferred]**.
- **Relationship `Study`** between Student and Course, with cardinality **many-to-many (M:N)**.
  - It is implemented as a separate table.
  - Its primary key would typically be the composite `(student_id, course_id)` **[inferred]**.
  - Each column would typically be a foreign key to its entity table **[inferred]**.
  - The instructor did not specify keys or foreign keys for this table.

**Illustrative SQL sketch.** This was *not* shown in class; all table and column names are **[inferred]**:

```sql
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name       VARCHAR(50) NOT NULL
);

CREATE TABLE course (
    course_id  VARCHAR(10) PRIMARY KEY,
    title      VARCHAR(100)
);

CREATE TABLE study (
    student_id INT,
    course_id  VARCHAR(10),
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (course_id)  REFERENCES course(course_id)
);
```

<!-- nav -->
← [Session 5 (2026-12-10)](DSM-206-5_2026-12-10_Nagendra-Kumar.md) · [All lectures](./) · [Session 7 (2026-12-15)](DSM-206-7_2026-12-15_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->
