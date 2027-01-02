---
course: DSM 204
date: 2026-12-25
start: 10:45am
session: "9-10"
faculty: Pradip Banerjee
---

<!-- nav -->
← [Session 7-8 (2026-12-22)](DSM-204-7-8_2026-12-22_Pradip-Banerjee.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->

# DSM-204 — Session 9–10: Inventory Valuation, Equity-Section Corporate Actions, and an Introduction to the Cash Flow Statement

**Instructor:** Pradip Banerjee  
**Course:** DSM-204, Understanding Financial Statements and Functions of Finance

> **Reading notes:** All amounts are in Indian rupees (₹). "Crore" means $`10^{7}`$ and "lakh" means $`10^{5}`$. The recording has many speech-to-text errors and some Hindi/Hinglish speech. Wherever a figure had to be worked out from garbled audio, it is marked **⚠ inferred**.

---

## 1. Overview

This session finished the module on **accounting policy choices that let managers inflate or deflate reported profit**. The last of the four policy issues was **inventory valuation** (FIFO, LIFO and weighted average). A numerical example showed how the choice changes the value of closing stock, then COGS, then profit, and finally tax. The instructor explained why LIFO is prohibited in India but allowed in the US.

The session then moved to **management (corporate) actions and their effect on the equity section of the balance sheet**. It began with the agency problem and the idea of authorised versus issued capital. A running example then traced the equity section through:

- an initial share issue at a premium,
- accumulation of retained earnings,
- a 1:1 bonus issue,
- a share buyback,
- a 1:10 stock split, and
- a 1:1 rights issue.

Along the way it covered why firms do buybacks, splits and bonuses, the concept of "cosmetic events", and market capitalisation.

Finally, the instructor introduced the **cash flow statement**:

- its three sections (operating, investing, financing), with examples of each, and
- the four adjustments used under the **indirect method** to turn net profit into cash flow from operations.

Full worked numericals on cash flow statements are promised for the next class.

---

## 2. Topics Covered, in Order

### 2.1 Recap: the four "policy issues" (managerial accounting choices)

Each of these is a subjective choice that can inflate or deflate reported profit:

1. **Depreciation.** Higher depreciation gives lower profit, and vice versa.
2. **Revenue recognition.** When and how much revenue is recognised directly affects profit.
3. **Provision for bad and doubtful debts.** (The ASR writes "bed and down full day"; this is what was meant.) The example from last class was a provision of 5% versus 0.2%: a different provision rate gives a different profit.
4. **Inventory valuation.** This is today's topic.

### 2.2 Inventory valuation: FIFO, LIFO and weighted average

**The tumbler analogy.** Think of inventory poured into a tumbler.

- **LIFO (Last In, First Out):** take inventory out from the top, so the latest purchases leave first.
- **FIFO (First In, First Out):** take inventory out from the bottom outlet, so the earliest purchases leave first.

**Key point stressed by the instructor:** the concern is **valuation**, not the physical movement of goods. Physical movement belongs to inventory management. Here the question is only what value is assigned to closing stock.

**Definitions**

| Term | Meaning |
|---|---|
| **FIFO** | Goods bought first are assumed sold first. Closing stock is therefore valued at the **most recent** purchase prices. |
| **LIFO** | Goods bought last are assumed sold first. Closing stock is therefore valued at the **oldest** purchase prices. |
| **Weighted average** | Closing stock is valued at the average cost per unit of all purchases. |
| **Closing stock (closing inventory)** | Units physically found in the warehouse at year end, valued by one of the methods above. |
| **COGS (cost of goods sold)** | Cost of the goods actually sold during the period. |

#### Worked example: an inflationary economy

In an inflationary economy prices rise every quarter. The firm buys **100 units every quarter**.

| Quarter | Units purchased | Price per unit (₹) | Purchase value (₹) |
|---|---|---|---|
| Q1 | 100 | 100 | 10,000 |
| Q2 | 100 | 105 | 10,500 |
| Q3 | 100 | 110 | 11,000 |
| Q4 | 100 | 115 | 11,500 |
| **Total** | **400** | | **43,000** |

*Check:* $`10{,}000 + 10{,}500 + 11{,}000 + 11{,}500 = 43{,}000`$ ✔

**Closing stock found at year end: 50 units.** At one point the ASR says "500 units", but the instructor clearly uses 50.

**Closing stock under each method**

FIFO values the remaining 50 units at the latest price, ₹115:

```math
\text{Closing stock}_{\text{FIFO}} = 50 \times 115 = \text{₹}5{,}750
```

⚠ The audio at this point is garbled ("150, 150 … 575.5.5.7.7…"). The Q4 price of ₹115 was stated clearly earlier, and "575…" matches 5,750.

LIFO values the remaining 50 units at the oldest price, ₹100:

```math
\text{Closing stock}_{\text{LIFO}} = 50 \times 100 = \text{₹}5{,}000
```

The ASR says "I am a thousand" here. A student later confirms "we got 5,000".

Weighted average first finds the average cost per unit:

```math
\text{Weighted average price} = \frac{\text{Total purchase value}}{\text{Total units}} = \frac{43{,}000}{400} = \text{₹}107.50 \text{ per unit}
```

```math
\text{Closing stock}_{\text{WA}} = 50 \times 107.50 = \text{₹}5{,}375
```

**Summary of the three methods**

| Method | Units | Rate (₹) | Closing stock (₹) |
|---|---|---|---|
| FIFO | 50 | 115.00 | 5,750 ⚠ inferred (see above) |
| Weighted average | 50 | 107.50 | 5,375 |
| LIFO | 50 | 100.00 | 5,000 |

- In inflation, FIFO and LIFO sit at the **two extremes**.
- Weighted average always lies **somewhere in between**.

#### Why the choice matters: the link to profit and tax

A student supplied the COGS formula:

```math
\text{COGS} = \text{Opening stock} + \text{Purchases} - \text{Closing stock}
```

For a **pure trading business** (for example, buying and selling garments with no other costs):

```math
\text{Profit} = \text{Sales} - \text{COGS}
```

With opening stock and purchases held constant, the chain of effects in an inflationary economy is:

| | LIFO | FIFO |
|---|---|---|
| Closing stock | Lower (₹5,000) | Higher (₹5,750) |
| COGS (a smaller or larger amount is deducted) | **Higher** | **Lower** |
| Reported profit | **Lower** | **Higher** |
| Income tax (based on profit) | **Lower** | **Higher** |

The framework taught is:

> inventory valuation → COGS → reported profit → reported tax

**Student question.** Does a company on LIFO pay less tax over the years?

**Answer.** Yes. Over time a LIFO company pays lower tax to the government.

#### Regulatory position (accounting standard)

- **In India, LIFO is prohibited** as a method of inventory valuation. The instructor said "as per our accounting standard" without giving the number.
  - The relevant standards are **AS 2 / Ind AS 2, "Valuation of Inventories"**. These are the Indian accounting standards that prescribe how inventory is measured and which cost formulas may be used.
  - Only **FIFO or weighted average** are allowed.
  - IFRS (IAS 2) also prohibits LIFO.
- **In the US, LIFO is allowed** (under US GAAP).
- The instructor's stated reason for the prohibition was that LIFO gives lower reported profit and lower taxable income.
- In India:
  - FIFO gives higher reported profit and higher tax.
  - Weighted average reduces profit and tax slightly compared with FIFO, but not to a significant extent.
- **Most Indian companies use the weighted average method.**

---

### 2.3 Management actions and the equity section: background

#### Structure of a public limited company

- Examples given: Reliance Industries, Tata Steel, Infosys.
- These companies have thousands of shareholders spread "from Kashmir to Kanyakumari".
- Anyone holding even one share is an **owner**.

There are two problems:

1. Owners are **geographically dispersed**. For example, the head office may be in Mumbai while owners live all over the country.
2. Owners work in **different professions** and lack the skills to run the business.

So the owners hire professional **top management**, paid by salary, to run the company on their behalf.

#### Agency problem

| Term | Meaning |
|---|---|
| **Principal** | The owners, i.e. the shareholders. |
| **Agent** | The managers hired to run the company on the owners' behalf. |
| **Agency problem / agency conflict** | The conflict between shareholders (principal) and managers (agent). Owners cannot monitor managers day to day, so managers may pursue their **own** wealth instead of the owners' wealth, taking actions that are not in the company's best interest. |

- The manager's *expected* objective is to maximise profit, expand the company and create wealth for shareholders, who are the rightful owners of the profit.
- The agency problem is described as the **heart of finance**. It will be covered in depth in the next course, *Financial Management*, taught by another professor.

#### The balance sheet equation and the equity section

```math
\text{Assets} = \text{Liabilities} + \text{Capital}
```

In these notes:

```math
\text{Capital (total equity)} = \text{Equity share capital} + \text{Reserves and surplus}
```

#### Authorised share capital

- **Authorised share capital** is the maximum number of shares the company is permitted to issue in future. In the example it is **30 crore equity shares**.
- It is stated in the **Memorandum of Association / Articles of Association**, the company's constitutional documents.
- It is **not shown in the balance sheet**. It is "just a number in the background".
- Any **fresh issue** of shares (a new issue or a rights issue) comes out of the unused authorised capital, up to the 30-crore limit. A student asked this and the instructor confirmed it.

---

### 2.4 Running example: the equity section through successive corporate actions

> **Note:** In class the instructor drew **only the equity (capital) side** of the balance sheet for this example. No asset side or liabilities were given. The tables below therefore show the equity section in full. Asset-side effects, mainly cash, are described in the journal-entry tables that follow each stage.

#### Definitions for this section

| Term | Meaning |
|---|---|
| **Face value (par value)** | The nominal value per share printed on it. Here it is ₹10; older issues were usually ₹10, newer ones may be ₹5, ₹2 or ₹1. |
| **Issue price** | The price at which the company actually sells new shares. In an IPO the company announces a **price band**, investors bid, and a final **cut-off price** is fixed. |
| **Share premium** | Issue price minus face value. It is credited to reserves and surplus. |
| **Reserves and surplus** | Contains share premium **and** undistributed profits (retained earnings). |
| **Retained earnings** | Profit not distributed as dividend and kept in the business. |

#### Stage A: initial issue (IPO)

- Issued **1 crore shares**.
- Face value **₹10**.
- Issue price **₹200**.

```math
\text{Share premium per share} = 200 - 10 = \text{₹}190
```

```math
\text{Share capital} = 1 \text{ crore} \times 10 = \text{₹}10 \text{ crore}, \qquad \text{Share premium} = 1 \text{ crore} \times 190 = \text{₹}190 \text{ crore}
```

The company receives ₹200 crore. It uses this to buy land, buildings, plant, machinery, furniture and raw materials, and the business "kicks off".

#### Stage B: after several years of retaining profit

- Over roughly 5–10 years the company pays a little dividend and retains most of its profit.
- Retained earnings reach **₹900 crore**.

**Equity section after Stage B (₹ crore)**

| Item | ₹ crore |
|---|---|
| Equity share capital (1 crore shares × ₹10) | 10 |
| Reserves and surplus: share premium | 190 |
| Reserves and surplus: retained earnings | 900 |
| **Total reserves and surplus** | **1,090** |
| **Total equity** | **1,100** |

*Check:* $`10 + 190 + 900 = 1{,}100`$ ✔

**Dividends.** A dividend can be paid out of **current profit or past profit** (retained earnings). Either way it reduces reserves and surplus.

**Student question.** Do past years' profits keep accumulating in reserves and surplus?

**Answer.** Yes. The instructor gave this illustration:

- Last year's retained earnings were ₹900 crore.
- This year's profit is ₹150 crore.
- Dividend paid is ₹25 crore.
- The retained amount is $`150 - 25 = \text{₹}125`$ crore.

```math
900 + 125 = \text{₹}1{,}025 \text{ crore}
```

⚠ The ASR reads "this \$500 become \$1,025". The opening figure of 900 was stated just before, and the arithmetic matches.

- This accumulation is specific to reserves and surplus. Other items behave differently; for example, a building's value goes **down** each year through depreciation.
- Uses of accumulated profit include:
  - expanding current operations (new land, new factory),
  - starting a new business, and
  - **acquiring** another company.

Accumulated profit is an alternative to taking a loan for expansion.

#### Stage C: bonus issue, 1:1

**Definition.** A **bonus issue** is a free issue of extra shares to existing shareholders, paid for out of reserves. In a 1:1 bonus, a holder of one share receives one more share **free of cost**.

- Shares go from 1 crore to **2 crore** at ₹10 each. Share capital is therefore **₹20 crore**.
- The extra ₹10 crore is not paid by shareholders. It is transferred from reserves and surplus.
- Reserves and surplus fall to $`1{,}090 - 10 = 1{,}080`$.

**Equity section: before and after the bonus issue (₹ crore)**

| Item | Before bonus | After bonus |
|---|---|---|
| Equity share capital | 10 (1 crore × ₹10) | 20 (2 crore × ₹10) |
| Reserves and surplus | 1,090 | 1,080 |
| **Total equity** | **1,100** | **1,100** |

*Check:* $`20 + 1{,}080 = 1{,}100`$ ✔. **Total equity is unchanged.**

**Journal entry for the bonus issue** (standard entry for the transaction shown; not dictated in class):

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Reserves and surplus (share premium / retained earnings) | 10 | |
| To Equity share capital | | 10 |

| Effect on | Change |
|---|---|
| Assets | No change (no cash moves) |
| Liabilities | No change |
| Equity | Share capital +10, reserves −10, so **net 0** |

**Market price effect**

- Price before the bonus is ₹500.
- Overnight nothing real changes, but the supply of shares doubles while demand stays the same.
- The price theoretically halves:

```math
\text{Theoretical price after bonus} = \frac{500}{2} = \text{₹}250
```

**Important side point.** Once shares are listed, **market price movements have no impact on the company's books**.

- Only the issue price, i.e. the initial money raised, enters the balance sheet.
- *Student question example:* you buy a share at ₹200 and it later rises to ₹250 (the ASR also mentions ₹350). The gain or loss belongs to the **shareholder**. It has nothing to do with the company's profit and loss account or its balance sheet.

**Why do companies issue bonus shares?** A student asked. The instructor said it is a very common, regular practice and that the reasons would be discussed later (see the "cosmetic events" discussion in §2.4 Stage E).

#### Stage D: share buyback

**Definition.** A **share buyback** is a company repurchasing its own shares from shareholders.

- In India, shares bought back must be **extinguished** (cancelled).
- The buyback price is generally **above** the market price, to give shareholders an incentive to sell.

**Facts of the example**

- The buyback happens a few years after the bonus.
- The market price had fallen to ₹250 after the bonus, then risen to **₹400** at the time of the buyback.
- The company buys back **1 crore shares at ₹400**. Face value is still ₹10.

```math
\text{Cash paid} = 1 \text{ crore} \times 400 = \text{₹}400 \text{ crore}
```

The ₹400 per share is split into:

- face value of ₹10, which reduces share capital by ₹10 crore, and
- the excess of ₹390, which reduces reserves and surplus by ₹390 crore.

The instructor posed the question "minus 400 or minus 390 from reserves?" The answer: ₹390 crore comes from reserves and ₹10 crore from share capital, so the total reduction in equity is ₹400 crore.

**Equity section: before and after the buyback (₹ crore)**

| Item | Before buyback (after bonus) | After buyback |
|---|---|---|
| Equity share capital | 20 (2 crore × ₹10) | 10 (1 crore × ₹10) |
| Reserves and surplus | 1,080 | 690 ⚠ |
| **Total equity** | **1,100** | **700** |

⚠ The audio here is heavily garbled. The instructor stated "1080 … subtract 390", and "1,100 minus 400" for total equity. The figure of 690 is simply $`1{,}080 - 390`$. *Check:* $`10 + 690 = 700 = 1{,}100 - 400`$ ✔

**Journal entry for the buyback** (standard entry; not dictated in class):

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Equity share capital | 10 | |
| Reserves and surplus | 390 | |
| To Bank / Cash | | 400 |

| Effect on | Change |
|---|---|
| Assets | Cash **−400** |
| Liabilities | No change |
| Equity | **−400** (share capital −10, reserves −390) |

*Beyond class:* under the Indian Companies Act, 2013 (s. 69), when a buyback is funded from free reserves, an amount equal to the nominal value (here ₹10 crore) is transferred to a **Capital Redemption Reserve**. This is a movement *within* reserves, so the totals above do not change.

**Student question.** Total equity falls, so why buy back?

The instructor gave three reasons:

1. **A way of returning money to shareholders.** It is an alternative to dividends. The company offers above the market price, otherwise shareholders would not sell.
2. **Advantage over dividends: dividends are "sticky".**
   - Once a company pays a dividend regularly, it is expected to keep paying the same amount or percentage.
   - Cutting or stopping the dividend sends a **negative signal** to the market.
   - A buyback is a **one-time event** (once in 3, 4, 5 or 10 years), so it creates no continuing commitment and no negative signal.
   - Over the last 2–3 decades, companies have paid less dividend and relied more on buybacks to distribute profit.
3. **Anti-takeover defence.**
   - An acquirer needs a **controlling stake of 51%**.
   - If many shares float in the market, a rival can slowly buy over 51% and take control.
   - A buyback reduces the floating supply and so reduces the takeover threat.
   - The example was garbled: promoters hold about 60% (something like 60 lakh shares held, 40 lakh in the market).
   - A student asked whether a particular takeover case was an example. The instructor described it as a takeover *attempt* and said a buyback reduces such threats.

A student suggested that reduced supply raises the market price. The instructor accepted this but pointed to the takeover defence as the more important reason.

#### Stage E: stock split, 1:10

**Definition.** A **stock split** divides each existing share into several shares of smaller face value. In a 1:10 split, face value falls from ₹10 to ₹1 and the number of shares is multiplied by 10.

**Market capitalisation**

| Item | Formula |
|---|---|
| Market capitalisation (market valuation of the company) | $`\text{Market capitalisation} = \text{Number of issued shares} \times \text{Current market price per share}`$ |

**Illustration with separate numbers**

- Face value ₹10, market price ₹5,000, 1 crore shares issued.

| | Before split | After 1:10 split |
|---|---|---|
| Face value (₹) | 10 | 1 |
| Number of shares | 1 crore | 10 crore |
| Market price (₹), theoretical | 5,000 | 500 |
| Market capitalisation (₹ crore) | $`1 \times 5{,}000 = 5{,}000`$ | $`10 \times 500 = 5{,}000`$ |
| An investor holding 1 share: value of holding (₹) | 5,000 | 10 shares × 500 = 5,000 |

Supply rises ten times while demand stays the same, so the price theoretically falls to one-tenth. Market capitalisation and each investor's wealth are unchanged. Proportionate holdings also stay the same, so a split does **not** make acquisition easier (a student asked this).

**Balance sheet effect**

The instructor applied the split to the running example, where 1 crore shares of ₹10 were outstanding after the buyback.

| Item (₹ crore) | Before split | After 1:10 split |
|---|---|---|
| Equity share capital | 10 (1 crore × ₹10) | 10 (10 crore × ₹1) |
| Reserves and surplus | Unchanged; figure not clear in the recording | Unchanged; figure not clear in the recording |
| **Total equity** | Not clear in the recording | Not clear in the recording (same as before split) |

- Only the number of shares and the face value change. There is **no journal entry amount** and no effect on assets, liabilities or equity.
- If the example continues from Stage D, reserves would be 690 and total equity 700 on both sides. This is ⚠ inferred, not stated.

**Cosmetic events**

- Both **bonus issues and stock splits are "cosmetic events"**. They change appearance but have **no real economic implication**.
- Neither the shareholder's wealth nor the company's valuation changes.
- The instructor's analogy: cosmetics change how a face looks, but the person behind them is the same.

**Why split anyway?**

- Small, wealth-constrained individual investors are priced out. *Example:* an investor with ₹4,000 cannot buy a single share at ₹5,000.
- After the split they can buy at ₹500.
- This **unfulfilled demand** is now met. Demand rises, so the actual price tends to settle **above** the theoretical ₹500 (the instructor suggested perhaps ₹530–550).
- Institutional investors (mutual funds, insurance companies) invest in crores, so a high price does not bother them. Individuals are the ones constrained.

**Counter-examples: companies that never split**

- **MRF.** Its share price is very high; the ASR says "30,000", which is unclear. Even one share is unaffordable for many investors. It is an "ideal candidate" for a split but has not done one.
- **Berkshire Hathaway** is similar.

**Student question.** Why wouldn't such a company split?

**Answer.** It is purely a management decision. Management may not want small investors as clients, and a high price signals prestige or "glamour". These companies are outliers.

#### Stage F: rights issue, 1:1

**Definition.** A **rights issue** is an offer of new shares to **existing shareholders only**, in proportion to their holdings, at a **discount to the market price**.

- In a 1:1 rights issue, each share held gives the right to buy one more.
- The company could instead sell the shares in the open market. It gives existing shareholders first opportunity, at a lower price, as a benefit to them.
- Otherwise it is "just like a fresh issue of shares", drawn from authorised capital.

**Example**

- Market price ₹300.
- 1 crore new shares issued at face value ₹10.
- **Premium of ₹260 crore** added to reserves and surplus (₹260 per share).

This implies:

```math
\text{Rights issue price} = 10 + 260 = \text{₹}270 \text{ per share}
```

That is a ₹30 discount to the ₹300 market price. ⚠ The ₹270 issue price is derived from the stated premium and face value; it was not clearly spoken.

**Equity section: before and after the rights issue (₹ crore)**

| Item | Before rights issue | After rights issue |
|---|---|---|
| Equity share capital | 10 (1 crore × ₹10) | 20 (2 crore × ₹10) |
| Reserves and surplus | Not clear in the recording | Previous figure + 260 |
| **Total equity** | Not clear in the recording | Previous figure + 270 |

If the example continues from Stage D, reserves would go from 690 to 950 and total equity from 700 to 970. This is ⚠ inferred, not stated.

**Journal entry for the rights issue** (standard entry; not dictated in class):

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Bank / Cash (1 crore × ₹270) | 270 | |
| To Equity share capital (1 crore × ₹10) | | 10 |
| To Share premium / reserves and surplus (1 crore × ₹260) | | 260 |

| Effect on | Change |
|---|---|
| Assets | Cash **+270** |
| Liabilities | No change |
| Equity | **+270** (share capital +10, reserves +260) |

For completeness, **the initial IPO (Stage A)** has the same form of entry:

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Bank / Cash | 200 | |
| To Equity share capital | | 10 |
| To Share premium | | 190 |

Effect: assets +200, equity +200.

#### Summary of corporate actions

| Action | Number of shares | Share capital | Reserves and surplus | Total equity | Cash |
|---|---|---|---|---|---|
| Bonus 1:1 | Doubles | ↑ | ↓ by the same amount | No change | No change |
| Buyback | ↓ (shares extinguished) | ↓ by face value | ↓ by the excess over face value | ↓ by the total paid | ↓ |
| Stock split 1:10 | × 10 | No change (face value ÷ 10) | No change | No change | No change |
| Rights issue 1:1 | Doubles | ↑ | ↑ by the premium | ↑ by the money raised | ↑ |

---

### 2.5 Introduction to the cash flow statement

This links back to the **cash account** prepared earlier in the course (the instructor referred to a cash account solved in the first days on campus). That account recorded **inflows and outflows** of cash.

**Blank format of a cash account** (as used earlier in the course):

| Receipts (inflows) | ₹ | Payments (outflows) | ₹ |
|---|---|---|---|
| Opening balance | | *(each payment)* | |
| *(each receipt)* | | Closing balance | |
| **Total** | | **Total** | |

The two totals must agree.

#### Balance sheet layout used to explain the three sections (blank format)

| Liabilities and capital | ₹ | Assets | ₹ |
|---|---|---|---|
| Equity share capital | | Fixed assets: land, building, plant and machinery | |
| Reserves and surplus | | Investments (surplus cash placed in mutual funds, government securities, etc.) | |
| Term loan | | Current assets: inventory | |
| Current liabilities: accounts payable / trade payables | | Current assets: accounts receivable | |
| | | Current assets: cash and bank | |
| **Total liabilities and capital** | | **Total assets** | |

The two totals must agree.

#### The three sections, mapped to the balance sheet

| Section | Balance sheet area | Inflow examples (from class) | Outflow examples (from class) |
|---|---|---|---|
| **Cash flow from financing (CFF)**: where the money comes from | Equity share capital, reserves, loans | Issue of equity shares; taking a loan from a bank | Buyback of shares; payment of dividend; repayment of loan |
| **Cash flow from investment (CFI)**: where the money is invested | Fixed assets, investments | Sale of an old machine; sale of surplus land | Purchase of land, machinery or furniture; construction of a building |
| **Cash flow from operations (CFO)**: everything else, i.e. day-to-day business | Remaining items (current assets and current liabilities) | Sales (cash received from customers) | Purchase of materials, transportation, utilities, advertising, **taxes**, salaries, **rent**, wages |

Clarifications from class discussion:

- A **bonus issue is not a cash flow**. It is a cosmetic event with no cash effect. A student wrongly suggested "bonus payment" and was corrected to *buyback*.
- **Rent** is an operating outflow.
- **Tax** is an operating outflow, because it arises from operations.

#### Blank format of a cash flow statement

Only the format was taught; numericals come next class.

| Particulars | ₹ |
|---|---|
| **A. Cash flow from operating activities (indirect method)** | |
| Net profit | |
| Add: non-cash expenses (e.g. depreciation) | |
| Add: loss on sale of assets / Less: gain on sale of assets | |
| Add: decrease in current assets / Less: increase in current assets | |
| Add: increase in current liabilities / Less: decrease in current liabilities | |
| **Net cash from operating activities (A)** | |
| **B. Cash flow from investing activities** | |
| Sale of fixed assets (e.g. old machine, surplus land) | |
| Less: purchase of fixed assets (land, machinery, furniture, building construction) | |
| **Net cash from investing activities (B)** | |
| **C. Cash flow from financing activities** | |
| Issue of equity shares | |
| Loans taken | |
| Less: buyback of shares | |
| Less: dividend paid | |
| Less: repayment of loans | |
| **Net cash from financing activities (C)** | |
| **Net increase / (decrease) in cash (A + B + C)** | |
| Add: opening cash and bank balance | |
| **Closing cash and bank balance** (must equal cash and bank in the closing balance sheet) | |

#### CFO under the indirect method: the four adjustments to net profit

Under the indirect method, CFO is found by **reconciling profit with cash**, i.e. adjusting net profit. The instructor asked the class to **write down these four points**. The reasons behind them will be explained next class.

1. **Add** all non-cash expenses (e.g. depreciation).
2. **Add** loss on sale of assets, **or deduct** gain on sale of assets.
3. **Add** decrease in current assets, **or deduct** increase in current assets.
4. **Add** increase in current liabilities, **or deduct** decrease in current liabilities. This is the "mirror image" of point 3.

In equation form:

```math
\text{CFO} = \text{Net profit} + \text{Non-cash expenses} + \text{Loss on sale} - \text{Gain on sale} - \Delta\text{Current assets} + \Delta\text{Current liabilities}
```

Here $`\Delta`$ means the increase over the year, which is negative if the item decreased.

---

## 3. Flagged as Important / Coming Up

- **Write down the four indirect-method adjustments** (§2.5). The instructor explicitly asked students to note them. Their rationale and **full cash-flow-statement numericals will be solved in the next class**.
- **Know the inventory chain:** valuation method → closing stock → COGS → profit → tax. Be able to compute FIFO, LIFO and weighted average closing stock as in the 4-quarter example.
- **Regulatory point:** LIFO is prohibited in India (only FIFO or weighted average; most firms use weighted average) but allowed in the US.
- **Equity-section effects of corporate actions:** be able to redraw the equity section after a bonus issue, buyback, split and rights issue. Know which actions change total equity (buyback, rights issue) and which are cosmetic (bonus issue, split).
- **Market price movements after listing do not affect the company's books.**
- **The agency problem** will be covered in depth in the next course, *Financial Management*.

<!-- nav -->
← [Session 7-8 (2026-12-22)](DSM-204-7-8_2026-12-22_Pradip-Banerjee.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->
