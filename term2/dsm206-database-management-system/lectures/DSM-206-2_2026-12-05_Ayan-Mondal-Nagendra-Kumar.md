---
course: DSM 206
date: 2026-12-05
start: 10:45 am
session: "2"
faculty: Ayan Mondal, Dr. Nagendra Kumar
---

<!-- nav -->
← [Session 1 (2026-12-03)](DSM-206-1_2026-12-03_Nagendra-Kumar.md) · [All lectures](./) · [Session 3 (2026-12-08)](DSM-206-3_2026-12-08_Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 Database Management Systems: Session 2 Study Notes

**Session file:** DSM-206-2, 2026-12-05
**Instructors:** Ayan Mondal / Nagendra Kumar

> **About these notes:** They were reconstructed from a noisy speech-to-text transcript, so ASR errors on DBMS terms have been corrected. For example, "connected key" was corrected to **candidate key**, "EFT code" to **E. F. Codd**, "skill" to **SQL**, "phi" to **file**, "OLTP vs OLTP" to **OLAP vs OLTP**, and "association room mining" to **association rule mining**. Anything **inferred** (a table name, column, value or date that was not clearly stated) is marked ⚠️.

---

## 1. Overview

The session began with a recap of Lecture 1. It then finished the introductory chapter, covering:

- data abstraction (physical, logical and view levels);
- the three-schema architecture (external, conceptual/logical and physical schemas) and the meaning of an instance;
- logical and physical data independence;
- data models (hierarchical, network, relational, ER, XML);
- the relational model, with DDL and DML illustrated by a `CREATE TABLE` example;
- the data dictionary.

A large part of the lecture explained **why database design matters**. It used a single combined instructor–department table to demonstrate **insertion, deletion and update anomalies**, and showed how splitting it into three tables removes them, at the cost of needing joins. The session then compared **OLAP and OLTP** (with association rule mining and loan prediction as examples), gave a short **history of databases**, and listed the **recommended textbooks**. Finally it started Chapter 2 (integrity constraints and the ER model). This part defined relation, attribute, tuple, atomicity and domain, and ended with an interactive discussion of which student-table attributes can serve as a **candidate key**.

---

## 2. Topics Covered (in order taught)

### 2.1 Recap of Lecture 1

- Data compared with information; database, DBMS and database system (database system = database + DBMS).
- Applications of databases, e.g. the IRCTC railway-booking database and student databases.
- Advantages of a database system over a file system:
  - better access to data (in file systems, data is difficult to access);
  - reduced data redundancy;
  - fewer inconsistencies;
  - handling of concurrent access by multiple users (illustrated with IRCTC bookings).
- Database users and roles ⚠️ (the transcript said "role basics").
- Database architecture: **two-tier** and **three-tier** architecture.

### 2.2 Data Abstraction

**Definition:** Data abstraction means **hiding irrelevant internal details of the database from users**.

There are two reasons for it:

1. **Usability.** Users want their data quickly and efficiently. They do not care about file names, indexing or table structure.
2. **Security.** Administrators do not want to reveal internal details. For example, an IRCTC user can check trains and seats, but cannot see how many tables exist or how they are connected.

There are three levels of abstraction:

| Level | What is hidden from the user | Example |
|---|---|---|
| **Physical level** (lowest) | How and where data is actually stored: file names, indexing, storage location, memory, size | Which file stores the student records and how it is indexed |
| **Logical level** | What tables exist, their names, their attributes (columns), and how the tables are related | Student table (student ID, roll no., name, …), Faculty table (faculty ID, salary, courses, …), Course table |
| **View level** (highest) | Each user sees only their own view; views irrelevant to them are hidden | Students cannot see faculty salaries; a student's view is different from the faculty's or admin's view |

The diagram described in class stacked these levels: **view level** at the top (separate views for student, faculty and admin), then the **logical level**, then the **physical level** at the bottom.

### 2.3 Schema and the Three-Schema Architecture

- **Schema:** a framework that describes the **structure** of a database system. Schemas are used to achieve abstraction.
- The **three-schema architecture** was introduced in **1975** (this is the ANSI/SPARC architecture ⚠️; the name was not stated in class). It divides the database into levels and separates user applications from the physical database. In other words, it hides *how* and *where* data is stored.

The three schemas are:

1. **External schema (view level).** This is how each user sees the database. In a university database, students, faculty, admin and staff each have a different view.

2. **Logical / conceptual schema.** This defines the tables, the attributes of each table, and how the tables are connected. The university example given in class had three tables:
   - **Student**: roll number, name, address, course, contact.
   - **Course**: course ID, course name, course syllabus, course credit.
   - **Association (enrollment) table** linking students to courses: (student roll number, course ID).

   Example rows from class:

   | Roll No. | Course |
   |---|---|
   | 1 | DBMS |
   | 2 | CN (Computer Networks) |
   | 3 | OS (Operating Systems) |

3. **Physical schema.** This is the overall physical structure: file names, indexing, size and storage location.

- **Instance:** the actual values stored in the database **at a particular point in time**. A schema is the structure, while an instance is a snapshot of the data.

### 2.4 Data Independence

**Definition:** Data independence means that changing one level of the database should not affect the other levels.

- **Logical data independence.** Modifying the **logical schema** should **not affect the external view** of users.
  - Example: Gmail or IRCTC databases are updated regularly, yet the user's view stays largely the same.
  - Example: a university originally keeps everything (student ID, faculty ID, course details, …) in **one table**, and later splits it into **two or three tables**. Users clicking the same option should still see the same details.
- **Physical data independence.** Changing the **physical storage** (moving data to another location, or changing the indexing) should **not affect the logical schema or the user views**.

### 2.5 Data Models

**Definition:** A data model is a collection of tools for describing:

- the data;
- the relationships between data (e.g. students *study* courses);
- data semantics;
- **data constraints**, such as primary key and foreign key, which ensure integrity (covered in detail later).

The types of data model discussed were:

| Model | Description |
|---|---|
| **Hierarchical** | Used long ago, before relational databases. Data is stored as a **tree** (parent and child nodes). |
| **Network** | Data is stored in **graph** form, so loops are possible. |
| **Relational** | Data is stored in **tables**. This is the foundation of the course. |
| **Entity–Relationship (ER)** | Describes entities and how tables/entities are connected. |
| **Object-based** ⚠️ | The transcript is garbled here ("we were in destination"). It probably refers to object-based / object-relational models. |
| **Semi-structured (XML)** | Currently in use. |

### 2.6 The Relational Model

- Data is stored as **tables**. The textbook-style examples were:
  - an **instructor** table (ID, name, dept\_name, salary);
  - a **department** table (dept\_name, building, budget).
- Tables are managed using two sub-languages: **DDL** (defining structure) and **DML** (inserting, deleting, updating and querying data). Both are covered in detail in the SQL chapter.

### 2.7 Data Definition Language (DDL)

DDL is used to **define** the database: table names, attributes and their types. The example from class:

```sql
CREATE TABLE instructor (
    ID        CHAR(5),
    name      VARCHAR(20),
    dept_name VARCHAR(20),
    salary    NUMERIC(8,2)
);
```

⚠️ The transcript confirms these points:
- `ID` is a character type;
- `name` and `dept_name` are `VARCHAR` (string) with a maximum length of 20.

The `CHAR(5)` length and the `salary NUMERIC(8,2)` column are inferred from the standard textbook version of this example.

Points about the syntax:
- `CREATE TABLE` is a predefined keyword.
- `instructor` is the table name.
- `ID`, `name` and `dept_name` are columns (attributes).

**Data dictionary.** This stores **metadata**, i.e. *data about data*. It includes:
- schemas;
- integrity constraints (primary key, foreign key, candidate key);
- authorization (who can access what).

### 2.8 Data Manipulation Language (DML)

- Once tables exist (created with DDL), DML is used to **insert, delete, update and retrieve** data. For example, the `INSERT` command adds rows.
- DML is also called a **query language**. This course uses **SQL**.

```sql
-- Illustrative only (not dictated in class) ⚠️
INSERT INTO instructor VALUES ('98345', 'Kim', 'Elec. Eng.', 80000);
```

### 2.9 Database Design: Why It Matters

**Analogy:** before building a house, you draw a **blueprint** (rooms, floors, layout) and hand it to the builder. If you build without a design and later realise you forgot the kitchen, you must demolish and rebuild, which wastes time and resources. Databases are complex in the same way, so a good design must come **before** implementation. The design can be made on paper or with a graphical tool, and is then implemented in SQL.

Reasons students gave for why design is important (the instructor agreed with all three):

- to avoid storing the same information repeatedly (redundancy);
- to make it easy to scale as the data grows;
- to retrieve accurate data from different tables quickly.

A bad design leads to:
- insertion, deletion and update anomalies;
- inconsistencies;
- wrong values.

Decisions are made at several levels:
- **business decisions**: what data must be recorded (student ID, name, roll number, …);
- **designer / data scientist decisions**: which schema to use, whether to use one table or many, and how tables are connected;
- **physical decisions**: how the data is stored efficiently, e.g. with indexing.

### 2.10 Worked Example: Anomalies in a Single Combined Table

The design under discussion stores instructor **and** department information in one table. In the textbook this table is called `in_dep`. ⚠️ Only Kim's row and the department/building values mentioned in class are certain. Kim's salary of 80000 is taken from the standard textbook table. The Elec. Eng. budget was stated only as "85"; the full figure is not clear in the recording.

**InstDept**(<u>ID</u>, Name, Salary, DeptName, Building, Budget), with primary key **ID**.

| ID | Name | Salary | DeptName | Building | Budget |
|---|---|---|---|---|---|
| 98345 | Kim | 80000 ⚠️ | Elec. Eng. | Taylor | 85 ⚠️ |
| … | … | … | Comp. Sci. | Taylor | … |
| … | … | … | Comp. Sci. | Taylor | … |

**Discussion in class.** One student suggested splitting the table because scanning all columns is slow. Another asked whether splitting would *add* the cost of a join for a query like "names and departments of people with salary > 70,000". The instructor answered that **there is a trade-off**:
- more tables means less anomaly risk but more join and search complexity;
- one table means simple lookups, but the anomalies below appear.

**1. Deletion anomaly**
- Kim (ID 98345) leaves the organisation. Because ID is the primary key, Kim's whole row must be deleted.
- This **also deletes the Electrical Engineering department's building (Taylor) and budget (stated as "85" ⚠️; full figure not clear in the recording)**, even though the department still exists and new staff may join it later.
- A side question was whether Kim's record should be kept for history. The answer was that historical records can be moved to a separate **log/historical database** (see OLAP below). The operational table should stay small for fast day-to-day queries.

**2. Insertion anomaly**
- A new department (e.g. **Mechanical Engineering**, with its building and budget) cannot be inserted until at least one staff member belongs to it.
- This is because every row needs a primary key value (ID), and there is no staff ID to use.

**3. Update anomaly**
- "Comp. Sci." appears in **multiple rows**. If CS moves from the Taylor building to **Pod 1A**, every one of those rows must be changed.
- If one row is updated and another is missed, the data becomes **inconsistent**.

**The fix** (suggested by a student and confirmed by the instructor): store the department-to-building mapping in a separate table and link it with a **foreign key**. Concretely, create **three tables**.

#### Normalisation view (functional dependencies)

The FDs below are ⚠️ **added for clarity**. The lecture described this decomposition informally; formal normalisation comes later.

In the combined table:

```math
ID \rightarrow Name,\ Salary,\ DeptName
```

```math
DeptName \rightarrow Building,\ Budget
```

Therefore $`ID \rightarrow Building,\ Budget`$ holds only *transitively* through $`DeptName`$. This transitive dependency is the source of the redundancy and of all three anomalies.

The decomposition into three tables:

- **Staff**(<u>SID</u>, SName, Salary), with primary key SID;
- **Department**(<u>DeptName</u>, Building, Budget), with primary key DeptName. The instructor also mentioned that a department ID could be used, and that more columns could be added;
- **WorksIn**(<u>SID</u>, <u>DeptName</u>), with a **composite primary key** (SID, DeptName). SID is a foreign key to Staff, and DeptName is a foreign key to Department.

```sql
-- Schema reconstructed from the board description ⚠️ (types inferred)
CREATE TABLE Staff (
    SID     INT PRIMARY KEY,
    SName   VARCHAR(20),
    Salary  NUMERIC(8,2)
);

CREATE TABLE Department (
    DeptName VARCHAR(20) PRIMARY KEY,
    Building VARCHAR(20),
    Budget   NUMERIC(12,2)
);

CREATE TABLE WorksIn (
    SID      INT,
    DeptName VARCHAR(20),
    PRIMARY KEY (SID, DeptName),
    FOREIGN KEY (SID)      REFERENCES Staff(SID),
    FOREIGN KEY (DeptName) REFERENCES Department(DeptName)
);
```

Example data used on the board. ⚠️ The exact building and budget values per department were not all stated.

**Staff**

| SID | SName |
|---|---|
| 1 | … |
| 2 | … |
| 3 | Raul |

**Department**

| DeptName | Building | Budget |
|---|---|---|
| CS | … | … |
| EE | … | … |
| ME | … | … |
| EC (added later) | Pod 1A ⚠️ | … |

**WorksIn**

| SID | DeptName |
|---|---|
| 1 | CS |
| 2 | EE |
| 3 | EC |

How the three anomalies disappear:

| Anomaly | How the 3-table design handles it |
|---|---|
| **Insertion** | A new department (e.g. Electronics, EC) is inserted into **Department** alone; no staff is needed. When staff 3 later joins EC, add `(3, EC)` to **WorksIn**. |
| **Deletion** | If staff 2 leaves, delete SID 2 from **Staff** and the row `(2, EE)` from **WorksIn**. The **EE row in Department is untouched**, so the department's information is preserved. |
| **Update** | Renaming CS to **CSE** (Computer Science & Engineering), or changing its building, is done in **one place** in **Department**. ⚠️ In a real DBMS the foreign-key references in WorksIn would also need `ON UPDATE CASCADE`, or the rename must be handled through a surrogate department ID. |

**The cost of the fix is that joins are needed.** The question asked in class was: *"Find the name of the building where Raul works."*

The steps are:
1. Raul has SID 3 in **Staff**.
2. **WorksIn** shows that SID 3 works in **EC** ⚠️ (the transcript says "easy", most likely EC).
3. **Department** shows that EC is in building **Pod 1A**.

In relational algebra:

```math
\Pi_{Building}\left(\left(\sigma_{SName='Raul'}(Staff)\right) \bowtie WorksIn \bowtie Department\right)
```

The same query in SQL:

```sql
SELECT d.Building
FROM Staff s
JOIN WorksIn w    ON s.SID = w.SID
JOIN Department d ON w.DeptName = d.DeptName
WHERE s.SName = 'Raul';
```

**Takeaway:** more tables reduce insertion, deletion and update anomalies, but increase query complexity because tables must be joined. The instructor's analogy was that finding your bag in a house with 100 rooms is harder than in a house with one room. Good design balances these two concerns.

Two tools are used for design:
- the **Entity–Relationship (ER) model**, to *create* the design (entities, attributes and relationships, which later become tables);
- **normalisation theory**, to *test* whether a design is good or bad.

### 2.11 OLAP vs OLTP

Online processing systems capture, store, insert, delete and update data in a business environment, or aggregate historical data. There are two kinds:

- **OLTP (Online Transaction Processing)** works on current, real-time data.
- **OLAP (Online Analytical Processing)** works on historical data.

**Should historical data be deleted?** No. The bank example from class:
- Accounts opened in the 1960s may now be inactive, but their data is valuable for analytics, insights and AI/ML models.
- For example, a model trained on past borrowers can help decide whether to grant a loan, and at what interest rate.
- The guideline is to **keep historical data in a separate log or database** and keep current data in its own database.
- Roughly **95%** of the data may be historical and only about **5%** used day-to-day. Mixing them slows down every day-to-day query.

**Why size matters.** Search cost grows with the data size $`n`$. For example, binary search on a sorted array is

```math
O(\log n)
```

so as $`n`$ grows (from 100 to millions or billions), search time **increases**. (The instructor misspoke and said "decrease" in class; the cost increases with $`n`$.)

| Aspect | OLAP | OLTP |
|---|---|---|
| Full form | Online **Analytical** Processing | Online **Transaction** Processing |
| Data | Historical, past "experience" | Current, day-to-day |
| Orientation | **Subject-oriented** (e.g. loan default prediction) | **Application-oriented** (e.g. deposit, withdraw, fetch balance) |
| Purpose | Decision making and analysis | Day-to-day operations (insert, delete, update) |
| Size | Huge (TB to PB) | Relatively small |
| Users | Managing directors, managers | Bank managers, clerks |
| Access | Mostly **read** | **Read and write** |

**Classification exercises from class:**

- **Association rule mining**: **OLAP**. Supermarkets such as DMart or Reliance Smart place items bought together near each other (bread, butter and milk; cheap chocolates at the billing counter). These rules are mined from **historical transaction data**.
- **Analysing which past loan-takers repaid** (for loan prediction): **OLAP**.

### 2.12 History of Databases

| Period | Development |
|---|---|
| 1950s–1960s | **Magnetic tapes**: data accessed **sequentially** (like cassettes, where you fast-forward through songs 1→10) |
| Late 1960s | **Hard disks**: **direct access** to data |
| ~1970 | **E. F. Codd** (the "father of (relational) databases", **Turing Award** winner) proposes the **relational model**. IBM later designed commercial systems based on this concept. |
| 1980s ⚠️ | **SQL becomes the industry standard**. The transcript says "1960s", which is a likely ASR or slip error. |
| 1990s | **Data mining**, large decision-support systems, and the Web ⚠️ |
| 2000s | **Database automation**; later, giant-scale/big-data stores at **Google, Facebook, Microsoft** (NoSQL ⚠️) |

### 2.13 Recommended Textbooks

1. **Database System Concepts**: Silberschatz, Korth & Sudarshan. ⚠️ The transcript says "by code", which is likely ASR noise; this is the standard book the examples come from.
2. **Fundamentals of Database Systems**: Elmasri & Navathe (the transcript says "Namathi").

### 2.14 Start of Chapter 2: Integrity Constraints and the ER Model

The instructor noted that these constraints address many of the file-system problems discussed earlier.

**Relational terminology:**

| Formal term | Informal equivalents |
|---|---|
| **Relation** | Table |
| **Attribute** | Column |
| **Tuple** | Row, record |

- **Atomicity:** attribute values must be **atomic** (indivisible), e.g. a single ID value.
- **Domain:** the set of allowed values for an attribute, e.g. the permitted range of an ID.

**Candidate key** (an integrity constraint; the transcript says "connected key"): an attribute (or set of attributes) whose value is **always unique** in the table. It is never repeated.

**Worked discussion: candidate keys for a Student table.** The attributes considered were roll number, registration number, email ID, name, DOB, courses and grades.

| Attribute | Candidate key? | Reason given in class |
|---|---|---|
| Student name | ❌ | Names can repeat; the instructor has had students with identical names |
| Date of birth | ❌ | Can repeat |
| **Roll number** | ✅ | Assigned by the institute, so it is never repeated, and students cannot choose it |
| **Registration number** | ✅ | Assigned by the institute and unique |
| **Institute-issued unique ID** | ✅ | Unique by construction |
| Aadhaar number (transcript: "hard card") | ❌ in general | Unique if present, but some students may not have one, giving many NULLs, which are effectively repeated |
| PAN card number (transcript: "pile card") | ❌ in general | Many students may not have one, giving repeated NULLs |
| Phone number | ❌ | Siblings or twins may give the same parent's number; earlier, students often had no phone |
| Email ID | ✅ **only if issued by the institute** | Personal emails may be shared or reused |

In the faculty table, **faculty ID** is a candidate key because it is unique.

**Design principle:** when choosing keys, always design for the **general case**, not just the typical one. Ask whether the value is guaranteed unique **and always present** for every row.

---

## 3. Exam / Assignment Pointers

No explicit "this will be on the exam" statement was made. The instructor did flag the following:

- **The abstraction, schema, data independence and data model concepts will be used throughout the coming chapters.** You should know these definitions well.
- **Database design is "very, very, very important."** The next chapter (ER model, then normalisation) builds directly on the anomaly example. Be able to:
  - identify insertion, deletion and update anomalies in a combined table;
  - show a decomposition into separate entity and association tables that removes them;
  - explain the trade-off with join complexity.
- **Practise SQL.** Students were expected to have **MySQL and MySQL Workbench installed** and to try the `CREATE TABLE` and `INSERT` queries.
- **Refer to the two textbooks** (Silberschatz et al.; Elmasri & Navathe), which were described as "very important books".
- Likely question types, based on the in-class quizzes:
  - classify a task as OLAP or OLTP;
  - decide whether an attribute can be a candidate key, and justify it, including NULL and duplicate cases;
  - answer a multi-table lookup query such as "the building where Raul works".

<!-- nav -->
← [Session 1 (2026-12-03)](DSM-206-1_2026-12-03_Nagendra-Kumar.md) · [All lectures](./) · [Session 3 (2026-12-08)](DSM-206-3_2026-12-08_Nagendra-Kumar.md) →
<!-- /nav -->
