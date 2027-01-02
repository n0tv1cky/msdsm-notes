---
course: DSM 206
date: 2026-12-10
start: 7:00pm
session: "5"
faculty: Nagendra Kumar
---

<!-- nav -->
← [Session 4 (2026-12-08)](DSM-206-4_2026-12-08_Nagendra-Kumar.md) · [All lectures](./) · [Session 6 (2026-12-14)](DSM-206-6_2026-12-14_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 Database Management Systems: Lecture Notes

**Session:** DSM-206-5 · 10 Dec 2026 · Instructor: Nagendra Kumar
**Topic:** ER Model (recap), cardinality mapping to tables, participation constraints, weak entity sets, ER-diagram minimisation

> **About these notes:** They are reconstructed from an ASR transcript. Terms the speech-to-text garbled have been corrected, for example "eclipse" → ellipse, "yd" → OID, "joints" → joins, "primary game" → primary key, "relational database matrix system" → relational database *management* system. Table and column names, data types and sample values that the lecture only partly stated are marked **[inferred]**.

---

## 1. Overview

The session finished the Entity–Relationship (ER) model chapter. It opened with a quick recap of what an ER model is and why it is used: it is the blueprint of a database. It then reviewed entities, attributes, relationships and the four cardinality ratios (1:1, 1:N, N:1, M:N). For each cardinality the instructor showed how the ER diagram becomes relational tables: one table per entity plus an association (relationship) table holding foreign keys. He then explained how to choose the association table's primary key. The answer is one key from either side for 1:1, the "many" side's key for 1:N, and a composite key for M:N.

The next topics were total vs partial participation and a brief definition of weak entity sets. The session then turned to the trade-off between having many tables (fewer anomalies but costly joins) and having few tables. This led to **ER-diagram minimisation**, meaning rules for when association tables can be merged into entity tables. The session closed with a student-led recap of the whole chapter. The next class starts **Relational Algebra**.

---

## 2. Topics Covered (in teaching order)

### 2.1 Why the ER model?

- An ER model is a **blueprint of a database**, created *before* implementing it.
- Analogy: you draw a blueprint before building a house. Otherwise you discover too late that rooms are in the wrong place or that it should have been east-facing instead of west-facing.
- It can be drawn with pen and paper, PowerPoint, or any diagramming tool.
- **E** = Entity, **R** = Relationship.

### 2.2 Core terminology (recap)

| Term | Meaning | Example (university database) |
|---|---|---|
| **Entity** | A real-world object with an independent, distinct existence | A particular student, course, faculty member |
| **Entity set** | The collection of all entities of one type | All instructors → the *Instructor* entity set |
| **Attribute** | A property of an entity | Student: roll number, name, address, courses taken |
| **Relationship** | An association between entities | Student *studies* Course |
| **Descriptive attribute** | An attribute belonging to the relationship itself | The *advisor* relationship can have a `since` attribute |

**Notation (Chen-style, as used in class):**

- Entity set → **rectangle**
- Attribute → **ellipse**
- Primary-key attribute → **underlined** name inside the ellipse
- Relationship → **diamond** (it may have its own descriptive attributes)

**Degree of a relationship:**

- Most relationships are **binary**: Student studies Course, HOD manages Department, Customer places Order.
- A relationship can involve more entity sets. Example: a *project guide* relationship among Instructor, Student and Project is **ternary**.

### 2.3 Types of attributes (quick recap)

- **Simple**: cannot be divided further.
- **Composite**: can be divided further.
- **Single-valued**: holds only one value (e.g. name).
- **Multi-valued**: can hold multiple values.
- **Complex**: both composite **and** multi-valued.
  - Example: *Address*. It is multi-valued because a person can have a correspondence address and a permanent address.
  - It is also composite because it splits into house no., street, town, city, state, country.

### 2.4 Cardinality (mapping cardinalities)

Let A and B be two entity sets.

| Cardinality | An entity in A relates to… | An entity in B relates to… |
|---|---|---|
| **One-to-one (1:1)** | at most one in B | at most one in A |
| **One-to-many (1:N)** | many in B | at most one in A |
| **Many-to-one (N:1)** | at most one in B | many in A |
| **Many-to-many (M:N)** | many in B | many in A |

**Diagram convention used in class:**

- A **directed line (arrow)** goes towards the "one" side.
- An **undirected line** goes towards the "many" side.

So a 1:1 relationship has arrows on both sides, and an M:N relationship has plain lines on both sides.

---

### 2.5 One-to-one: HOD *manages* Department

**ER description**

- Entity **HOD**, attributes **HID** (PK, underlined) and HName.
- Entity **Department**, attributes **DID** (PK) and DName.
- Relationship **Manages** (diamond), with arrows on both sides.
- Constraint: an HOD manages at most one department, and a department is managed by at most one HOD.

**Implementation: three tables.** The Manages table holds the primary key of each side as a foreign key.

> Recall the definition: a **foreign key** is an attribute (or set of attributes) that refers to the **primary key** of the same or another table. That is why HID and DID, which are PKs in their own tables, are carried into Manages.

```sql
-- Column names and data types are [inferred]
CREATE TABLE HOD (
    HID    INT PRIMARY KEY,
    HName  VARCHAR(50)
);

CREATE TABLE Department (
    DID    VARCHAR(10) PRIMARY KEY,
    DName  VARCHAR(50)
);

CREATE TABLE Manages (
    HID INT,
    DID VARCHAR(10),
    PRIMARY KEY (HID),          -- either HID or DID may be chosen as PK
    UNIQUE (DID),               -- the other must be declared UNIQUE
    FOREIGN KEY (HID) REFERENCES HOD(HID),
    FOREIGN KEY (DID) REFERENCES Department(DID)
);
```

**Sample Manages data (values [inferred], from the example of HOD 1, 2, 3 and departments A, B, C):**

| HID | DID |
|---|---|
| 1 | A |
| 2 | B |
| 3 | C |

Department names used in the example: CSE, Mechanical, Electrical.

**Key reasoning:**

- Could HID = 1 appear twice, e.g. (1, A) and (1, B)? **No.** That would mean HOD 1 manages two departments, which violates 1:1.
- By the same argument, DID cannot repeat.
- So **both columns are unique**, and the PK can be **either HID or DID**.
- Whichever you pick as PK, declare the other `UNIQUE`. Otherwise someone inserting data could duplicate it and silently break the 1:1 constraint.

---

### 2.6 One-to-many: Customer *gives* Order (in-class exercise)

**ER description**

- **Customer**: attributes **CID** (PK) and CName.
- **Order**: attributes **OID** (PK, always unique, like an invoice ID) and OName.
- Relationship **Gives** is 1:N:
  - A customer can give many orders.
  - An order belongs to at most one customer.
  - The arrow points to Customer (the "one" side); the line to Order is undirected.

**Association table:** Gives(CID, OID). Each column is a foreign key to its entity table.

**Sample data (as used in class):**

| CID | OID |
|---|---|
| 1 | A |
| 1 | B |
| … | C |

**Choosing the primary key:**

- Customer 1 appears with both A and B, so **CID repeats**.
- An order belongs to at most one customer, so **OID never repeats**.
- Therefore **PK of Gives = OID**.
- Many students answered CID in the chat. The instructor showed it is wrong using the logic above.

```sql
-- [inferred] syntax; "Order" is a reserved word in SQL, so the table is named Orders
CREATE TABLE Gives (
    CID INT,
    OID VARCHAR(10) PRIMARY KEY,
    FOREIGN KEY (CID) REFERENCES Customer(CID),
    FOREIGN KEY (OID) REFERENCES Orders(OID)
);
```

**Student Q&A points:**

- *"Doesn't the PK depend on the use case?"* Yes, it always depends on the scenario. Here OID is defined as globally unique, so OID is the PK. In other scenarios (see M:N) a combination of attributes may be needed.
- *"Two customers can buy the same product, so won't the order ID repeat?"* No. The **order name** (e.g. "HP laptop") may repeat, but each transaction gets a **unique order ID**, like an invoice ID.
- **Composite primary key:** if no single attribute can uniquely identify records, a combination of attributes is used as the PK.

**Memory rule (stated by the instructor):**

> In a 1:N (or N:1) relationship, the association table's primary key comes from the **"many" side**.

### 2.7 Many-to-one

- This is simply 1:N reversed.
- Generic version: entity sets A and B with keys AID and BID.
  - Each B entity associates with at most one A entity.
  - So BID never repeats in the association table.
  - **PK = BID**, the key of the side that relates to at most one entity.
- The instructor's advice: remember these rules through the **diagrams/pictures**, not by rote.

---

### 2.8 Many-to-many: Instructor *advisor* Student

**ER description**

- **Instructor**: attributes **IID** (PK), IName, ISalary.
- **Student**: attributes **SID** (PK), SName, STotCred (total credits).
- Relationship **Advisor** is M:N, with undirected lines on both sides:
  - An instructor can advise many students.
  - A student can have many instructors.

**Association table:** Advisor(IID, SID).

**Sample data (as drawn in class; instructor names X, Y, Z):**

| IID | SID |
|---|---|
| 1 | A |
| 1 | B |
| 2 | B |

- IID repeats (1 appears twice), and SID repeats (B appears twice).
- No single attribute is unique, so **PK = (IID, SID)**, a **composite primary key**.

```sql
-- [inferred] syntax
CREATE TABLE Advisor (
    IID INT,
    SID VARCHAR(10),
    PRIMARY KEY (IID, SID),
    FOREIGN KEY (IID) REFERENCES Instructor(IID),
    FOREIGN KEY (SID) REFERENCES Student(SID)
);
```

**Summary: PK of the association table**

| Cardinality | PK of association table |
|---|---|
| 1:1 | Either side's key; the other is declared `UNIQUE` |
| 1:N / N:1 | Key of the "many" side |
| M:N | Composite of both keys |

---

### 2.9 Total vs partial participation

- **Total participation**: *every* entity in the set participates in at least one relationship instance.
  - The instructor said it is shown with "double arrows". In standard Chen notation it is a **double line** **[clarified]**.
- **Partial participation**: some entities may not participate. This is optional.

**Example (Instructor advises Student):**

- Student side is **total**: students A, B and C *must* each have an advisor.
- Instructor side is **partial**: instructors 1 and 2 advise students, but instructor 3 advises nobody. This is allowed.

**Example (handwritten notes, Employee *manages* Department):**

- Department side is **total**: every department must have a managing employee.
- Employee side is **partial**: some employees manage no department.

### 2.10 Weak entity set

- The lecture defined it as an entity set that **does not have a primary key of its own**.
- During ER design you may create such entities. When implementing in an RDBMS, every table must have a primary key.
- The lecture's fix was to merge the weak entity set with its relationship set so that it gains a key.
- **[Note]** The standard textbook treatment, given for reference only: a weak entity set has a **partial key (discriminator)**. Its PK is formed from the owner entity's PK plus that discriminator, through an *identifying relationship*. In diagrams it is shown with a double rectangle and a double diamond.

### 2.11 Cost of many tables: joins

- From the introductory lecture: one big table (e.g. employees and departments together) causes **insertion, deletion and update anomalies**.
  - Splitting into Employee, Department and an association table reduces these anomalies.
- **Trade-off:** retrieving information now requires jumping between tables through foreign keys, i.e. **joins**.

**Worked example:** "Find the name of the instructor who advises student A."

1. Look in Advisor for SID = A. This gives IID = 1.
2. Look in Instructor for IID = 1. This gives the name **X**.

In relational algebra **[illustrative; RA is formally covered next class]**:

```math
\pi_{\text{IName}}\big(\sigma_{\text{SID}='A'}(\text{Advisor} \bowtie \text{Instructor})\big)
```

**Why joins are expensive:** conceptually, every row of one table is combined with every row of the other (a Cartesian product), and the result is then searched. A 3-row table with a 4-row table gives

```math
3 \times 4 = 12 \text{ combined rows.}
```

- Analogy: a building with many rooms. If you forget which room your bag is in, you must search every room.
- **Goal of ER minimisation:** keep anomalies low *and* reduce the number of tables, which lowers overhead and complexity.

---

### 2.12 ER-diagram minimisation

#### (a) One-to-one: Employee *manages* Department

**Tables [values partly inferred]:**

**Employee** (EID PK, EName): E1, E2, E3

**Department** (DID PK, DName): D1, D2, D3, D4

**Manages** (EID, DID, since). `since` is a descriptive attribute of the relationship, so it is stored in the association table. The PK is DID (EID could also be used), with EID declared `UNIQUE`.

| EID | DID | since |
|---|---|---|
| E1 | D1 | … |
| E2 | D2 | … |
| E3 | D3 | … |

- A version of Manages where a DID repeats is **incorrect**, because DID is the PK.

**Step 1: merge Manages into Department.** This works because the two tables share the same PK, DID.

**DeptManages** (DID PK, DName, EID, since):

| DID | DName | EID | since |
|---|---|---|---|
| D1 | … | E1 | … |
| D2 | … | E2 | … |
| D3 | … | E3 | … |
| D4 | … | NULL | NULL |

- D4 has no manager, so EID and since are NULL. This is fine because the PK (DID) is never NULL.
- Result: three tables become **two**.

**Step 2: can Employee also be merged in?**

- In the example above it seems to work: add an EName column, since every employee manages exactly one department.
- In general it fails. Add an employee **E4** who manages no department. E4's row would need DID = NULL, but **a primary key cannot be NULL**.
- **Condition for reducing 1:1 to a single table:** at least one side must have **total participation**. Both sides being total is also fine.
  - Example: if every employee manages some department (Employee side total), no employee like E4 exists. All employees fit into DeptManages.
  - In that case DID remains the PK and EID is a nullable `UNIQUE` column (as for D4) **[clarification]**.
- A student asked why E4 can't simply be kept with NULL DID and since. Answer: E4 manages nothing, so it need not appear in Manages at all. It only causes trouble if forced into a merged table whose PK is DID.

#### (b) One-to-many: Employee *manages* Department

Here an employee can manage many departments, and a department is managed by at most one employee.

**Manages** (EID, DID), with **PK = DID** (the "many" side):

| EID | DID |
|---|---|
| E1 | D1 |
| E1 | D2 |
| E2 | D3 |

- D4 is unassociated, and E3 manages nothing **[inferred from the discussion]**.
- **Merge Manages with Department: yes.** Both have PK DID, so the result is Department(DID PK, DName, EID). D4 gets NULL EID.
- **Merge with Employee: no.** E3, who manages nothing, would need a NULL DID, and DID is the PK. This violates the constraint.

**Rule of thumb:** two tables with the **same primary key** can be merged.

#### (c) Many-to-many

- Manages(EID, DID) has PK (EID, DID), while Department's PK is DID alone.
- **They cannot be merged**, and neither can Employee. The association table must stay separate.

**Minimisation summary**

| Cardinality | Minimum number of tables |
|---|---|
| 1:1 | 2, or **1** if at least one side has total participation |
| 1:N / N:1 | 2: merge the association table into the "many"-side entity table |
| M:N | 3: no merging possible |

---

### 2.13 Chapter recap (student-led, confirmed by the instructor)

- **Primary key**: unique and NOT NULL.
- **Candidate key**: unique. The PK is one chosen candidate key (unique and not null).
- **Super key**: any superset of a candidate key. A counting formula for super keys was recalled.
  - The transcript says "2 to the power n minus 1", which is ambiguous.
  - The commonly used result: for a relation with $`n`$ attributes and a single-attribute candidate key, the number of super keys is $`2^{n-1}`$.
  - $`2^n - 1`$ is the number of non-empty attribute subsets.
  - **[Check against your earlier notes.]**
- **Foreign key**: an attribute (or set) that references the primary key of the same or another table.
- **Referenced vs referencing table**: what can break on insertion, deletion and update. Leads to **referential integrity**.
- **ER model**: entity, entity set, attributes, relationships/associations, cardinality.
- Implementing ER diagrams in SQL, filling sample values, and **ER-diagram minimisation**.

---

## 3. Exam / Assignment Pointers

No explicit "this will be on the exam" statement was made. The instructor repeatedly emphasised and quizzed the following points:

- **PK of the association table** for 1:1 (either key, the other `UNIQUE`), 1:N (the "many"-side key) and M:N (composite). Be able to justify it by checking which column can repeat.
- **Filling sample tables** consistent with a given cardinality, and spotting invalid rows (e.g. a repeated DID when DID is the PK).
- **Merging rules:**
  - Tables with the same PK can merge.
  - 1:1 can go down to one table only if at least one side has total participation.
  - M:N cannot be merged.
- **Total vs partial participation** and its notation.
- **Practice:** install MySQL and write the `CREATE TABLE` statements for each example.
- **Next class:** Relational Algebra.

<!-- nav -->
← [Session 4 (2026-12-08)](DSM-206-4_2026-12-08_Nagendra-Kumar.md) · [All lectures](./) · [Session 6 (2026-12-14)](DSM-206-6_2026-12-14_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->
