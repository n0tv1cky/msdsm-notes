---
course: DSM 206
date: 2026-12-08
start: 7:00pm
session: "4"
faculty: Nagendra Kumar
---

<!-- nav -->
← [Session 3 (2026-12-08)](DSM-206-3_2026-12-08_Nagendra-Kumar.md) · [All lectures](./) · [Session 5 (2026-12-10)](DSM-206-5_2026-12-10_Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 Database Management Systems, Session 4 (08 Dec 2026, Instructor: Nagendra Kumar)

## Overview

The session first finishes **referential integrity**. It works through which operations (insert, delete, update) on the **referenced (parent) table** and on the **referencing (child) table** may break a foreign-key constraint, and gives a mnemonic ("DDU / GUI") for remembering the answers. It then covers the **referential actions** `ON DELETE` / `ON UPDATE` `CASCADE`, `NO ACTION` and `SET NULL`, including the class question of when `SET NULL` cannot be used. The second half introduces the **Entity–Relationship (ER) model**:

- why conceptual design (a "blueprint") matters
- entities, entity sets, attributes and relationships
- ER diagram notation
- degree of relationships
- types of attributes
- mapping cardinalities (1:1, 1:N, N:1, M:N)

It ends with a fully worked **one-to-one** example, *HOD manages Department*: the ER diagram, its SQL implementation, and the choice of primary key and `UNIQUE` constraint in the relationship table.

> **Note on the transcript:** The ASR garbled many terms. Corrections used throughout: "a basin / a dason / a bread" → **updation (update)**; "reference table" vs "refers to table" → **referenced** vs **referencing**; "delete set now" → **`SET NULL`**; "no exception" → **`NO ACTION`**; "eclipse" → **ellipse**; "rule number" → **roll number**; "drive attributes" → **derived attributes**; "ternally" → **ternary**. Inferred values are flagged with *(inferred)*.

---

## 1. Referential Integrity: Which Operations Can Violate It?

### 1.1 Setup and the core condition

- **Referenced table** = **parent** table = **base** table. It holds the primary key.
- **Referencing table** = **child** table. It holds the foreign key.
- **Foreign-key condition:** every value in the foreign-key column of the child must appear in the referenced (primary-key) column of the parent. In set terms:

```math
\pi_{SID}(\text{Study}) \subseteq \pi_{SID}(\text{Student})
```

**Running example** *(table/column names inferred from the spoken description)*:

**Student** (referenced / parent):

| SID |
|---|
| 2 |
| 3 |
| 5 |
| 4 |
| 6 |

**Study / Course enrolment** (referencing / child). Student 4 studies course C4 "C Programming". Student 5 studies a course, apparently "Operating System" *(inferred)*.

| SID | CID |
|---|---|
| 5 | … |
| 4 | C4 |

So the foreign-key values $`\{5, 4\} \subseteq \{2, 3, 5, 4, 6\}`$, and the constraint is satisfied.

### 1.2 Operations on the referenced (parent) table

| Operation | Effect | Reasoning / example |
|---|---|---|
| **Insert** | **Will not** cause a violation | If $`A \subseteq B`$ then $`A \subseteq B \cup X`$. Adding students 7, 8, 9 keeps $`\{5,4\} \subseteq \{2,3,5,4,6,7,8,9\}`$. |
| **Delete** | **May** cause a violation | Deleting a row that no child row references is fine (which student was used is not clear in the recording). Deleting student 4 is a problem: 4 is still in the child table "studying C4 – C Programming" but is no longer a student of the university. |
| **Update** | **May** cause a violation | Same logic as delete: changing a parent key that a child references orphans the child. |

The class was split between "yes" and "no" on deletion. The instructor's answer was "**may** create a problem": it depends on whether the deleted row is referenced.

### 1.3 Operations on the referencing (child) table

| Operation | Effect | Reasoning / example |
|---|---|---|
| **Insert** | **May** cause a violation | Inserting a row with SID 5 (e.g. 5 takes a new course C5) is fine because 5 exists in the parent. Inserting SID 7 is a problem because $`7 \notin \{2,3,5,4,6\}`$. |
| **Delete** | **Will not** cause a violation | If $`A \subseteq B`$ then $`A - X \subseteq B`$. Removing 5 leaves $`\{4\} \subseteq \{2,3,5,4,6\}`$. |
| **Update** | **May** cause a violation | Updating 5 → 55 is a problem because 55 is not in the parent. Updating 5 → 2 is fine because 2 is in the parent. |

### 1.4 Mnemonic: "DDU" and "GUI"

This was taught as an easy way to remember the results above.

- **Referenced** ends in **D** → **D-DU**: in the referenced table, **D**eletion and **U**pdation may cause problems. Insertion never does.
- **Referencin*g*** ends in **G** → **G-UI** (like "GUI"): in the referencing table, **U**pdation and **I**nsertion may cause problems. Deletion never does.

### 1.5 Referential actions (handling violations)

Deletion and update in the **referenced** table may cause violations ("DDU"). SQL lets you specify what happens:

**ON DELETE**
- **`ON DELETE CASCADE`**: if a referential-integrity violation would occur, delete the corresponding rows from **both** tables.
  - Example: student 5 (ASR "phi", most likely roll number 5) leaves the university. Deleting 5 from the parent also deletes 5's enrolment rows (e.g. in Operating System) from the child.
  - "Cascade" literally means the change propagates onward.
- **`ON DELETE NO ACTION`** (restrict): if the deletion would cause a violation, the deletion is **not allowed**.
- **`ON DELETE SET NULL`**: delete the parent row, and set the corresponding foreign-key values in the child to `NULL`.

**Class question: can we always apply `ON DELETE SET NULL`?** **No.**
- A foreign key always references a primary key, but the foreign key **may itself be (part of) the primary key** of the referencing table.
- A primary key can never be `NULL` (entity integrity).
- So when the foreign-key column is also a primary key, `SET NULL` cannot be applied. The instructor called this "a very interesting question".

**ON UPDATE**
- **`ON UPDATE CASCADE`**: update the value in both tables.
- **`ON UPDATE NO ACTION`**: do not allow the update.
- **`ON UPDATE SET NULL`**: e.g. updating 5 → 55 in the parent sets the child's matching value to `NULL`.

**Violations caused in the referencing table** ("GUI": insert/update) are simply **rejected** (restricted).

An illustrative DDL sketch *(not dictated verbatim; table and column names are inferred)*:

```sql
CREATE TABLE Study (
    SID INT,
    CID VARCHAR(10),
    PRIMARY KEY (SID, CID),
    FOREIGN KEY (SID) REFERENCES Student(SID)
        ON DELETE CASCADE      -- SET NULL is impossible here: SID is part of the PK
        ON UPDATE CASCADE
);
```

**Wrap-up:** integrity constraints preserve the integrity of the data and help reduce redundancy. They also relate different tables together.

---

## 2. The Entity–Relationship (ER) Model

### 2.1 Purpose

- **ER** = **Entity–Relationship** model. It is used for (high-level, conceptual) **database design**.
- **Blueprint analogy:** before constructing a building you need a good blueprint. Otherwise, discovering mistakes later forces costly deconstruction and reconstruction. Likewise, rebuilding a finished database is expensive, so you design first.
- The ER model is a **logical representation** of the database. It has an associated **diagrammatic representation** that expresses the overall logical structure.
- **Main components:** entities, attributes, relationships.

### 2.2 Entities, attributes, relationships

- **Entity:** any real-world object that has an existence, e.g. *Student, Course, Faculty/Instructor*. For an e-commerce startup: *Customer, Product, Purchase*.
- **Attribute:** a property or characteristic of an entity.
  - Student: roll number, name, address, …
  - Course: course ID, course name, credits.
  - The primary key is shown **underlined**.
- **Relationship:** an association among entities. For example, Student **studies** Course. It is implemented as a connecting (association) table, e.g. a *Study* table.

### 2.3 Entity vs entity set

- **Entity set:** a collection of similar entities, e.g. the *Student* set {Rahul, Rohan, Sam, …} or the *Instructor* set (ID, name, salary).
- **Entity:** one specific member, e.g. one particular instructor, or the course "DBMS".
- The instructor uses "entity" and "entity set" **interchangeably** in this course ("do not get confused").

### 2.4 ER diagram notation (the convention followed in this course)

| Construct | Symbol |
|---|---|
| Entity (set) | **Rectangle** |
| Relationship (set) | **Diamond** |
| Attribute | **Ellipse (oval)** |
| Primary-key attribute | Attribute name **underlined** |
| Derived attribute | **Dashed (dotted) ellipse** |
| Multivalued attribute | **Double ellipse** |
| "One" side of a relationship | **Directed line (arrow)** |
| "Many" side of a relationship | **Undirected line** |

An alternative textbook style lists attributes inside the entity rectangle. It was shown but is not followed in this course.

**Example diagrams:**

1. **Student –(Studies)– Course**
   - Student has attributes SID (underlined) and SName.
   - Course has attributes CourseID (underlined) and CourseName.
2. **Instructor –(Advisor)– Student**
   - Instructor has attributes **ID** (PK), name, salary.
   - Student has attributes **ID** (PK), name, tot_cred (ASR "total can be tough"; *inferred* to be total credits).
3. **Relationship with its own attribute.** A relationship set can have attributes.
   - Example: a "since/date" attribute on the instructor–student supervision relationship.
   - The slide shows textbook-style sample data: instructors such as Crick and Katz supervising students such as Tanaka, Shankar and Zhang, each with a start date. The exact dates were garbled in the audio (they sounded like May 2008, 10 June 2007, 12 June 2016) *(inferred)*.

### 2.5 Degree of a relationship

- **Binary:** between two entity sets (e.g. Student–Course). Most relationships in databases are binary.
- **Ternary:** among three entity sets. Example: **proj_guide**, where an *Instructor* guides a *Student* on a *Project*.

---

## 3. Types of Attributes

| Type | Definition | Examples from class |
|---|---|---|
| **Simple** | Cannot be divided further | Age |
| **Composite** | Can be divided into sub-parts | Name → first, middle, last name. Address → house no., street, town/city, state, country |
| **Single-valued** | Exactly one value per entity | Roll number, date of birth |
| **Multivalued** | Can hold multiple values | Phone number, email address, skills, address (correspondence + permanent) |
| **Complex** | **Composite and multivalued** | **Address**: divisible into parts *and* a student can have several addresses |
| **Stored** | Cannot be derived; stored as fixed data | Date of birth, roll number |
| **Derived** | Can be computed from other attributes | Age (from DOB). Year of joining (from roll number) |
| **Key** | Unique, identifying attribute (primary key) | Roll number / registration number |
| **Non-key** | All other attributes | Name, address, … |

- **Domain (value set):** the set of permitted values for an attribute, e.g. valid roll-number values.
- **Diagram reminder:** derived → dashed ellipse; multivalued → double ellipse; key → underlined.

---

## 4. Mapping Cardinalities (Binary Relationships)

**Mapping cardinality** expresses the number of entities to which another entity can be associated via a relationship set. It is mostly used for binary relationships. Between entity sets $`A`$ and $`B`$ (e.g. Student and Course) it must be one of four types.

**1. One-to-one (1:1)**
- An entity in $`A`$ is associated with **at most one** entity in $`B`$.
- An entity in $`B`$ is associated with **at most one** entity in $`A`$.
- Some entities may not participate at all. That is allowed; "at most" constrains only those that do.

**2. One-to-many (1:N)**
- An entity in $`A`$ can be associated with **many** entities in $`B`$.
- An entity in $`B`$ is associated with **at most one** entity in $`A`$.
- Example: $`a_1`$ is linked to $`b_1`$ and $`b_2`$, but each of $`b_1, \dots, b_5`$ has at most one partner in $`A`$.

**3. Many-to-one (N:1)**
- An entity in $`A`$ is associated with **at most one** entity in $`B`$.
- An entity in $`B`$ can be associated with **many** entities in $`A`$.
- Example: $`a_1, a_2`$ are both linked to $`b_1`$, and each $`a_i`$ has only one partner.

**4. Many-to-many (M:N)**
- No restriction on either side.

### Worked check: is this Study relation one-to-one?

| SID | CID |
|---|---|
| S1 | C1 |
| S1 | C2 |

- **Answer: No.** S1 studies two courses, but 1:1 requires that each student studies at most one course *and* each course is studied by at most one student.
- **Rule of thumb:** in a 1:1 relationship table, **neither** SID nor CID may repeat.

**Implementation note:** each entity becomes a table (Student(SID, SName), Course(CID, CName)). The relationship becomes a table Study(SID, CID), where SID references Student and CID references Course.

---

## 5. Worked Example: "HOD manages Department" (1:1)

### 5.1 Requirement

- An HOD manages **at most one** department.
- A department is managed by **at most one** HOD.
- So the cardinality is **one-to-one**.

### 5.2 ER diagram (in words)

- **Entity HOD** (rectangle), with attributes (ellipses):
  - **HID** (primary key, underlined)
  - HOD name
- **Entity Department** (rectangle), with attributes:
  - **DID** (primary key, underlined)
  - department name
- **Relationship Manages** (diamond) connects HOD and Department.
- **Both** connecting lines are **directed arrows**, because both sides are "one".

### 5.3 Implementation as tables

**HOD**

| HID | HName |
|---|---|
| 1 | … |
| 2 | … |
| 3 | … |
| … | XYZ |

**Department**

| DID | DName |
|---|---|
| A | … |
| B | … |
| C | … |
| D | … |

**Manages** (relationship table). HID is a foreign key referencing HOD(HID). DID is a foreign key referencing Department(DID).

| HID | DID |
|---|---|
| 1 | A |
| 2 | B |
| 3 | C |

Some HODs and departments (e.g. HOD "XYZ", department D) need not appear in Manages. Non-participation is allowed.

**Invalid states for 1:1:**
- $`(1, A), (2, A)`$ is invalid: department A would be managed by two HODs, so DID cannot repeat.
- $`(1, A), (1, C)`$ is invalid: HOD 1 would manage two departments, so HID cannot repeat.

### 5.4 Primary key of the relationship table (class question)

- In a 1:1 relationship, **both HID and DID are unique** in *Manages*.
- Therefore **either HID or DID** can be chosen as the primary key. A composite key is unnecessary.
- **Follow-up question:** if HID is made the primary key, what extra condition is needed on DID?
  - **Answer:** declare **DID as `UNIQUE`**.
  - A table can have only one primary key, and without the `UNIQUE` constraint DID values could repeat, breaking 1:1.
  - Both columns remain foreign keys.

```sql
CREATE TABLE HOD (
    HID   INT PRIMARY KEY,
    HName VARCHAR(50)
);

CREATE TABLE Department (
    DID   VARCHAR(10) PRIMARY KEY,
    DName VARCHAR(50)
);

CREATE TABLE Manages (
    HID INT PRIMARY KEY,               -- no HOD manages two departments
    DID VARCHAR(10) UNIQUE,            -- no department has two HODs
    FOREIGN KEY (HID) REFERENCES HOD(HID),
    FOREIGN KEY (DID) REFERENCES Department(DID)
);
```

*(The instructor said HID could be integer or string and DID a string. The exact data types and column names are inferred.)*

---

## 6. Points Flagged as Important / Likely to Be Tested

No explicit exam or assignment announcement was made. The instructor stressed the following and checked them with in-class chat quizzes:

- **Which operations may violate referential integrity.** Use the **DDU / GUI** mnemonic:
  - Referenced table: delete and update may; insert never.
  - Referencing table: insert and update may; delete never.
- The distinction between **"will" vs "may"** cause a problem. Most answers are "may".
- **Why `ON DELETE SET NULL` cannot always be used:** a foreign key that is part of the primary key cannot be `NULL`.
- **Attribute types,** especially **complex = composite + multivalued** (address), and the diagram symbols: dashed ellipse for derived, double ellipse for multivalued, underline for key.
- **Recognising cardinality from a relationship table.** For 1:1, neither column may repeat.
- **For a 1:1 relationship table:**
  - Either foreign key can be the primary key.
  - The other must be declared **`UNIQUE`**.

<!-- nav -->
← [Session 3 (2026-12-08)](DSM-206-3_2026-12-08_Nagendra-Kumar.md) · [All lectures](./) · [Session 5 (2026-12-10)](DSM-206-5_2026-12-10_Nagendra-Kumar.md) →
<!-- /nav -->
