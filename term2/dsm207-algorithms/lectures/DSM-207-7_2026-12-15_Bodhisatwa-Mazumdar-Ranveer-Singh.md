---
course: DSM 207
date: 2026-12-15
start: 4:00 pm
session: "7"
faculty: Bodhisatwa Mazumdar, Ranveer Singh
source: Granola transcript
---

<!-- nav -->
← [Session 5 (2026-12-14)](DSM-207-5_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->

# DSM-207 Algorithms: Session 7 Study Notes, Huffman Coding (a Greedy Algorithm)

> Written from a Granola transcript, not a Zoom recording, so parts may be missing.


*Session file: DSM-207-7, 15 Dec 2026. Instructors listed: Bodhisatwa Mazumdar and Ranveer Singh.*

> **Transcript note:** Most of the first half of the recording is informal discussion about teaching, research culture and careers. It is not course content and is left out. The technical part starts when the instructor says he will cover "one more example of a greedy algorithm." Several terms were garbled and have been corrected:
> - "Hafman", "Hoffman", "Hafsan" → **Huffman**
> - "ब्रीली अल्गोरिदम" → **greedy algorithm**
> - "necessity" / "Nikit Siti" → **MISSISSIPPI**

---

## 1. Overview

This session finished the greedy-algorithms unit with **Huffman coding**. The problem is to encode a text over a fixed alphabet as a binary string of *minimum total length*, given how often each character occurs. The class first priced a naive fixed-length (2-bit) code at 30 bits for a sample text. It then built the Huffman tree for the same text by repeatedly merging the two lowest-frequency nodes, which brought the cost down to 25 bits. Students then did a second example, "MISSISSIPPI", in class. The session ended with decoding and the key property that makes decoding unambiguous: Huffman codes are **prefix-free**. The instructor called the topic "slightly advanced." He stated that Huffman proved the code optimal but did not present the proof in class.

---

## 2. Topics Covered (in order)

### 2.1 Historical background

- David Huffman was a student in Robert Fano's course on coding/information theory (MIT).
  - "Fano" is a corrected name; the history is standard and matches the story told.
- Fano gave the students a choice: sit the final exam, or solve one of several open problems.
- Huffman worked on an open problem. The day before the exam he was about to give up and throw away his notes, and at that moment he came up with this algorithm.
- The instructor's general point was that good algorithms often have an interesting history behind them (he had earlier told the story of Dijkstra's algorithm).

### 2.2 Problem statement: optimal binary coding

**Input:**
- An alphabet of characters $`C`$ (e.g. $`\{A, B, C, D\}`$).
- A frequency $`f(c)`$ for each character $`c`$: the number of times $`c`$ occurs in the text.

**Goal:**
- Assign each character a binary codeword so that the encoded text is as short as possible.
- The receiver must still be able to **decode** it uniquely.

**Cost of a code.** Let $`\ell(c)`$ be the length of the codeword for $`c`$. The total number of bits is

```math
\text{Cost} = \sum_{c \in C} f(c)\,\ell(c).
```

If the code is represented by a binary tree $`T`$ with characters at the leaves, then $`\ell(c) = d_T(c)`$, the depth of leaf $`c`$. The cost is then

```math
B(T) = \sum_{c \in C} f(c)\, d_T(c).
```

(The instructor counted bits exactly this way. The $`B(T)`$ notation is the standard textbook form and is added here for clarity.)

**Running example (Example 1):**

| Character | Frequency |
|---|---|
| A | 8 |
| B | 4 |
| C | 2 |
| D | 1 |

The total is $`8+4+2+1 = 15`$ characters. A small sample text mentioned was "ACBA". Computers only understand binary, so such text has to be converted into 0s and 1s.

### 2.3 Naive ("normal") fixed-length coding

- There are 4 symbols, so 2 bits each is enough: A = 00, B = 01, C = 10, D = 11.
- Total length:

```math
8\cdot 2 + 4\cdot 2 + 2\cdot 2 + 1\cdot 2 = 16 + 8 + 4 + 2 = 30 \text{ bits}.
```

- **Challenge posed:** find a code with total length *less than 30* that can still be decoded.
- A student suggested ASCII. The instructor rejected it because it uses far more bits per character.
- A student also suggested a "flag bit" scheme.
- Key intuition from the discussion: **give shorter codewords to more frequent characters.** A occurs most often, so it should get the shortest code, possibly a single bit.
- Variable-length codes raise a decoding worry: how do you know where one codeword ends and the next begins? This is answered in §2.7.

### 2.4 Huffman's algorithm: idea

- Build a **binary tree bottom-up**. The characters, with their frequencies, are the **leaves**.
- The idea is **greedy**. Repeatedly take the two nodes with the **smallest frequencies** and merge them under a new internal node. The new node's frequency is the **sum** of its children's frequencies.
- Label each left edge 0 and each right edge 1, or the other way round; either convention works.
- The codeword for a character is the sequence of edge labels on the path from the **root** to its leaf.

