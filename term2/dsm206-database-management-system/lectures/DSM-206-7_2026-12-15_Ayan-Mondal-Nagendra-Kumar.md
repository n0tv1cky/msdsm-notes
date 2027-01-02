---
course: DSM 206
date: 2026-12-15
start: 10:45 am
session: "7"
faculty: Ayan Mondal, Nagendra Kumar
source: Granola transcript
---

<!-- nav -->
← [Session 6 (2026-12-14)](DSM-206-6_2026-12-14_Ayan-Mondal-Nagendra-Kumar.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->

# DSM-206 Database Management Systems: Session 7 Study Notes

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.

**Instructors:** Ayan Mondal, Nagendra Kumar (lecture delivered by one instructor) · **Date:** 15 Dec 2026

> **Transcription caveats:** The recording starts mid-sentence, so the opening of the class is missing. Parts of the lecture were spoken in Hindi or Hinglish and the transcript garbled them. Several example tables were only pointed at on the slides. Wherever values are **inferred** (usually from the standard textbook examples the slides appear to follow), they are marked ⚠️.

---

## 1. Overview

This session finished the relational algebra unit. It started by explaining why joins are needed: a query often needs data spread over two or more tables. It then showed that every join is a **Cartesian (cross) product followed by a selection condition**. The following joins were covered, each with a worked example: cross join, natural join, theta/equi join, and left, right and full outer join. Next came database modification expressed in relational algebra (insertion via union, deletion via set difference, update via generalised projection) and aggregate functions (min, avg, count, count-distinct). The second half introduced **SQL**: what the name means, declarative versus procedural languages, its history (E.F. Codd, SEQUEL, Oracle, the ANSI standard), its sub-languages (DDL, DML, DQL, DCL), and DDL in detail. The DDL part covered `CREATE TABLE`, domain types (`char`, `varchar`, `int`, `numeric(p,d)`) and the primary key, foreign key and `NOT NULL` constraints. The class ended with a home assignment to install MySQL and create tables.

---

## 2. Topics Covered (in teaching order)

### 2.1 Motivation: why joins are needed

- Often the answer to a query is not in a single table.
- **Example:** two tables are used.
  - A `Student` table with student details (SID, name, …).
  - A course table that lists course details along with the student ID.
- **Query:** "Find the courses taken by the student Rahul."
  - The `Student` table alone has no course information.
  - Manually, you would:
    1. Look up Rahul in `Student` and find his ID (say `S2`).
    2. Go to the course table and find all courses associated with `S2`.
- **How the DBMS does it:**
  1. Take the **cross product** $`R \times S`$. This gives every combination, i.e. "every student studying every course".
  2. Keep only rows where $`R.\text{SID} = S.\text{SID}`$. The other rows pair unrelated records and are discarded.
  3. Apply the condition $`\text{name} = \text{'Rahul'}`$ and project the course name.

```math
\pi_{\text{course\_name}}\big(\sigma_{\text{name}='\text{Rahul}'}(\sigma_{R.\text{SID}=S.\text{SID}}(R \times S))\big)
```

- **Key idea:** *a join is nothing but a cross product with some condition.*

**Overview of the join types** (each is detailed below):

| Join | What it keeps |
|---|---|
| Cross join | All combinations ($`R \times S`$) |
| Natural join | Rows where **common columns** have equal values; common columns shown once |
| Theta join | Rows satisfying any condition $`\theta`$ ($`=, <, >, \le, \ge, \ne`$) |
| Left outer join | Matching rows **plus** unmatched rows of the left table (padded with NULL) |
| Right outer join | Matching rows **plus** unmatched rows of the right table (padded with NULL) |
| Full outer join | Left outer join $`\cup`$ right outer join |

Cross, natural and theta joins are called **inner joins**. Outer joins keep extra, unmatched rows.

---

### 2.2 Single-table vs. two-table query (Employee/Department example)

**Schema** (column names approximated from the lecture ⚠️):
- `Employee(E_no, E_name, E_address)`
- `Department(Dept_no, Dept_name, E_no)`

The second table records which employee works in which department, e.g. employee 5 works in HR and employee 4 in Mechanical Engineering.

**Query 1: "Find the names of employees who belong to Hyderabad."** A single table is enough:

```math
\pi_{\text{E\_name}}\big(\sigma_{\text{E\_address}='\text{Hyderabad}'}(\text{Employee})\big)
```

**Query 2: "Find the names of employees working in the CS department."** A single table is not enough: the name is in `Employee` and the department is in `Department`. You must combine the two tables with a cross product or join (see §2.5).

---

### 2.3 Cross join (Cartesian product), recap

- Cross join, Cartesian product and "multiplication of two tables" all mean the same thing.
- **Method:** take the first row of $`R`$ and pair it with every row of $`S`$, then repeat for every row of $`R`$.
- **Row count:**

```math
|R \times S| = |R| \cdot |S|
```

- Conditions can then be applied on top of the cross product.

**Example shown:** keep only rows where $`A = C`$:

```math
\sigma_{A=C}(R \times S)
```

⚠️ The tables were on a slide. The description ("A and C alpha-alpha: first row qualified; second not…") matches the standard textbook example:

$`R(A, B)`$:

| A | B |
|---|---|
| α | 1 |
| β | 2 |

$`S(C, D, E)`$:

| C | D | E |
|---|---|---|
| α | 10 | a |
| β | 10 | a |
| β | 20 | b |
| γ | 10 | b |

$`R \times S`$ has $`2 \times 4 = 8`$ rows. After $`\sigma_{A=C}`$:

| A | B | C | D | E |
|---|---|---|---|---|
| α | 1 | α | 10 | a |
| β | 2 | β | 10 | a |
| β | 2 | β | 20 | b |

---

### 2.4 Natural join

**Requirement:** the two tables must share at least one common attribute (column).

**Definition:** a natural join is a cross product, followed by a selection requiring the **common columns to have equal values**, followed by a projection that keeps each column only once. Repeating the common columns would be redundant because their values are identical after the selection.

For $`R(A,B,C,D)`$ and $`S(B,D,E)`$, the common attributes are $`B`$ and $`D`$:

```math
R \bowtie S = \pi_{A,\,R.B,\,C,\,R.D,\,E}\big(\sigma_{R.B = S.B \,\wedge\, R.D = S.D}(R \times S)\big)
```

- The condition uses **AND**. Both equalities must hold (1 AND 1 = 1; every other combination gives 0).
- Natural join is a **derived operation**: it can be expressed using cross product, selection and projection.

**Worked example** (⚠️ values reconstructed; they match the step-by-step matching done in class and the standard textbook example):

$`R(A, B, C, D)`$:

| A | B | C | D |
|---|---|---|---|
| α | 1 | α | a |
| β | 2 | γ | a |
| γ | 4 | β | b |
| α | 1 | γ | a |
| δ | 2 | β | b |

$`S(B, D, E)`$:

| B | D | E |
|---|---|---|
| 1 | a | α |
| 3 | a | β |
| 1 | a | γ |
| 2 | b | δ |
| 3 | b | ε |

**Step-by-step matching on $`(B, D)`$:**
1. $`R`$ row 1 has $`(B,D) = (1, a)`$. It matches $`S`$ rows 1 and 3, giving two output rows with $`E = α`$ and $`E = γ`$.
2. $`R`$ row 2 has $`(2, a)`$. There is no $`(2, a)`$ in $`S`$, so it is not selected.
3. $`R`$ row 3 has $`(4, b)`$. There is no match, so it is not selected.
4. $`R`$ row 4 has $`(1, a)`$. It matches $`S`$ rows 1 and 3, giving two more output rows.
5. $`R`$ row 5 has $`(2, b)`$. It matches $`S`$ row 4, giving one output row with $`E = δ`$.

The cross product has $`5 \times 5 = 25`$ rows. Only **5** survive. $`B`$ and $`D`$ are written once, so the result columns are $`A, B, C, D, E`$:

| A | B | C | D | E |
|---|---|---|---|---|
| α | 1 | α | a | α |
| α | 1 | α | a | γ |
| α | 1 | γ | a | α |
| α | 1 | γ | a | γ |
| δ | 2 | β | b | δ |

---

### 2.5 Natural join on the Employee/Department example

**Query: "Find the names of employees who work in some department."**

```math
\pi_{\text{E\_name}}(\text{Employee} \bowtie \text{Department})
```

This is equivalent to the explicit cross-product form:

```math
\pi_{\text{E\_name}}\big(\sigma_{\text{Employee.E\_no} = \text{Department.E\_no}}(\text{Employee} \times \text{Department})\big)
```

With 5 employees and 4 department rows, the cross product has $`5 \times 4 = 20`$ rows before the condition is applied.

**Data as recovered** (⚠️ partially inferred):

`Employee`:

| E_no | E_name | E_address |
|---|---|---|
| 1 | Ram | Indore |
| 2 | Gopal | Hyderabad |
| 3 | *(not recovered)* | *(not recovered)* |
| 4 | Mohan | Chennai |
| 5 | Bharat | Kochi |

`Department`:

| Dept_no | Dept_name | E_no |
|---|---|---|
| D1 | CS ⚠️ | 1 |
| D2 | *(garbled, possibly EE)* ⚠️ | 2 |
| D3 | ME | 4 |
| D4 | HR | 5 |

**Natural join result:**

| E_no | E_name | E_address | Dept_no | Dept_name |
|---|---|---|---|---|
| 1 | Ram | Indore | D1 | CS ⚠️ |
| 2 | Gopal | Hyderabad | D2 | ? |
| 4 | Mohan | Chennai | D3 | ME |
| 5 | Bharat | Kochi | D4 | HR |

- Employee 3 matches no row of `Department`, so it **does not appear** in the result.
- $`\pi_{\text{E\_name}}`$ gives **Ram, Gopal, Mohan, Bharat**.
- For Query 2 of §2.2 (employees in the CS department), the answer is Ram:

```math
\pi_{\text{E\_name}}\big(\sigma_{\text{Dept\_name}='\text{CS}'}(\text{Employee} \bowtie \text{Department})\big)
```

The instructor's point: if you understand the cross product, the natural join is easy.

---

### 2.6 Theta join (and equi-join)

- **Natural join:** only equality, only on common (same-named) columns, and at least one common column is mandatory.
- **Theta join:** any comparison condition $`\theta \in \{=, <, >, \le, \ge, \ne\}`$. The compared columns **need not have the same name**.

```math
R \bowtie_{\theta} S = \sigma_{\theta}(R \times S)
```

- **Equi-join:** a theta join where $`\theta`$ is equality. It is a special case of the theta join.
- **Student question:** must the compared attributes be of the same type or length?
  - **Answer:** yes. The attribute domains must be **compatible**. You cannot compare a string with an integer. Column names may differ, e.g. `Std` vs `Class`.

**Worked example** (⚠️ names and subjects reconstructed; the transcript gives 101/Alex/10, 102/Maria/11, and "10 English", "10 EM", "11 Music", "11 Sports"):

`Student(SID, Name, Std)`:

| SID | Name | Std |
|---|---|---|
| 101 | Alex | 10 |
| 102 | Maria | 11 |

`Subject(Class, Subject)`:

| Class | Subject |
|---|---|
| 10 | Math ⚠️ |
| 10 | English |
| 11 | Music |
| 11 | Sports |

**Query:**

```math
\text{Student} \bowtie_{\text{Student.Std} = \text{Subject.Class}} \text{Subject}
```

The cross product has $`2 \times 4 = 8`$ rows. Rows pairing 10 with 11 (or 11 with 10) fail the condition. The result is:

| SID | Name | Std | Class | Subject |
|---|---|---|---|---|
| 101 | Alex | 10 | 10 | Math |
| 101 | Alex | 10 | 10 | English |
| 102 | Maria | 11 | 11 | Music |
| 102 | Maria | 11 | 11 | Sports |

Both `Std` and `Class` are kept, because they are different columns. This is not a natural join.

---

### 2.7 Outer joins

- **Inner joins** (cross, natural, theta) return only rows that satisfy the condition.
- **Outer joins** return the matching rows **plus some extra unmatched rows**. Missing attribute values in those extra rows are filled with **NULL**.

**Worked example** (⚠️ names reconstructed; the transcript mentions 100/101/102, "Electronics", "Mechanics", and 100/102/104 with "Maya", "Mira"; this matches a standard example):

`Courses(A, B)`:

| A | B |
|---|---|
| 100 | Database ⚠️ |
| 101 | Mechanics |
| 102 | Electronics |

`HoD(A, C)`:

| A | C |
|---|---|
| 100 | Alex ⚠️ |
| 102 | Maya |
| 104 | Mira |

#### Left outer join (symbol ⟕)

Keeps matching rows (exactly as in a natural join, with unique columns) **plus** rows of the **left** table that have no match.

| A | B | C |
|---|---|---|
| 100 | Database | Alex |
| 101 | Mechanics | NULL |
| 102 | Electronics | Maya |

Row 101 has no match in `HoD`, so $`C`$ is NULL.

#### Right outer join (symbol ⟖)

Keeps matching rows **plus** rows of the **right** table that have no match.

| A | B | C |
|---|---|---|
| 100 | Database | Alex |
| 102 | Electronics | Maya |
| 104 | NULL | Mira |

#### Full outer join (symbol ⟗)

Defined as left outer join $`\cup`$ right outer join.

| A | B | C |
|---|---|---|
| 100 | Database | Alex |
| 101 | Mechanics | NULL |
| 102 | Electronics | Maya |
| 104 | NULL | Mira |

---

### 2.8 Database modification in relational algebra

Here $`\leftarrow`$ denotes assignment.

**Insertion** uses union: take the existing table and add the new tuple(s).

```math
r \leftarrow r \cup E
```

- Example: insert a new account into `account(account_number, balance, branch_name)`. ⚠️ Only the account number "A-973" was audible; the other values are placeholders.

```math
\text{account} \leftarrow \text{account} \cup \{(\text{'A-973'},\ \text{balance},\ \text{'branch'})\}
```

- To insert many records, $`E`$ can be a whole relational-algebra expression or table.

**Deletion** uses set difference.

```math
r \leftarrow r - E
```

- Example: delete all accounts of a given branch. ⚠️ The branch name was garbled.

```math
\text{account} \leftarrow \text{account} - \sigma_{\text{branch\_name} = '\text{X}'}(\text{account})
```

- $`E`$ can be a single tuple or an expression selecting a collection of records.

**Update** uses generalised projection.
- Example: "in the new year 2027, balance/salary should be automatically increased by 5%".

```math
\text{account} \leftarrow \pi_{\text{account\_number},\ \text{branch\_name},\ \text{balance} \times 1.05}(\text{account})
```

- All other attributes stay the same. Only `balance` is multiplied by $`1.05`$.

---

### 2.9 Aggregate functions

The functions discussed were sum, min, max, avg, count and count-distinct (median was also mentioned). They are written with the calligraphic $`\mathcal{G}`$ operator.

The example used an `Employee` table with 5 rows (⚠️ full data not recovered; "Smith" appears twice in the name column).

**Minimum salary:**

```math
\mathcal{G}_{\min(\text{salary})}(\text{Employee})
```

Answer: **35,000**.

**Average salary:**

```math
\mathcal{G}_{\text{avg}(\text{salary})}(\text{Employee})
```

This adds all 5 salaries and divides by 5.

**Count of names:**

```math
\mathcal{G}_{\text{count}(\text{name})}(\text{Employee}) = 5
```

**Count of distinct names:**

```math
\mathcal{G}_{\text{count-distinct}(\text{name})}(\text{Employee}) = 4
```

The result is 4 because Smith is repeated.

**Student question:** can we find the maximum? **Answer:** yes, $`\max`$ exists, and SQL also provides MAX, AVG and similar functions.

**Recap of relational algebra operations covered in the unit:** projection, selection, cross product, union, set difference, natural join (plus division, covered last class).

---

### 2.10 Introduction to SQL

**Relational algebra vs. SQL.** Relational algebra is a theoretical concept, and SQL was designed based on it.

**SQL = Structured Query Language**, explained term by term:
- **Language:** "a set of symbols with a common set of rules", i.e. a medium of communication. We use English to talk to each other; to talk to a DBMS or RDBMS we need a language.
- **Query:** used to ask the database for data.
- **Structured:** it queries **structured** (relational, RDBMS) databases.

**Characteristics:**
- **Domain-specific:** used within the domain of structured databases.
- **Declarative (non-procedural):** you state *what* you want, and the system decides *how* to get it.
  - Example: `SELECT * FROM student;` returns all records without specifying the procedure.
  - By contrast, **relational algebra is procedural**, because you spell out the sequence of operations.

**What SQL can do:** create databases and tables, insert, retrieve, update and delete data, drop tables, and manage databases.

**Correspondence with relational algebra:**
- The SQL `SELECT` column list corresponds to **projection** ($`\pi`$).
- The SQL `WHERE` clause corresponds to **selection** ($`\sigma`$).

```sql
SELECT name, roll_no      -- projection
FROM student
WHERE ...;                -- selection (conditions)
```

**History:**
- **E.F. (Edgar F.) Codd** proposed the relational model in a theoretical paper. He is called the "father of (relational) databases" and won the **Turing Award**.
  - The instructor first said "in the 90s" but later said 1970; the relational model paper is from **1970**.
  - Codd's paper gave the theoretical concepts, such as relational algebra, selection and projection.
- **1975–1979:** SQL was developed. It was originally called **SEQUEL (Structured English Query Language)** because its keywords resemble English.
- **1979:** Oracle marketed the first commercial SQL database.
- **1986:** ANSI (American National Standards Institute) released the SQL standard.
  - Later standards followed; the instructor mentioned 2003 and 2007. Most systems are SQL:2003 compliant.
- **Major vendors:** Oracle, IBM (DB2), Microsoft (SQL Server), and MySQL (now owned by Oracle).

---

### 2.11 SQL sub-languages

| Sub-language | Purpose | Example commands |
|---|---|---|
| **DDL**: Data Definition Language | Define or alter the **structure** of tables | `CREATE`, `DROP`, `ALTER`, `TRUNCATE`, `RENAME`, constraints |
| **DML**: Data Manipulation Language | Insert, update or delete **data records** | `INSERT`, `UPDATE`, `DELETE` |
| **DQL**: Data Query Language | Fetch or retrieve data | `SELECT` |
| **DCL**: Data Control Language | Described in class as "transaction operations" | see note |

> ⚠️ **Note:** In standard terminology, DCL covers permissions (`GRANT`, `REVOKE`). Transaction commands (`COMMIT`, `ROLLBACK`, `SAVEPOINT`) are usually grouped as **TCL**. Check this with the instructor.

**Rule of thumb given in class:** any command dealing with the **structure** of the database belongs to DDL.

**DDL commands explained:**
- **`CREATE TABLE`:** gives the table its "definition": its name, its attributes, their types and its constraints. This is why it is DDL.
- **`DROP TABLE`:** deletes the entire table, including its name, columns and all values.
- **`ALTER TABLE`:** changes the structure, e.g. adding a new column.
- **`TRUNCATE`:** deletes **only the values (rows)** inside the table. The table itself remains.
- **Constraints:** `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, etc.
- **`RENAME`:** renames a table.

---

### 2.12 CREATE TABLE and domain types

**General form:**

```sql
CREATE TABLE r (
    A1 D1,
    A2 D2,
    ...,
    An Dn,
    integrity_constraint_1,
    ...
);
```

Here `r` is the table name, each `Ai` is a column name and each `Di` is its data type (domain).

**Domain types:**
- **`char(n)`:** fixed-length string of exactly $`n`$ characters.
- **`varchar(n)`:** variable-length string of up to $`n`$ characters.
- **`int`:** integer; the size is machine-dependent.
- **`numeric(p, d)`:** fixed-point number with $`p`$ total digits (precision), of which $`d`$ are to the right of the decimal point.
  - The instructor was unsure about the exact meaning of $`p`$ and asked students to check.
  - Example: `numeric(3,1)` allows $`44.5`$ (3 digits in total, 1 after the decimal point).
  - Other example values on the slide were said to be not allowed; which values they were is not clear in the recording.

**Constraints:**
- **`PRIMARY KEY`:** values must be **unique and not null**.
  - It can be a single attribute or a **combination** of attributes.
  - Example: in a `Study` table, `CID` alone cannot identify a row uniquely, so `(SID, CID)` together form the primary key, as seen earlier in the ER model.
- **`FOREIGN KEY (col) REFERENCES other_table`:** links a column to another table.
- **`NOT NULL`:** the column cannot contain NULL.

**Example discussed** (⚠️ reconstructed from the standard textbook instructor table; the lecture mentioned ID, name, dept_name, a primary key on ID, a foreign key on dept_name, and name as NOT NULL):

```sql
CREATE TABLE instructor (
    ID          CHAR(5),
    name        VARCHAR(20) NOT NULL,
    dept_name   VARCHAR(20),
    salary      NUMERIC(8,2),
    PRIMARY KEY (ID),
    FOREIGN KEY (dept_name) REFERENCES department
);
```

The instructor noted that SQL's English-like keywords (`CREATE TABLE`, `PRIMARY KEY`) make it easy to remember.

More SQL commands are to be covered in the next class.

---

## 3. Exam / Assignment Notes

- **Home assignment:**
  - Install **MySQL / MySQL Workbench** and practise writing queries.
    - Workbench also lets you visualise tables, columns and data types.
  - Create `Student`, `Course` and `Study` tables, as also set in the previous class.
  - Link them with primary and foreign keys. `Study` should have a composite primary key `(SID, CID)`.
- **Concepts emphasised repeatedly** (likely to be tested):
  - Every join is a **cross product with a condition**. Be able to compute natural, theta and outer joins by hand: cross product row count, then filter, then remove duplicate common columns.
  - Natural join vs. theta join:
    - Natural join needs at least one common column, uses equality only and shows each common column once.
    - Theta join accepts any comparison, works on columns with different names (compatible domains required) and keeps both columns.
  - Full outer join = left outer join $`\cup`$ right outer join.
  - Modification in relational algebra:
    - Insert: $`r \leftarrow r \cup E`$
    - Delete: $`r \leftarrow r - E`$
    - Update: generalised projection, e.g. $`\text{balance} \times 1.05`$.
  - `count` vs. `count-distinct` (5 vs. 4 in the example).
  - SQL is declarative; relational algebra is procedural.
  - The `SELECT` list corresponds to projection; `WHERE` corresponds to selection.
  - DDL = commands that change **structure**. Know the difference between `DROP` (removes the whole table) and `TRUNCATE` (removes only the rows).
- **Next class:** more SQL commands and a recap of `CREATE TABLE` and domain types.

<!-- nav -->
← [Session 6 (2026-12-14)](DSM-206-6_2026-12-14_Ayan-Mondal-Nagendra-Kumar.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->
