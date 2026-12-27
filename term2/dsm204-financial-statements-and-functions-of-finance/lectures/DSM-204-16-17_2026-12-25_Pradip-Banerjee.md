---
course: DSM 204
date: 2026-12-25
start: 10:45am
session: "16-17"
faculty: Pradip Banerjee
---

<!-- nav -->
← [Session 12-13 (2026-12-22)](DSM-204-12-13_2026-12-22_Pradip-Banerjee.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->

# DSM-204 — Session 16–17: Inventory Valuation, Corporate Actions on Equity, and an Introduction to the Cash Flow Statement

**Instructor:** Pradip Banerjee
**Course:** DSM-204, Understanding Financial Statements and Functions of Finance

> **Notes on the transcript.** The audio contained many speech-to-text errors and some Hindi/Hinglish passages. Every figure that had to be reconstructed is marked **⚠ inferred**. The amounts are Indian rupees (₹), usually in crore. Where the transcript shows "\$", it is a transcription error for ₹.

---

## 1. Overview

This session finished the module on **accounting policy choices that let managers inflate or deflate reported profit**. The fourth and last policy issue was **inventory valuation**, comparing FIFO, LIFO and weighted average using a numerical example. The session also covered how the choice of method affects COGS, profit and tax, and why LIFO is prohibited in India.

The class then moved to **managerial or corporate actions and their effect on the equity section of the balance sheet**. This part started with the agency problem. It then followed one company through:

- authorised capital
- an IPO at a premium
- retained earnings
- a 1:1 bonus issue
- a share buyback
- a stock split
- a 1:1 rights issue

The instructor explained why companies take each action and which actions are only "cosmetic".

The session ended with an **introduction to the Cash Flow Statement**. This covered its three sections (operating, investing and financing), examples of each, and the four adjustments used in the indirect method. These adjustments will be explained and practised numerically next class.

---

## 2. Topics Covered (in teaching order)

### 2.0 Recap: the four policy issues that change reported profit

The previous classes covered three management policy choices. Each one involves subjective judgement and can raise or lower reported profit.

1. **Depreciation.** A higher or lower depreciation charge lowers or raises profit.
2. **Revenue recognition.** The decision on when and how much revenue to recognise directly affects profit.
3. **Provision for bad and doubtful debts.** The provision is a subjective estimate. For example, providing 5% versus 0.2% of debtors changes profit.
4. **Inventory valuation.** This was today's topic. It works through Cost of Goods Sold (COGS).

---

### 2.1 Inventory valuation

**Tumbler analogy.** Picture inventory poured into a tumbler.
- Taking units from the **top**, which are the most recent, is **LIFO**: *Last In, First Out*.
- Taking units from the **bottom outlet**, which are the oldest, is **FIFO**: *First In, First Out*.

**Key point: this is about valuation, not physical movement.** The topic is what value is placed on the closing stock. How goods actually move in the warehouse belongs to inventory management, which is a different subject.

**Methods permitted in India:** FIFO and weighted average. LIFO is not permitted (see 2.1.4).

#### 2.1.1 Worked example: inflationary economy

Prices rise each quarter. The firm buys 100 units every quarter.

| Quarter | Units purchased | Price per unit (₹) | Purchase value (₹) |
|---|---|---|---|
| Q1 | 100 | 100 | 10,000 |
| Q2 | 100 | 105 | 10,500 |
| Q3 | 100 | 110 | 11,000 |
| Q4 | 100 | 115 | 11,500 |
| **Total** | **400** | — | **43,000** |

A physical count at year end finds **closing stock of 50 units**. (The transcript once says "500 units"; the instructor clearly meant 50.)

**Valuation of the 50 units of closing stock**

| Method | Which units are assumed left over | Calculation | Closing stock (₹) |
|---|---|---|---|
| FIFO | The latest purchases (Q4 @ ₹115) | $`50 \times 115`$ | **5,750** ⚠ inferred (audio garbled as "575.5…", price heard as "150") |
| LIFO | The earliest purchases (Q1 @ ₹100) | $`50 \times 100`$ | **5,000** (confirmed by a student) |
| Weighted average | The average cost of all units | $`50 \times 107.50`$ | **5,375** |

**Weighted average cost per unit:**

```math
\text{Weighted average cost} = \frac{\text{Total cost of purchases}}{\text{Total units purchased}} = \frac{43{,}000}{400} = 107.50 \text{ (₹ per unit)}
```

The **weighted average result always lies between FIFO and LIFO**. FIFO and LIFO are the two extremes.

#### 2.1.2 Why the choice matters: the link to COGS and profit

For a pure trading business (for example, buying and selling garments with no other costs):

```math
\text{COGS} = \text{Opening stock} + \text{Purchases} - \text{Closing stock}
```

```math
\text{Profit} = \text{Sales} - \text{COGS}
```

Opening stock and purchases stay the same whichever method is used. Only closing stock changes. The chain of effects in a period of rising prices is:

| Method | Closing stock | COGS | Reported profit | Tax |
|---|---|---|---|---|
| LIFO | Lower (₹5,000) | Higher, because a smaller amount is deducted | Lower | Lower |
| FIFO | Higher (₹5,750) | Lower | Higher | Higher |
| Weighted average | In between (₹5,375) | In between | In between | Slightly lower than FIFO, but not by much |

**Illustration (my extension; not calculated in class).** Assume opening stock is zero.

| Method | COGS calculation | COGS (₹) |
|---|---|---|
| FIFO | $`43{,}000 - 5{,}750`$ | 37,250 |
| Weighted average | $`43{,}000 - 5{,}375`$ | 37,625 |
| LIFO | $`43{,}000 - 5{,}000`$ | 38,000 |

With the same sales figure, profit under LIFO is ₹750 lower than under FIFO.

#### 2.1.3 The tax question raised by a student

A student asked whether a company using LIFO pays less tax over the years. The instructor answered **yes**. Under LIFO, estimated profit is lower, so estimated tax is lower. Over time, the government collects less tax.

#### 2.1.4 Regulatory position

- **India:** LIFO is **prohibited** under the applicable accounting standard. Companies must use **FIFO or weighted average**.
  - The instructor did not name the standard. It is **AS 2 / Ind AS 2, "Valuation of Inventories"**, which follows IAS 2 under IFRS. These standards say inventory is measured at the lower of cost and net realisable value, and they allow only FIFO or weighted-average cost formulas (or specific identification for items that are not interchangeable).
  - The reason given in class was the **lower reported profit and lower taxable income** that LIFO produces.
- **Most Indian companies use weighted average.**
- **USA:** LIFO **is allowed** under US GAAP.

**Summary of the framework:** inventory valuation method → closing stock → COGS → reported profit → reported tax.

---

### 2.2 Corporate or managerial actions and the equity section

The focus now moves from *policy choices* to *management actions* that change the **capital (equity) section** of the balance sheet:

```math
\text{Assets} = \text{Liabilities} + \text{Capital}
```

```math
\text{Total equity} = \text{Equity share capital} + \text{Reserves and surplus}
```

#### 2.2.1 Background: how a public limited company works and the agency problem

- Large listed companies such as Reliance Industries, Tata Steel and Infosys have **thousands of shareholders spread across the country** ("from Kashmir to Kanyakumari"). They work in different professions.
- Anyone holding even one share is an **owner**.
- Two problems follow:
  1. Owners are geographically scattered.
  2. Owners usually lack the skills needed to run the business.
- Owners therefore hire **professional top management** on salary to run the company for them.

**Definitions**

- **Principal:** the owners (shareholders).
- **Agent:** the managers hired to act for the principals.
- **Agency problem / agency conflict:** the conflict of interest between shareholders (principal) and managers (agent).
  - Owners expect managers to maximise profit, expand the company and create shareholder wealth.
  - Owners cannot monitor managers day to day. Managers may therefore act to maximise **their own** wealth instead of the owners'.

The agency problem is "the heart of finance". It will be covered in detail in the next course, **Financial Management**.

#### 2.2.2 Authorised share capital

- **Definition:** the maximum number of shares a company is legally allowed to issue. It is set out in the **Memorandum of Association / Articles of Association**.
- **Example:** authorised capital = **30 crore equity shares**.
- The instructor said this does not appear on the face of the balance sheet; it sits "in the background". (In Indian practice, Schedule III of the Companies Act, 2013 requires authorised capital to be disclosed in the **notes** on share capital.)
- **Any fresh issue of shares, including a rights issue, must stay within the authorised limit.** In this example that limit is 30 crore shares.

#### 2.2.3 Initial issue of shares (IPO) at a premium

**Data**
- Shares issued: **1 crore**
- Face value (par value): **₹10 per share**. Older issues were mostly at ₹10; today, face values of ₹5, ₹2 and ₹1 are also common.
- Issue price: **₹200 per share**. In an IPO, the company announces a **price band**, investors bid, and the company sets the final **issue price** (also called the **cut-off price**).

**Definitions**
- **Face value:** the nominal value written on the share.
- **Issue price:** the price at which the company actually sells the share.
- **Share premium (securities premium):**

```math
\text{Share premium per share} = \text{Issue price} - \text{Face value} = 200 - 10 = 190 \text{ (₹)}
```

**Calculations**

```math
\text{Share capital} = 1 \text{ crore} \times 10 = 10 \text{ (₹ crore)}
```

```math
\text{Securities premium} = 1 \text{ crore} \times 190 = 190 \text{ (₹ crore)}
```

```math
\text{Cash raised} = 1 \text{ crore} \times 200 = 200 \text{ (₹ crore)}
```

**Journal entry**

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Bank / Cash | 200 | |
| Equity share capital (1 crore × ₹10) | | 10 |
| Securities premium (in reserves and surplus) | | 190 |

**Effect on the accounting equation**

| Assets | Liabilities | Equity |
|---|---|---|
| Cash +200 | No change | Share capital +10; reserves and surplus (premium) +190 |

The ₹200 crore is used to buy land, buildings, plant, machinery, furniture and raw materials, and business begins.

**Reserves and surplus** contains both:
- **securities premium**, and
- **undistributed profits**, also called **retained earnings**.

#### 2.2.4 Retained earnings build up over the years

- The company earns profits, pays a modest dividend each year, and keeps most of the profit in the business. Over about 5–10 years, retained earnings reach **₹900 crore**.

**Equity section after the IPO plus retained earnings**

| Item | ₹ crore |
|---|---|
| Equity share capital (1 crore shares × ₹10) | 10 |
| Reserves and surplus: securities premium | 190 |
| Reserves and surplus: retained earnings | 900 |
| **Reserves and surplus, total** | **1,090** |
| **Total equity** | **1,100** |

**Dividends** can be paid from **current-year profit** or from **past profits held in reserves and surplus**. Paying from past profits reduces reserves and surplus.

**Student question: how retained earnings carry forward.** Take a fiscal year such as April 2026 to March 2027.

| Item | ₹ crore |
|---|---|
| Opening retained earnings (last year) | 900 |
| Add: profit for this year | 150 |
| Less: dividend paid | (25) |
| **Closing retained earnings** | **1,025** |

```math
900 + (150 - 25) = 1{,}025 \text{ (₹ crore)}
```

(⚠ The transcript reads "\$500 become \$1,025"; the opening figure is 900.)

| Assets | Liabilities | Equity |
|---|---|---|
| Net assets / cash +125 (profit 150, less cash dividend 25) | No change | Retained earnings +125 |

- Reserves and surplus **accumulates** over the years. Other balance-sheet items do not behave the same way; a building, for example, **depreciates** over time.
- **Uses of accumulated profit:**
  - expand current operations (new land or a new factory)
  - start a new business
  - **acquire** another company
  - fund expansion instead of borrowing

#### 2.2.5 How share prices move (background for the next actions)

- Price is set by **demand and supply**. News, wars, elections and general sentiment shift **demand**.
- In a commodity market (potatoes, wheat), supply keeps changing. For a company's shares, **supply is fixed**: it equals the number of shares issued. Only demand changes.
  - Demand up → price up.
  - Demand down → price down.
- **Market price changes after listing do not affect the company's books.**
  - Only the **original issue price** (₹200 here) enters the balance sheet, through share capital and premium.
  - Example: you buy a share at ₹200 and the price rises to ₹250. The gain is yours as the shareholder. It is not the company's profit and does not appear in its profit and loss account or balance sheet.

#### 2.2.6 Bonus issue (1:1)

- **Definition:** free extra shares given to existing shareholders, paid for out of reserves. A **1:1** bonus means one free share for every share held.
- **Shares after the bonus:** 2 crore × ₹10 = ₹20 crore.
- The extra ₹10 crore of share capital is **transferred from reserves and surplus**. No cash comes in.

**Journal entry**

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Reserves and surplus | 10 | |
| Equity share capital (bonus shares, 1 crore × ₹10) | | 10 |

**Equity section: before and after the bonus**

| Item | Before (₹ crore) | After (₹ crore) |
|---|---|---|
| Number of shares | 1 crore | 2 crore |
| Equity share capital | 10 | 20 |
| Reserves and surplus | 1,090 | 1,080 |
| **Total equity** | **1,100** | **1,100** |

| Assets | Liabilities | Equity |
|---|---|---|
| No change | No change | Share capital +10, reserves and surplus −10; **total unchanged** |

**Market price effect.** Before the bonus the market price is ₹500. Supply of shares doubles overnight while demand is unchanged, so the price theoretically halves:

```math
\text{Theoretical post-bonus price} = \frac{500}{2} = 250 \text{ (₹)}
```

- **Shareholder wealth:** one share at ₹500 becomes two shares at ₹250 each. Wealth is unchanged.
- **Why companies issue bonuses:** the instructor said it is a very common, regular practice and that the reasons would be discussed later.

#### 2.2.7 Share buyback

**Scenario.** A few years after the bonus:
- The market price has risen from ₹250 to **₹400**.
- The company buys back **1 crore shares at ₹400**. This used the current market price; in practice the buyback price is usually set **above** market price so that shareholders want to sell.
- **In India, bought-back shares must be extinguished** (cancelled).

**Cash paid:**

```math
1 \text{ crore} \times 400 = 400 \text{ (₹ crore)}
```

**Accounting.** Of the ₹400 paid per share:
- ₹10 per share (face value) reduces share capital.
- The remaining ₹390 per share reduces reserves and surplus.

There was some confusion in class about whether to deduct 400 or 390 from reserves. The correct treatment is a ₹10 crore reduction in share capital and a ₹390 crore reduction in reserves and surplus. **Total equity falls by the full ₹400 crore.**

**Journal entry**

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Equity share capital (1 crore × ₹10) | 10 | |
| Reserves and surplus (premium paid, 1 crore × ₹390) | 390 | |
| Bank / Cash | | 400 |

**Equity section: before and after the buyback**

The "before" figures assume reserves are unchanged since the bonus, i.e. no profits in between.

| Item | Before (₹ crore) | After (₹ crore) |
|---|---|---|
| Number of shares | 2 crore | 1 crore |
| Equity share capital | 20 | 10 |
| Reserves and surplus | 1,080 | 690 ⚠ inferred |
| **Total equity** | **1,100** | **700** |

```math
\text{Reserves and surplus after buyback} = 1{,}080 - 390 = 690 \text{ (₹ crore)}
```

```math
\text{Total equity after buyback} = 1{,}100 - 400 = 700 \text{ (₹ crore)}
```

⚠ The class verbally reached "1,100 − 400". The ₹690 crore split was reconstructed from that result.

(Practical note, not covered in class: under the Companies Act, 2013, s.69, when shares are bought back out of free reserves, an amount equal to their nominal value, here ₹10 crore, is moved to a **Capital Redemption Reserve**. This is an internal transfer within reserves and does not change total equity.)

| Assets | Liabilities | Equity |
|---|---|---|
| Cash −400 | No change | Share capital −10, reserves and surplus −390 (total −400) |

**Why companies buy back shares** (prompted by a student's question about why a company would shrink its equity):

1. **It returns cash to shareholders.** A buyback is an **alternative to dividends** for distributing profit.
2. **It avoids the stickiness of dividends.** Once a company pays a regular dividend, cutting or stopping it sends a **negative signal** to the market. A buyback is a **one-off event** (perhaps once every 3, 5 or 10 years) and creates no ongoing commitment. Over the last 2–3 decades, companies have paid less in dividends and used buybacks more.
3. **It supports the price.** This point was raised by a student and accepted: fewer shares in supply tends to push the market price up.
4. **It reduces the threat of a takeover.**
   - A rival gains control by quietly buying **51%** of shares on the market.
   - A buyback shrinks the **free float**, which makes this harder.
   - Example: promoters hold 60% and 40% is held by the public in the market (⚠ figures partly garbled). Reducing the shares available in the market makes a hostile takeover harder.

#### 2.2.8 Stock split

- **Definition:** the face value of each share is reduced and the number of shares rises in the same proportion. Example: **₹10 face value split into 10 shares of ₹1**, a 1:10 split.

**Illustrative example**

| Item | Before split | After split |
|---|---|---|
| Face value | ₹10 | ₹1 |
| Number of shares | 1 crore | 10 crore |
| Market price per share | ₹5,000 | ₹500 (theoretical) |
| Market capitalisation | ₹5,000 crore | ₹5,000 crore |

**Market capitalisation:**

```math
\text{Market capitalisation} = \text{Number of shares issued} \times \text{Current market price per share}
```

```math
1 \text{ crore} \times 5{,}000 = 5{,}000 \text{ (₹ crore)} \quad\text{and}\quad 10 \text{ crore} \times 500 = 5{,}000 \text{ (₹ crore)}
```

**Balance-sheet effect** (applied to the class's balance sheet):
- Share capital stays at ₹10 crore: 1 crore × ₹10 becomes 10 crore × ₹1.
- Reserves and surplus is unchanged.
- **No journal entry for any amount is needed.** Only the number of shares and the face value change.

| Assets | Liabilities | Equity |
|---|---|---|
| No change | No change | No change in amounts; more shares at a lower face value |

**Shareholder's position.** One share worth ₹5,000 becomes 10 shares worth ₹500 each, which is still ₹5,000. Each holder's proportion of ownership is unchanged.
- A student asked whether a split makes an acquisition more likely. The answer was **no**, because proportions are unchanged.

**Why companies split their shares**
- Small retail investors may not afford a single high-priced share. Example: an investor with ₹4,000 cannot buy one share at ₹5,000 but can buy shares at ₹500.
- This **unmet demand** is released after the split. As demand rises, the price often settles **above** the theoretical ₹500. Figures such as ₹535, ₹545 or ₹550 were mentioned (⚠ heard as "5354550").

**Why some companies never split their shares**
- **MRF** has a share price of roughly **₹1,30,000** (⚠ heard as "one like 30,000"; MRF trades above ₹1 lakh).
- **Berkshire Hathaway** is another example.
- Management may not want small retail investors. A very high share price can also signal **prestige**. Whether to split is a **management decision**.

**Cosmetic events.** **A bonus issue and a stock split are both "cosmetic events".** They change how the shares look (their number and face value) but have **no real economic effect**: total equity and shareholder wealth are unchanged. The instructor's analogy was that cosmetics change appearance but the person underneath stays the same.

#### 2.2.9 Rights issue (1:1)

- **Definition:** an offer made **only to existing shareholders** to buy new shares in proportion to their holdings, at a **discount to the market price**. A **1:1** right means one new share may be bought for each share held.
- It works like a fresh issue. Instead of going straight to the public, the company **first gives existing shareholders the opportunity**. The new shares must come from the authorised capital limit (30 crore).

**Data**
- Market price: ₹300.
- Rights price: ₹270 ⚠ inferred from the stated premium of ₹260 plus face value of ₹10, which is a 10% discount.
- 1 crore new shares at a face value of ₹10.

```math
\text{Premium per share} = 270 - 10 = 260 \text{ (₹)}
```

**Journal entry**

| Account | Dr (₹ crore) | Cr (₹ crore) |
|---|---|---|
| Bank / Cash | 270 | |
| Equity share capital (1 crore × ₹10) | | 10 |
| Securities premium (in reserves and surplus) (1 crore × ₹260) | | 260 |

**Effect on the equity section** (shares: 1 crore → 2 crore; share capital: ₹10 crore → ₹20 crore)

| Item | Change (₹ crore) |
|---|---|
| Equity share capital | +10, giving 20 |
| Reserves and surplus (securities premium) | +260 |
| **Total equity** | **+270** |

If this is applied to the post-buyback figures (my illustration; not computed in class): reserves and surplus = 690 + 260 = 950, and total equity = 20 + 950 = 970.

| Assets | Liabilities | Equity |
|---|---|---|
| Cash +270 | No change | Share capital +10, premium +260 |

#### 2.2.10 Summary: corporate actions and their effects

| Action | Cash | Share capital | Reserves and surplus | Total equity | Economic substance |
|---|---|---|---|---|---|
| IPO at a premium | ↑ | ↑ (by face value) | ↑ (by premium) | ↑ | Real |
| Retained profit | ↑ (net assets) | — | ↑ | ↑ | Real |
| Dividend | ↓ | — | ↓ | ↓ | Real |
| Bonus issue | — | ↑ | ↓ (same amount) | No change | Cosmetic |
| Buyback | ↓ | ↓ | ↓ | ↓ | Real |
| Stock split | — | No change in amount | — | No change | Cosmetic |
| Rights issue | ↑ | ↑ | ↑ (premium) | ↑ | Real |

---

### 2.3 Introduction to the Cash Flow Statement

The cash flow statement is related to the cash account prepared earlier in the course, which recorded inflows and outflows. It is regulated by **AS 3 / Ind AS 7, "Statement of Cash Flows"** (not named in class).

The statement has **three sections**, which map onto the balance sheet:

| Section | Balance-sheet area | Inflow examples | Outflow examples |
|---|---|---|---|
| **Cash flow from operations (CFO)** | Day-to-day business; current assets and liabilities | Cash from sales | Purchase of materials, transport, utilities, advertising, salaries, wages, rent, taxes |
| **Cash flow from investing (CFI)** | Fixed assets: land, buildings, plant, machinery, furniture; investments of surplus cash (mutual funds, government securities) | Sale of an old machine; sale of surplus land | Purchase of land or machinery; construction of a building; purchase of furniture |
| **Cash flow from financing (CFF)** | Equity share capital; loans | Issue of equity shares; taking a loan from a bank | Share buyback; payment of dividends; repayment of loans |

**Points clarified in class**
- **Tax payments belong in CFO**, because tax arises from operations.
- **Rent paid is operating.**
- **A bonus issue is NOT a cash flow.** It is cosmetic and involves no cash. A student suggested it as a financing outflow, and the instructor corrected this.
- A student mentioned "interest on loan" under financing, but this was not discussed. Under Ind AS 7, interest paid by non-financial companies is usually classified as financing.

#### 2.3.1 CFO by the indirect method: the four adjustments

The indirect method **reconciles net profit with cash** by starting from net profit and making four adjustments. The instructor asked students to **write down these four points now**. The reasons for each will be explained next class.

1. **Add** non-cash expenses (for example, depreciation).
2. **Add** loss on sale of an asset, **or deduct** gain on sale of an asset.
3. **Add** a decrease in current assets, **or deduct** an increase in current assets.
4. **Add** an increase in current liabilities, **or deduct** a decrease in current liabilities.

Points 3 and 4 are mirror images of each other.

```math
\text{CFO} = \text{Net profit} + \text{Non-cash expenses} + \text{Loss on sale of assets} - \text{Gain on sale of assets} - \Delta\text{Current assets} + \Delta\text{Current liabilities}
```

Here $`\Delta`$ means the closing balance minus the opening balance. An increase in current assets is deducted; an increase in current liabilities is added.

---

## 3. Exam and assignment pointers

No explicit exam or assignment announcement was made in this session. The following were emphasised and are likely to be tested:

- **Calculating FIFO, LIFO and weighted-average closing stock**, and explaining the chain **closing stock → COGS → profit → tax**, especially in an inflationary economy.
- **The LIFO prohibition in India** (AS 2 / Ind AS 2), compared with the USA where LIFO is allowed, and the tax reasoning behind it.
- **The four profit-manipulation policy areas:** depreciation, revenue recognition, provision for bad and doubtful debts, and inventory valuation.
- **Writing up the equity section after each corporate action:** IPO at a premium, bonus, buyback, split and rights issue. In particular:
  - how a buyback splits between share capital and reserves (₹10 and ₹390 per share);
  - why total equity does not change under a bonus issue or stock split ("cosmetic events").
- **Reasons for buybacks:** dividend stickiness, signalling, and the anti-takeover effect.
- **Reasons for and against stock splits** (affordability for retail investors; MRF and Berkshire Hathaway as counter-examples).
- **Classifying cash flows** into CFO, CFI and CFF.
- **The four indirect-method adjustments:** memorise them now.

**Next class:**
- why each of the four CFO adjustments works;
- the format of the cash flow statement;
- **numerical problems on preparing a cash flow statement.**

<!-- nav -->
← [Session 12-13 (2026-12-22)](DSM-204-12-13_2026-12-22_Pradip-Banerjee.md) · [All lectures](./) · (latest lecture) →
<!-- /nav -->
