---
course: DSM 206
date: 2026-12-03
start: 7:00pm
session: "1"
faculty: Nagendra Kumar
---

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-05)](DSM-206-2_2026-12-05_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->

# DSM-206 Database Management Systems, Lecture 1: Introduction to Databases

**Instructor:** Nagendra Kumar | **Session file:** DSM-206-1_2026-12-03

> **Transcription note:** This lecture was reconstructed from a noisy ASR transcript. DBMS terms have been corrected silently where the meaning was clear, for example "category constraints" → *integrity constraints*, "funny gate keys / per key" → *candidate key / super key*, and "ISTC / IRCTS" → *IRCTC*. Anything inferred or uncertain is marked **[inferred]**. One stretch of the audio, which listed RDBMS products, was unintelligible.

---

## 1. Overview

This was the first, introductory session of the course, and it was deliberately non-technical so that students without a prior DBMS course could follow. The instructor first explained why databases matter to data scientists and computer scientists. He then outlined the chapters of the course and built up the vocabulary step by step: data vs. information, database, database management system (DBMS), database system, and relational DBMS (RDBMS).

The core of the lecture was a comparison of file systems with database systems. Using the IRCTC railway-booking system as a running example, he covered:
- memory and time inefficiency,
- difficulty accessing data,
- redundancy,
- inconsistency,
- concurrent access (with a worked ticket-booking "lost update" schedule),
- security.

The session closed with two-tier vs. three-tier database architectures. It ended with a recommendation to install MySQL Workbench and an announcement of upcoming assignments and mini-projects. The next topic, database abstraction, was mentioned but not covered.

---

## 2. Topics Covered (in order taught)

### 2.1 Why study databases?
- Databases are a crucial component of essentially every IT and non-IT organisation. Examples given: Facebook, IBM, Microsoft, Google.
- As data or computer scientists, we are expected to know **how data is stored, retrieved and processed**.
- Application developers use databases in the back end. Understanding storage and processing lets you design efficient databases with faster retrieval.
- Databases are used everywhere:
  - e-commerce (Flipkart, Amazon),
  - banking,
  - social networks,
  - transportation and railways/airlines,
  - hospitals, universities, sales, manufacturing, HR.
- Example from the institute: the students' academic portal, used to view and register for courses and to see marks and grades. **[inferred: the ASR said "rural system / role system"; this is probably the institute's ERP.]**
- Databases are relevant for placements (high demand for people who can design and automate database processes) and for higher studies or research.

### 2.2 Course roadmap (chapters)

