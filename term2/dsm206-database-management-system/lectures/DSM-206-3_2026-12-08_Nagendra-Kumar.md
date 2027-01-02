---
course: DSM 206
date: 2026-12-08
start: 7:00pm
session: "3"
faculty: Nagendra Kumar
---

<!-- nav -->
← [Session 2 (2026-12-05)](DSM-206-2_2026-12-05_Ayan-Mondal-Nagendra-Kumar.md) · [All lectures](./) · [Session 4 (2026-12-08)](DSM-206-4_2026-12-08_Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 Database Management Systems: Session 3 Study Notes
**Instructor:** Nagendra Kumar | **Session file:** DSM-206-3_2026-12-08 | **Topic:** Chapter 2, Relational Model: Keys and Integrity Constraints

> **Note on the transcript:** Some ASR errors have been corrected silently where the meaning is clear: "printed keys" → *candidate keys*, "to main" → *domain*, "hard card" → *Aadhaar card*, "role number" → *roll number*, "a basin" → *updation*, "differential integrity" → *referential integrity*. Inferred items are marked **[inferred]**.

---

## 1. Overview

This session continues Chapter 2 (the relational model). It opens with a recap of relations, attributes, tuples and domains. It then covers the main types of keys:

- **Candidate key**: unique.
- **Primary key**: candidate key plus NOT NULL; only one per table.
- **Alternate key**: candidate keys not chosen as the primary key.
- **Super key**: any superset of a candidate key.

A large part of the lecture derives formulas for **counting super keys**, starting with a single candidate key and moving to several overlapping candidate keys, which needs the inclusion–exclusion principle. The instructor then links key constraints back to the database-vs-file-system advantage of reduced redundancy. Next comes the **foreign key**, with referenced (parent) and referencing (child) tables and **referential integrity**. The SQL `CREATE TABLE` syntax for primary and foreign keys is shown. Finally, a set of quiz questions asks which insert, update and delete operations can violate referential integrity. The last question, deletion in the parent table, was left open until after the break.

---

## 2. Topics Covered (in order taught)

### 2.1 Recap: relation terminology
- **Relation** is used interchangeably with **table**.
- **Attributes** are the columns of a table.
- **Tuples / records** are the rows of a table.
- **Domain** is the set of allowed values for an attribute. Domain values are **atomic** (indivisible).

### 2.2 Candidate key
- **Definition:** an attribute, or set of attributes, whose values are **always unique**. It can therefore uniquely identify every row of the table.
- Example: in a `Student` table, Student IDs 1, 2, 3, 4, 5 are never repeated, so each ID identifies exactly one row.
- **Possible candidate keys in a Student table:**
  - roll number
  - registration number
  - email ID (assuming every student provides one and it is unique)
- **Not candidate keys:**
  - **Date of birth** (ASR: "data path", **[inferred]**): two students can share a birth date.
  - **Name**: two students can have the same name. You then cannot tell whether two rows refer to the same student or to different students.

### 2.3 Primary key
- A **primary key is one of the candidate keys**, so it is automatically unique.
- **Extra condition:** it must also be **NOT NULL**.

```math
\text{Primary key} = \text{Unique} + \text{Not Null}
```

- A table can have **multiple candidate keys** but **only one primary key**.
- Roll number or registration number can be the primary key of a Student table.
- **Aadhaar card number as primary key (class discussion):**
  - For an Aadhaar-specific database, the Aadhaar number can be the primary key.
  - In a **Student** table it is generally **not** chosen as primary key. Database design must handle the **general case**, and some student (now or in future) may not have an Aadhaar card. That would give a NULL, which violates NOT NULL.
- Primary keys like roll numbers are **assigned by the organisation**. If students chose their own, conflicts would arise (e.g., two students both asking for 1111).

**SQL: creating a table with a primary key** (MySQL). Column names are reconstructed from the lecture and the data types are **[inferred]**:

```sql
CREATE TABLE Student (
    RollNo     INT          NOT NULL,
    LastName   VARCHAR(255) NOT NULL,
    FirstName  VARCHAR(255),
    Age        INT,
    PRIMARY KEY (RollNo)
);
```
This creates the table `Student` with four attributes (RollNo, LastName, FirstName, Age), with `RollNo` as the primary key.

### 2.4 Alternate key
- The candidate keys that are **not** chosen as the primary key.
- From the set of candidate keys, exactly one becomes the primary key and the rest are alternate keys.

### 2.5 Super key
- **Definition:** a **superset of a candidate key**. Since it contains a candidate key, it also uniquely identifies rows.
- A candidate key is itself a super key: it is the **minimal super key**.

**Worked example 1:** `Student(ID, Name)`, where ID is the candidate key (underlined in the tabular representation).
- Super keys: $`\{ID\}`$ and $`\{ID, Name\}`$, so **2 super keys**.

**Worked example 2:** `Student(ID, Name, RollNo)`, where **only** ID is the candidate key.
- Super keys:
  - $`\{ID\}`$
  - $`\{ID, Name\}`$
  - $`\{ID, RollNo\}`$
  - $\{ID, Name, RollNo\}$
- That gives **4 super keys**. ID must always be present, because a super key is a superset of the candidate key.
- **Class question:** can $`\{Name, RollNo\}`$ be a super key?
  - Under the given assumption (only ID is a candidate key), **no**: it does not contain ID.
  - If RollNo were also a candidate key, then $`\{Name, RollNo\}`$ would be a super key.

### 2.6 Counting super keys: formulas

Let relation $`R`$ have $`n`$ attributes $`A_1, A_2, \dots, A_n`$.

**(a) One single-attribute candidate key ($`A_1`$):**
- $`A_1`$ must always be included (1 choice).
- Each of the remaining $`n-1`$ attributes is either taken or not taken (2 choices each).

```math
\#\text{super keys} = 2^{n-1}
```

- Building the pattern:
  - $`n=1`$: $`\{A\}`$ gives 1.
  - $`n=2`$: $`A, AB`$ gives 2.
  - $`n=3`$: $A, AB, AC, ABC$ gives 4.
- Check: $`n=2`$ gives $`2^{2-1}=2`$, and $`n=3`$ gives $`2^{3-1}=4`$.
- Analogy (raised by a student): a set of $`n`$ elements has $`2^n`$ subsets. One attribute is fixed, so we count subsets of the other $`n-1`$, giving $`2^{n-1}`$.

**(b) One composite candidate key of 2 attributes ($`\{A_1, A_2\}`$ jointly):**
- Motivating example: a `Studies(RollNo, CourseID)` table.
  - A student can take many courses and a course can be taken by many students, so neither column alone is unique.
  - The **pair** is unique, e.g., (S1, C1), (S1, C2), (S2, C2), (S3, C2).
- Both attributes are always present, and the other $`n-2`$ attributes have 2 choices each:

```math
\#\text{super keys} = 2^{n-2}
```

**(c) Two separate single-attribute candidate keys ($`A_1`$ and $`A_2`$ individually):** use inclusion–exclusion (Venn diagram).
- Super keys containing $`A_1`$: $`2^{n-1}`$.
- Super keys containing $`A_2`$: $`2^{n-1}`$.
- Super keys containing **both** $`A_1`$ and $`A_2`$ are counted twice. There are $`2^{n-2}`$ of them, so subtract once:

```math
\#\text{super keys} = 2^{n-1} + 2^{n-1} - 2^{n-2}
```

*Worked example:* $`R(A, B, C)`$, with $`A`$ and $`B`$ each a candidate key.
- Using $`A`$: $A, AB, AC, ABC$ (4).
- Using $`B`$: $B, AB, BC, ABC$ (4).
- Repeated: $`AB`$ and $`ABC`$ (order does not matter, so $`AB = BA`$), which is 2.
- Distinct super keys: $A, AB, AC, ABC, B, BC$, so **6**.
- Formula: $`2^{2} + 2^{2} - 2^{1} = 4 + 4 - 2 = 6`$ ✔

**(d) $`A_1`$ alone, and $`\{A_2, A_3\}`$ jointly, as candidate keys:**

```math
\#\text{super keys} = 2^{n-1} + 2^{n-2} - 2^{n-3}
```

The subtracted term counts the super keys containing $`A_1, A_2, A_3`$ together, which are counted in both groups.

**(e) $`\{A_1, A_2\}`$ jointly and $`\{A_2, A_3\}`$ jointly as candidate keys:**

```math
\#\text{super keys} = 2^{n-2} + 2^{n-2} - 2^{n-3}
```

The overlap is the super keys containing $`A_1, A_2, A_3`$ together.

**(f) Three separate single-attribute candidate keys $`A_1, A_2, A_3`$:** full three-set inclusion–exclusion.
- Add the three individual counts: $`3 \cdot 2^{n-1}`$.
- Subtract the three pairwise overlaps ($`A_1A_2`$, $`A_2A_3`$, $`A_1A_3`$): $`3 \cdot 2^{n-2}`$.
- The triple overlap ($`A_1A_2A_3`$) has now been added 3 times and subtracted 3 times, so it has vanished. Add it back once: $`2^{n-3}`$.

```math
\#\text{super keys} = 3 \cdot 2^{n-1} - 3 \cdot 2^{n-2} + 2^{n-3}
```

### 2.7 Link back to databases vs file systems (redundancy)
- Suppose ID is the primary/candidate key and the row (1, *name*, Indore) exists. **The same row cannot be inserted again**, because ID must be unique.
- In an **Excel file / file system**, the same row can be entered any number of times.
- Key constraints are therefore one reason why **databases have less redundancy than file systems**. The instructor said he will keep relating new concepts back to this point.

### 2.8 Foreign key
- **Definition:** an attribute, or set of attributes, that **references the primary key of the same table or another table**. A foreign key always refers to a primary key.
- **Purpose:**
  - It **relates one table with another**.
  - Storing everything in one table causes **insertion, deletion and update anomalies** (from the introduction classes). So data is split into multiple tables, and foreign keys link them back together.
  - It **maintains referential integrity** during insertion, deletion and updation.

**Example 1: Student / Course / Studies.** Values are partly **[inferred]**.

*Student*

| <u>SID</u> | SName |
|---|---|
| 1 | *(a student name)* |

*Course*

| <u>CID</u> | CName |
|---|---|
| DBMS | Database Management Systems |
| CN | Computer Networks |

*Studies*

| SID | CID |
|---|---|
| 1 | DBMS |
| 1 | CN |

- `Studies.SID` is a foreign key referencing `Student.SID`.
- `Studies.CID` is a foreign key referencing `Course.CID`.
- A course can appear in `Studies` only if it exists in `Course`. A student can appear only if they exist in `Student`.
- Without these foreign keys you could not tell which student studies which course.

**Terminology:**

| Table holding the primary key being referenced | Table holding the foreign key |
|---|---|
| **Referenced** table = **base** table = **parent** table | **Referencing** table = **child** table |

**Key rule (referential integrity):** the set of values in the foreign-key column of the child must be a **subset** of the values in the referenced primary-key column of the parent.

```math
\pi_{RollNo}(\text{Course}) \subseteq \pi_{RollNo}(\text{Student})
```

**Example 2 (used for the quiz questions).** Values are **[inferred]** from a garbled transcript:

*Student (parent / referenced)*

| <u>RollNo</u> | Name | Address |
|---|---|---|
| 2 | … | … |
| 3 | … | … |
| 4 | … | … |
| 5 | … | … |

*Course (child / referencing)*. `RollNo` is a foreign key referencing `Student.RollNo`.

| <u>CourseID</u> | CourseName | RollNo |
|---|---|---|
| … | Data Mining | 5 |
| Cj | … | 3 |
| … | … | 4 |

**SQL: creating the child table with a foreign key.** The column list was stated in the lecture and the types are **[inferred]**:

```sql
-- Student(RollNo, Name) already exists, RollNo is its primary key
CREATE TABLE Course (
    CourseID    VARCHAR(20),
    CourseName  VARCHAR(255),
    RollNo      INT,
    PRIMARY KEY (CourseID),
    FOREIGN KEY (RollNo) REFERENCES Student(RollNo)
);
```

Side note: SQL was originally called **SEQUEL** (Structured English Query Language) and was later renamed **Structured Query Language**. Its keywords read much like English.

### 2.9 Referential integrity quiz questions

| Operation | Answer | Reasoning |
|---|---|---|
| **Update in referencing (child) table**, e.g., `RollNo` 5 → 53 | **May create a problem** | 5 → 53 **violates** referential integrity, since 53 is not in Student (a non-existent student cannot study Data Mining). 3 → 4 is **fine**, since 4 exists in Student. 4 → 45 **violates**. It depends on whether the new value exists in the parent. Updating a non-key column such as CourseName does not affect the foreign key. |
| **Insertion in referenced (parent) table**, e.g., adding RollNo 6 | **Will not create a problem** | The child values remain a subset: if $`\{5,4,\dots\} \subseteq \{2,3,4,5\}`$, they are also a subset of $`\{2,3,4,5,6\}`$. |
| **Deletion in referenced (parent) table** | *Left open: to be discussed after the break* | Students gave mixed answers ("will", "may", "will not"). |

Hint for the open question (not yet confirmed in class): deleting a parent row whose key is still referenced by a child row (e.g., deleting RollNo 5) would leave a dangling reference. Deleting an unreferenced row (e.g., RollNo 2) would not. This reasoning points to "may create a problem".

### 2.10 Preview: joins (raised by a student)
- To answer "*What course is the student with RollNo 5 studying?*" you mentally go from Student (roll 5) to Course (roll 5), which gives **Data Mining**.
- A DBMS has no way to "jump" between tables directly. It uses **join** operations: the tables are combined, rows where the roll numbers match are kept, and the course name is retrieved.
- Illustrative relational algebra (**[inferred]**, not written in class; *name* stands for the student's name):

```math
\pi_{CourseName}\left(\sigma_{Student.RollNo = Course.RollNo \,\wedge\, Name = '\text{name}'}(\text{Student} \times \text{Course})\right)
```

- If the `RollNo` column were removed from Course, the question could not be answered. An alternative design would put `CourseID` in another table as a foreign key instead.
- **Types of joins**, covered in a later dedicated chapter:
  - **Inner joins:** natural join, equi join, theta join.
  - **Outer joins:** left outer, right outer, and so on.
  - A **left outer join** returns all matching rows plus the rows of the left table that have no match.

---

## 3. Important for Exams / Assignments

- **Counting super keys** was given extensive time with handwritten worked examples. Expect questions of the form "given $`n`$ attributes and these candidate keys, how many super keys?" Know all the cases:
  - $`2^{n-1}`$
  - $`2^{n-2}`$
  - $`2^{n-1}+2^{n-1}-2^{n-2}`$
  - $`2^{n-1}+2^{n-2}-2^{n-3}`$
  - $`2^{n-2}+2^{n-2}-2^{n-3}`$
  - $`3\cdot 2^{n-1}-3\cdot 2^{n-2}+2^{n-3}`$
- **Primary key = candidate key + NOT NULL**, with only one per table. Be able to justify why attributes like name, date of birth or Aadhaar are or are not suitable.
- **Foreign key** was described as a "very important constraint". Know:
  - referenced/parent vs referencing/child terminology
  - the subset rule
  - which operations can violate referential integrity
- **Action item:** install **MySQL / MySQL Workbench** today or tomorrow if you have not already. It will be used to run the SQL in class.
- **Pending question:** "Does deletion in the referenced (parent) table create a problem?" It will be resolved at the start of the next part of the session.

<!-- nav -->
← [Session 2 (2026-12-05)](DSM-206-2_2026-12-05_Ayan-Mondal-Nagendra-Kumar.md) · [All lectures](./) · [Session 4 (2026-12-08)](DSM-206-4_2026-12-08_Nagendra-Kumar.md) →
<!-- /nav -->