### 2.5 Algorithm: steps and pseudocode

Steps as taught:
1. Sort the characters by frequency (already sorted in the example: 8, 4, 2, 1).
2. Take the two lowest-frequency nodes and make them children of a new internal node whose frequency is their sum.
3. Label the two child edges 0 and 1.
4. Put the new node back among the remaining ones and repeat until a single node (the root) remains.
5. Read each codeword off the root-to-leaf path.

Standard implementation with a min-priority queue. This is the textbook form; the lecture described it only in words.

```
HUFFMAN(C, f):
    n = |C|
    Q = min-priority queue of leaf nodes, keyed by frequency f
    for i = 1 to n - 1:
        allocate new node z
        x = EXTRACT-MIN(Q)          // smallest frequency
        y = EXTRACT-MIN(Q)          // second smallest
        z.left = x ; z.right = y    // edge labels 0 and 1 (convention)
        z.freq = x.freq + y.freq
        INSERT(Q, z)
    return EXTRACT-MIN(Q)           // root of the Huffman tree

CODEWORDS(node, prefix):
    if node is a leaf: code[node.char] = prefix
    else:
        CODEWORDS(node.left,  prefix + "0")
        CODEWORDS(node.right, prefix + "1")
```

**Why it is greedy (asked at the end of class):** at every step it commits to the locally best choice, which is to merge the two least frequent items. It never revisits that choice.

### 2.6 Worked Example 1: A=8, B=4, C=2, D=1

Tree construction, as drawn on the board:

1. **Merge D (1) and C (2)** into an internal node of frequency $`1+2 = 3`$.
2. **Merge the 3-node and B (4).** Since $`3 < 4`$, B becomes the sibling of the 3-node. The new internal node has frequency $`3+4 = 7`$.
3. **Merge A (8) and the 7-node.** The root has frequency $`8+7 = 15`$. Only one node remains, so stop.

**The tree in words:**
- The root (15) has A (8) as its child on the 0-edge and the internal node 7 on the 1-edge.
- Node 7 has B (4) on its 0-edge and internal node 3 on its 1-edge.
- Node 3 has C (2) on its 0-edge and D (1) on its 1-edge.
- The tree is a "spine" going down to the right, with one leaf hanging off each level.

**Resulting codes** (as read out in class):

| Char | Freq | Code | Length |
|---|---|---|---|
| A | 8 | 0 | 1 |
| B | 4 | 10 | 2 |
| C | 2 | 110 | 3 |
| D | 1 | 111 | 3 |

(The class read out "110 and then 111" after B. Which of C and D gets 110 depends only on the left/right convention at the bottom merge. The total cost is the same either way.)

**Total length:**

```math
8\cdot 1 + 4\cdot 2 + 2\cdot 3 + 1\cdot 3 = 8 + 8 + 6 + 3 = 25 \text{ bits} \;<\; 30.
```