1. **Introduction to Databases** (today's chapter)
   - Database system vs. file system and why database systems are preferred
   - Database architectures, schema, data independence, data models
   - OLAP (Online Analytical Processing) vs. OLTP (Online Transaction Processing)
   - History of databases
2. **Integrity Constraints and ER Model**
   - Keys: primary key, candidate key, super key, foreign key
   - Entity–Relationship (ER) model
   - One further sub-topic that the ASR rendered as "minimizations" **[unclear; possibly ER-diagram minimisation/reduction]**
3. **Relational Databases and Schema Refinement**
   - Relational model, relational algebra, normalisation
4. **Structured Query Language (SQL)**
   - Writing queries to create, insert into, update and query databases
   - Analogy: we communicate with each other in English; we communicate with a database in SQL.
5. **Transactions**
   - Transaction properties, concurrency control
6. **Indexing**
   - Storing data so that it can be accessed efficiently
7. **Object-Oriented Databases**

### 2.3 Data vs. Information

**Data**
- Raw, isolated, unprocessed facts, figures and symbols about some subject or entity.
- Examples: Wikipedia pages, YouTube videos, Instagram images and audio, all of IRCTC's stored train and passenger records.

**Information**
- Data that has been processed or interpreted so that it has meaning or context and is useful for a particular purpose.
- Example: when you want to travel from Indore to Delhi, the details of the one specific train you look up (train no. "12345" in the lecture) are information to you. The rest of IRCTC's records remain data.

**Key points**
- **Information is derived from data.** The instructor described it as a "subset" of data that is useful to us.
- **Whether something is data or information depends on the observer.**
  - Class discussion example: from the same seat-availability data, one person reads off how many seats are vacant. Another computes the booking percentage or predicts next week's availability.
  - Instructor's example: the lecture slide is information to the DBMS students. To a 5th-class or LKG student, who can only read individual words, it is just data.

### 2.4 Database System = Database + DBMS

Organisations such as IRCTC, Flipkart and Amazon each have a **database system**, which has two components:

```math
\text{Database System} = \text{Database} + \text{DBMS}
```

#### Database
- **Definition:** a (large) collection of **related** data.
- "Base" suggests a large collection, as in an army base or naval base.
- **"Related"** means a database is designed for a specific purpose, so all of its data relates to that purpose.
  - An IRCTC database holds trains and passengers, not clothing purchases or other countries' trains.
  - A passport database holds citizens and their travel history, not customers, sellers and buyers (those belong in an e-commerce database).

#### Types of database
| Type | Description | Example |
|---|---|---|
| **Structured** | Data follows defined structures or rules, e.g. tables/relations | University database with student ID, roll number, courses, credits; IRCTC |
| **Unstructured** | No predefined structure | Web pages, where text, images and video can appear in any order |

- A single YouTube video is **data**. YouTube as a whole is a **database**.

#### Database Management System (DBMS)
- **Definition:** a system, tool or software that **manages the database**. The name describes what it does.
- It supports operations on the database: **create, insert, delete, update, retrieve (read)**. It also manages the database efficiently and provides a convenient environment for users.
- Class definition (accepted by the instructor): a DBMS is the layer between the raw stored data and the user. It lets the user query, find, update and insert data.
- A student asked: *"Aren't insert/delete/search really 'operations' rather than 'management'?"*
  - **Answer:** management is carried out through these operations. Examples: removing a discontinued train from IRCTC, or adding a new train. Doing these keeps the database maintained, i.e. managed.
- The course covers both the theory and practical implementation: writing queries to create databases and to insert, delete and update data.

#### SQL
- **Structured Query Language**: the language used to query and manage structured (relational) databases.
- Its original name was **SEQUEL (Structured English Query Language)**. Its keywords resemble English, which makes them easy to remember.

#### Relational DBMS (RDBMS)
- An RDBMS is a DBMS that manages a **relational database**, i.e. data stored as relations (tables).
- Examples mentioned:
  - Microsoft SQL Server
  - Oracle
  - Likely IBM DB2 **[inferred; the audio was garbled here]**
  - MySQL
- **Recommendation:** install **MySQL Server + MySQL Workbench**. Workbench is a GUI for writing queries, seeing results, and viewing tables and how they connect.

### 2.5 File System vs. Database System

- **File system:** manages and organises *files*. Examples: NTFS on Windows; Linux and macOS have their own file systems. Files include Excel, Word and PowerPoint files.
- **Database system:** manages and organises *databases*, e.g. student, faculty and course databases.
- In the past, data was stored directly in files. Today database systems are preferred.

Class answers (both accepted):
- Files in folders are often unorganised, while a database stores related data in a tabular/relational format.
- The tabular format makes it easier to control data (e.g. enforce uniqueness) and to query it.

#### Problems with file systems that database systems solve

**1. Inefficient memory and time utilisation**
- Imagine all IRCTC data in one huge Excel file. To look up one train you must open the whole file. If it is stored on a remote server, the entire file must travel to your machine.
- With a DBMS, only your **query** goes to the server. The server executes it and returns **only the result** (that one train's details). This saves both time and memory.

**2. Difficulty in accessing data**
- To open a file you need its **metadata**: the file name and location (path).
- With a database you just enter, say, the train number. You never need to know where or how the data is physically stored.

**3. Data redundancy**
- Nothing stops you from writing the same record repeatedly in an Excel file. Example **[name inferred; ASR "Raul/round"]**:

  | Student ID | Name | Location |
  |---|---|---|
  | 1 | Rahul | Indore |
  | … | … | … |
  | 1 | Rahul | Indore |

- In a database, **integrity constraints** prevent this. If `student_id` is declared a **primary key**, inserting a second row with ID 1 raises an error.
- Illustrative SQL **[inferred: not shown in the lecture; the table and column names are assumed]**:

  ```sql
  CREATE TABLE student (
      student_id INT PRIMARY KEY,
      name       VARCHAR(50),
      location   VARCHAR(50)
  );

  INSERT INTO student VALUES (1, 'Rahul', 'Indore');
  INSERT INTO student VALUES (1, 'Rahul', 'Indore');  -- rejected: duplicate primary key
  ```

**4. Data inconsistency**
- **Definition:** different copies of the same data hold conflicting values.
- Class example (accepted): a student's phone number is stored in both the student-details file and the fee-details file. When the number changes, only one copy gets updated.
- Instructor's version: student 1's location changes from Indore to Delhi. It is updated in one place and missed in another:

  | Student ID | Name | Location |
  |---|---|---|
  | 1 | Rahul | **Delhi** (updated) |
  | 1 | Rahul | **Indore** (missed) |

- Which value is correct? The data is inconsistent.
- In a DBMS, one SQL update applies to all the matching data. Illustrative **[inferred]**:

  ```sql
  UPDATE student
  SET location = 'Delhi'
  WHERE student_id = 1;
  ```

**5. Concurrent access by multiple users**
- At 10 a.m. (Tatkal booking time), huge numbers of users hit IRCTC at the same moment.
- Concurrent execution without control can make the data inconsistent. DBMSs use **concurrency control protocols** to prevent this; file systems have none. Concurrency control is a full later chapter (Transactions).

**6. Security problems**
- Anyone with access to an Excel file can see and modify every column. There is no role-based access.
- DBMSs provide **role-based access control**: students, faculty and administrators each see different parts of a university database.

#### Worked example: concurrent ticket booking ("lost update")

**Setup:** a train has $`T = 2`$ available tickets. Persons A and B each try to book one ticket.

| Step | Person A | Person B | DB value of $`T`$ |
|---|---|---|---|
| 1 | $`\text{Read}(T)`$ → sees 2 | | 2 |
| 2 | $`T = T - 1`$ → local value 1 (now filling details, payment, OTP) | | 2 |
| 3 | | $`\text{Read}(T)`$ → sees 2 (A has not written yet) | 2 |
| 4 | | $`T = T - 1`$ → local value 1 | 2 |
| 5 | $`\text{Write}(T)`$ → writes 1 | | 1 |
| 6 | $`\text{Commit}`$ | | 1 |
| 7 | | $`\text{Write}(T)`$ → writes 1 | 1 |
| 8 | | $`\text{Commit}`$ | 1 |

**Result:**
- Both A and B got a ticket, yet the database shows $`T = 1`$ remaining.
- The correct value is $`2 - 2 = 0`$.
- A's update was overwritten ("lost").
- **Commit** means the transaction has completed its operations.

### 2.6 Database Architectures

#### Two-tier architecture
- **Layers:**
  1. Client/application layer
  2. Database (data) layer
- Clients connect **directly** to the database server, send queries, and receive data.
- **Advantages:** simple and easy to maintain.
- **Disadvantages:**
  - **Scalability:** thousands or millions of clients querying directly can overload the database and make it unresponsive.
  - **Security:** clients have direct access to the database.
- **Example (answer to a student's question):** old-style railway or bank counter booking. Trained, trusted, authorised staff behind the counter were connected directly to the server, and the public handed them forms.

#### Three-tier architecture
- **Layers:**
  1. Client layer
  2. **Application server (business-logic) layer**, possibly several application servers
  3. Database server (data layer)
- Clients talk only to the application server(s), never directly to the database.
- The application servers handle and process client requests. They pass processed queries to the database and return the results to the users.
- **Advantages:**
  - Reduces load on the database, giving better **scalability**.
  - Better **security**, because clients have no direct database access.
- **Disadvantage:** more layers make maintenance costlier. Today we assume enough resources are available, and we do not want to sacrifice security or scalability.
- **Example:** online booking (e.g. IRCTC web booking). Most modern web applications are three-tier.
- **Instructor's summary:** the key drivers for three-tier are **volume (scalability) and security**.

### 2.7 Next topic (announced, not covered)
- **Database abstraction**, followed by the remaining Chapter 1 topics: schema, data independence, data models, OLAP/OLTP and history.

---

## 3. Exam / Assignment Pointers

- **Install MySQL Workbench** (with MySQL Server) and start trying queries.
- **Assignments** will be given in upcoming classes, e.g. creating your own database for an e-commerce site, social network or startup, storing records (students, employees, products), and running queries.
- **Mini-projects** will be given for practical understanding.
- The instructor stressed that the **Integrity Constraints and ER Model** chapter is **very important**, because it teaches how to logically design databases: what tables to create and how they connect.
- Concurrency control (shown here by the ticket-booking example) is "a big chapter" later in the course. Expect the lost-update scenario to come back.
- Likely conceptual questions based on today's emphasis:
  - data vs. information,
  - definitions of database and DBMS,
  - the six file-system problems,
  - two-tier vs. three-tier advantages and disadvantages.

<!-- nav -->
← (first lecture) · [All lectures](./) · [Session 2 (2026-12-05)](DSM-206-2_2026-12-05_Ayan-Mondal-Nagendra-Kumar.md) →
<!-- /nav -->