(In class students fumbled the arithmetic aloud. The instructor's tally was "8, then $`4\times 2 = 8`$, then 3-bit codes for the remaining 3 occurrences", which gives 25.)

**Optimality:** the instructor stated that Huffman also *proved* no prefix code can use fewer bits (here, fewer than 25). A student asked how this is proved. The reply was garbled ("proof is sliding", possibly "it's in the slides"), and **the proof was not covered in class.** A standard sketch is given in §2.9.

### 2.7 Worked Example 2 (in-class exercise): "MISSISSIPPI"

**Frequencies:** M = 1, I = 4, S = 4, P = 2, for a total of 11 characters.

**Construction:**

1. **Merge M (1) and P (2)** into a node of frequency 3. The instructor put M on the 1-edge and P on the 0-edge.
2. Next smallest: the 3-node, then a tie between **S (4) and I (4)**. The instructor noted you may pick either. The class picked S: **merge 3-node and S** into a node of frequency 7. S goes on the 0-edge and the 3-node on the 1-edge.
3. **Merge the 7-node and I (4)** into the root, frequency 11. The 7-node goes on the 0-edge and I on the 1-edge.

**Tree in words:**
- The root (11) has I as a leaf on the 1-side and node 7 on the 0-side.
- Node 7 has S as a leaf on the 0-side and node 3 on the 1-side.
- Node 3 has P on the 0-side and M on the 1-side.

**Codes (as given in class):**

| Char | Freq | Code | Bits used |
|---|---|---|---|
| I | 4 | 1 | $`4\times1 = 4`$ |
| S | 4 | 00 | $`4\times2 = 8`$ |
| P | 2 | 010 | $`2\times3 = 6`$ |
| M | 1 | 011 | $`1\times3 = 3`$ |

**Total:**

```math
4 + 8 + 6 + 3 = 21 \text{ bits}.
```

A fixed 2-bit code would cost $`11 \times 2 = 22`$ bits. This total was computed for these notes and was not stated in class.

**Encoded message.** M I S S I S S I P P I becomes:

```
011 1 00 00 1 00 00 1 010 010 1   →   011100001000010100101   (21 bits)
```

(The bit string was read aloud in class but is garbled in the transcript. The string above is reconstructed from the code table.)

**Tie-breaking remarks from class:**
- Picking I instead of S at step 2, or swapping the 0/1 labels, gives a *different* code but the *same* total length.
  - Check: if I is picked, the codes are S = 1, I = 00, P = 010, M = 011, and the cost is again 21.
- Whichever tree is used, decoding is correct as long as the receiver uses the same tree.
- The bits 0 and 1 are just symbols; their "meaning" comes only from the tree.

### 2.8 Decoding and the prefix-free property

**What must be sent:** the receiver needs the code, i.e. the Huffman tree or the code table, along with the bit string.

**Decoding procedure** (worked out with students on the MISSISSIPPI string):

```
DECODE(bits, root):
    node = root
    for each bit b in bits:
        node = (b == 0) ? node.left : node.right
        if node is a leaf:
            output node.char
            node = root          // restart for next character
```

**Trace on the MISSISSIPPI string** (using a student's table-matching description):
1. Read 0: it matches the start of three codes. Read 01: it matches two codes (010, 011). Read 011: exact match, output **M**, restart.
2. Read 1: immediate match, output **I**, restart.
3. Read 0, then 00: match, output **S**. Continue the same way to recover MISSISSIPPI.

**Why decoding is never ambiguous:**

> **Prefix-free property:** no codeword is a prefix of any other codeword.

This holds because every character sits at a **leaf**. A codeword is a root-to-leaf path, and no leaf lies on the path to another leaf. So the moment you reach a leaf, the character is determined, and no longer codeword could have started the same way.

- The property holds for any alphabet size, e.g. all 26 letters, or digits.
- For a large alphabet, rare characters can get long codewords; how long depends on the frequencies.

A student's guess that the number of bits is always odd, or that the string splits into fixed blocks of three, was rejected. Neither holds in general.

### 2.9 Correctness and complexity (standard material, not derived in class)

These points complete the required algorithm write-up. They follow the standard textbook (CLRS) treatment and **were not presented in this lecture.**

**Correctness sketch:**
- **Greedy-choice lemma.** Let $`x, y`$ be the two least frequent characters. There is an optimal prefix-code tree in which $`x`$ and $`y`$ are sibling leaves at maximum depth.
  - Proof idea: take any optimal tree and swap $`x, y`$ with the deepest sibling pair $`a, b`$.
  - Since $`f(x) \le f(a)`$ and $`d(x) \le d(a)`$, the cost change is $`(f(a)-f(x))(d(x)-d(a)) \le 0`$. So the cost does not increase.
- **Optimal substructure.** Replace $`x, y`$ by a new character $`z`$ with $`f(z) = f(x) + f(y)`$. If $`T'`$ is optimal for the reduced alphabet, then expanding $`z`$ back into $`x, y`$ gives an optimal $`T`$, because

```math
B(T) = B(T') + f(x) + f(y).
```

- Induction on $`|C|`$ then shows Huffman's tree is optimal among all prefix codes.

**Time complexity** with a binary min-heap, for $`n = |C|`$ characters:
- Building the heap takes $`O(n)`$.
- There are $`n-1`$ iterations, each with two EXTRACT-MIN and one INSERT at $`O(\log n)`$ each.

```math
T(n) = O(n) + (n-1)\cdot O(\log n) = O(n \log n).
```

- If the frequencies are already sorted, a two-queue method gives $`O(n)`$ (standard extension).

**Space:**
- The tree has $`n`$ leaves and $`n-1`$ internal nodes, so it takes $`O(n)`$ space.
- Encoding a text of length $`m`$ takes $`O(m)`$ extra time after the code table is built.
- Decoding takes time linear in the number of encoded bits.

---

## 3. Exam / Assignment Notes

- No specific exam or assignment instructions were given in the recoverable part of the lecture.
- The instructor called Huffman coding "slightly advanced" and said he chose it deliberately. It is the final greedy example of the course.
- Be able to:
  - build the Huffman tree from a frequency table;
  - read off the codewords;
  - compute the total bit count and compare it with fixed-length coding (e.g. 30 vs 25 bits);
  - encode and decode a string such as MISSISSIPPI;
  - explain the **prefix-free property**;
  - explain **why the algorithm is greedy** (always merge the two smallest frequencies).
- The instructor stressed understanding the question itself: the numbers in the table are *frequencies* of characters in a text.
- Ties and left/right choices change the codes but not the optimal total length.

<!-- nav -->
← [Session 5 (2026-12-14)](DSM-207-5_2026-12-14_Bodhisatwa-Mazumdar-Ranveer-Singh.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->
