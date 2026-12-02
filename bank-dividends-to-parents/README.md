# The Banks Paying Their Parents Are Nearly Out of Room: data notes

Article: ["The Banks Paying Their Parents Are Nearly Out of Room"](https://thesounding.substack.com/p/the-banks-paying-their-parents-are), The Sounding, December 1, 2026.

"My arithmetic" marks anything I computed. All dollar figures are in billions unless stated; the underlying files report thousands of dollars.

Independently fact-checked on November 19, 2026. The check reproduced the room arithmetic to the cent with separate code and confirmed the 1959 law, the regulations and the 5.64(c)(2) offset reading. Every table from "The nine, quarter by quarter" to "26Q3 and securities" was reproduced from a separate re-pull (FFIEC and FDIC agree to the dollar on all 45 overlapping bank-quarters). Re-checked on November 27, 2026 against fresh FDIC, FFIEC, SEC, Federal Reserve and Federal Register pulls: no figure in the article changed. See "Checks before publication" at the bottom.

Not in the article, but kept here for the record: the 26Q3 bond sell-off and held-to-maturity losses, Vice Chair Bowman's dealer figures, the rest-of-industry comparison, the "lowest since 2009" leverage ratio, Citibank's nine-month dividend comparison, the Goldman 10-Q quotation, the $13 billion holding-company estimate, and the three-quarter runs of 2009 and 2019-20.

## Sources at a glance

| Source | Series | Frequency | Range used |
|---|---|---|---|
| Federal Financial Institutions Examination Council (FFIEC), Central Data Repository, "Call Reports -- Single Period" bulk files | Schedules RI-A, RC, RC-B and RC-R Part I for every filer | Quarterly | June 30, 2025 to September 30, 2026 (six files; the September 30, 2026 file is stamped "as of 2026-11-14") |
| FDIC BankFind Suite API, `api.fdic.gov/banks/financials` | Institution-level financials for nine FDIC certificates | Quarterly | March 31, 1984 to June 30, 2026 (index built November 16, 2026); September 30, 2026 and the 2021-2025 year-end inputs re-read on November 27, 2026 from the index built November 19, 2026 |
| OCC, Federal Reserve and FDIC, final rule, "Modifications to the Enhanced Supplementary Leverage Ratio Standards ...", 90 FR 55248 | Preamble and economic analysis | One-off | Published December 1, 2025; adopted November 25, 2025 |
| Federal Reserve H.15 via FRED | 10-year Treasury constant-maturity yield | Daily | June 30, 2026 and September 30, 2026 |
| Federal Reserve | FOMC statement, September 16, 2026; governors' statements, November 25, 2025; Vice Chair Bowman's speech, October 1, 2026 | One-off | As dated |
| FDIC Quarterly Banking Profile | Text on capital ratios and unrealized losses | Quarterly | 26Q1 and 26Q2 editions |
| SEC EDGAR | Goldman Sachs 10-Q (September 2026) and 10-K (2025); Bank of America 10-Q (September 30, 2026) and 10-K (2025); Citigroup 10-Q (September 30, 2026) and 10-K (2025); JPMorgan Chase 10-Q (September 30, 2026) and 10-K (2025); Morgan Stanley 10-Q (March 31, 2026) | Quarterly / annual | As dated |
| SEC EDGAR | Dividend-capacity statements in 10-K filings: Bank of America (fiscal 2022 to 2025), Wells Fargo (2023 to 2025), BNY (2024 and 2025), JPMorgan Chase (2025), Goldman Sachs (2021) | Annual | As dated |
| SEC EDGAR XBRL "companyfacts" API, `data.sec.gov/api/xbrl/companyfacts/` | Holding-company cash-flow and income items for the eight parents | Year to date, from 10-Q and 10-K | Fiscal 2024, fiscal 2025, and the nine months to September 30 of 2024, 2025 and 2026 |
| Electronic Code of Federal Regulations (eCFR), version of November 1, 2026 | 12 CFR 5.64 (OCC), 12 CFR 208.5 (Federal Reserve), 12 CFR 5.46 and 5.63 | One-off | As dated |
| Federal Reserve H.2 release, "Actions of the Board, its Staff, and the Federal Reserve Banks; Applications and Reports Received" | Full text of each weekly PDF | Weekly | All 97 releases for the weeks ending January 4, 2025 to November 7, 2026; every release of 2009 and 2021; one release every four weeks from 1996 to 2024 (fact-check pass) |

All files were pulled on November 19, 2026, and re-checked on November 27 (see "Checks before publication").

- FFIEC bulk files: https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx
- FDIC API: https://api.fdic.gov/banks/financials ; field dictionary https://api.fdic.gov/banks/docs/risview_properties.yaml
- Final rule: https://www.occ.gov/news-issuances/federal-register/2025/90fr55248.pdf
- Yields: https://fred.stlouisfed.org/series/DGS10
- Dividend rules: https://www.ecfr.gov/current/title-12/section-5.64 and https://www.ecfr.gov/current/title-12/section-208.5 ; statute, 12 U.S.C. 60: https://www.govinfo.gov/link/uscode/12/60?type=usc&year=mostrecent&link-type=html
- SEC XBRL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000070858.json (Bank of America; the other parents by CIK: JPMorgan Chase 19617, Citigroup 831001, Wells Fargo 72971, Goldman Sachs 886982, Morgan Stanley 895421, BNY 1390777, State Street 93751)
- H.2: https://www.federalreserve.gov/releases/h2/ (weekly PDFs at `/releases/h2/YYYYMMDD/h2.pdf`)

## Entity scope: bank charters, not holding companies

Every figure in the article is at the level of the insured bank (one FDIC certificate, one call report), not the consolidated holding company, with two labeled exceptions: Bank of America Corp.'s payout to shareholders ($35.5 billion, about 110% of its net income) and all eight parents' buybacks and net income (each up about 18%). Those are holding-company figures from SEC filings; see "Parent-company payouts". No SEC numerator is divided by a call-report denominator anywhere. Otherwise SEC filings are used only for quotations and for the banks' own statements about themselves.

The nine banks:

| Bank | FDIC cert | RSSD ID | Total assets, Sep 30, 2026 ($bn) | Parent |
|---|---|---|---|---|
| JPMorgan Chase Bank, N.A. | 628 | 852218 | 4,174.6 | JPMorgan Chase & Co. |
| Bank of America, N.A. | 3510 | 480228 | 2,657.4 | Bank of America Corp. |
| Citibank, N.A. | 7213 | 476810 | 2,018.9 | Citigroup Inc. |
| Wells Fargo Bank, N.A. | 3511 | 451965 | 1,914.7 | Wells Fargo & Co. |
| Goldman Sachs Bank USA | 33124 | 2182786 | 789.7 | Goldman Sachs Group Inc. |
| Morgan Stanley Bank, N.A. | 32992 | 1456501 | 430.1 | Morgan Stanley |
| State Street Bank and Trust Company | 14 | 35301 | 397.4 | State Street Corp. |
| The Bank of New York Mellon | 639 | 541101 | 392.9 | Bank of New York Mellon Corp. |
| Morgan Stanley Private Bank, N.A. | 34221 | 2489805 | 258.6 | Morgan Stanley |

Why these nine. The final rule's economic analysis covers "major covered depository institutions": each GSIB's largest depository institution subsidiary, plus any other with total assets above $50 billion at the end of any quarter in 2024. The rule refers to "eight out of the nine major covered depository institutions" but does not name them. The list above is my identification from that definition (one GSIB, Morgan Stanley, has two). Checked: the next-largest GSIB insured subsidiaries in 2024 were BNY Mellon, National Association ($30.9 billion), Bank of America California ($16.2 billion) and Wells Fargo National Bank West ($13.4 billion), all below the $50 billion test, so the definition yields exactly these nine.

Excluded: the GSIBs' smaller insured subsidiaries (for example BNY Mellon, National Association, FDIC cert 7946; Bank of America California, National Association, cert 25178; and Wells Fargo National Bank West, cert 27389; this list is not exhaustive). The rule says such subsidiaries held 0.7% of the holding companies' consolidated assets. In these notes they are counted in "the rest of the industry"; the comparison is not in the article.

"The rest of the industry" is every other call-report filer: 4,258 institutions at September 30, 2026 (4,267 filers less the nine).

## Field definitions

### FDIC BankFind fields (verbatim titles from FDIC's dictionary)

| Field | FDIC title | Use |
|---|---|---|
| `CERT` | FDIC Certificate # | Entity key |
| `REPDTE` | Report Date | Quarter |
| `NAME` | INSTITUTION NAME | Label |
| `ASSET` | Total assets | Context only |
| `NETINC` | Net income | Year to date |
| `NETINCQ` | Net income - quarterly | Quarterly flow |
| `EQCDIV` | CASH DIVIDENDS ON COMM & PREF | Year to date |
| `EQCDIVQ` | CASH DIVIDENDS ON COMM & PREF QUARTERLY | Quarterly flow |
| `RBCT1J` | TIER 1 RBC ADJUSTED LLR - PCA | Tier 1 capital, dollars |
| `RBC1AAJ` | LEVERAGE RATIO-PCA | Tier 1 leverage ratio, percent |

Not used: `IDT1CER` (CET1, zero before 2015), `EQ`, any deposit field, any nonaccrual field.

Validation: the raw nine-bank pull (1,356 records) was run through `validate.py --live --repdte 20260630`: 0 errors, 0 warnings; 4,313 institutions in the June 30, 2026 index `risview_20261116221646`.

### FFIEC call report items (MDRM code, caption as printed in the bulk file)

| Item | Bulk-file caption | Schedule | Use |
|---|---|---|---|
| RIAD4340 | NET INCOME | RI-A | Year to date |
| RIAD4460 | LESS CASH DIV DECLRD-COMMON STOCK | RI-A | Year to date |
| RIAD4470 | LESS CASH DIV DECLRD-PREFERRED STOCK | RI-A | Year to date |
| RIAD4415 | OTH TRANS WITH STCK HLDRS INCL PRNT | RI-A | Capital moved in from parents |
| RIAD4356 | CHANGES IN TOTAL EQUITY CAP.-MERGERS | RI-A | Morgan Stanley reorganization |
| RIADB511 | OTHER COMPREHENSIVE INCOME | RI-A | 26Q3 context |
| RCFD2170 / RCON2170 | TOTAL ASSETS | RC | Asset shares |
| RCFA8274 / RCOA8274 | TIER 1 CPTL ALLWBL UNDR RISK-BASED | RC-R Part I | Tier 1 capital |
| RCFA7204 / RCOA7204 | TIER 1 LEVERAGE CAPITAL RATIO | RC-R Part I | As reported |
| RCFAA224 / RCOAA224 | AVG TOT ASSET NET DEDUCTIONS | RC-R Part I | Leverage ratio denominator |
| RCFAH015 / RCOAH015 | TOTAL LEVERAGE EXPOSURE | RC-R Part I | SLR denominator |
| RCFAH036 / RCOAH036 | ADVANCED APPROACHES ONLY: SUPPLEMENT (supplementary leverage ratio) | RC-R Part I | As reported |
| RCFALE89 / RCOALE89 | LEVERAGE BUFFER STANDARD | RC-R Part I | New item from June 30, 2026 |
| RCFAP793 / RCOAP793 | CAP RATIO COM EQTY TIER1 CAP RATIO | RC-R Part I | CET1 ratio, column A |
| RCFAA223 / RCOAA223 | RISK-WEIGHTED ASSETS | RC-R Part I | Growth check |
| RCOAP838 | AOCI OPT-OUT ELECTION | RC-R Part I | 0 for all nine |
| RCFD1754 / RCON1754 | HELD-TO-MATURITY SECURITIES | RC-B | Amortized cost |
| RCFD1771 / RCON1771 | TOTL SECS-HELD-TO-MATRTY-FAIR VALUE | RC-B | Fair value |
| RCFD1772 / RCON1772 | TOTL SECS-AVL-FOR-SALE-AMRTZ COST | RC-B | Amortized cost |
| RCFD1773 / RCON1773 | AVAILABLE-FOR-SALE SECURITIES | RC-B | Fair value |

Consolidated (RCFD/RCFA) values are used where reported, domestic-only (RCON/RCOA) otherwise.

Cross-check: for the four quarters where both sources exist (25Q3 to 26Q2), FFIEC and FDIC agree to the dollar on net income, dividends and tier 1 capital for all nine banks.

## Formulas (all my arithmetic)

- Dividends declared = RIAD4460 + RIAD4470 (FFIEC) or `EQCDIV` (FDIC). Preferred dividends are 0.1 of the 170.3 total. These are dividends declared, the call report's basis; "paid out" in the article is shorthand for declared.
- Quarterly flows = the year-to-date figure less the prior quarter's, or the year-to-date figure itself in the first quarter. For 25Q3-26Q2 this equals FDIC's own quarterly fields (`NETINCQ`, `EQCDIVQ`) exactly for all nine. The history before 25Q3 uses FDIC's quarterly fields as published; in years with mid-year mergers they can differ from year-to-date differences.
- Payout = dividends declared / net income, same entities, same period.
- Combined SLR = sum of tier 1 capital / sum of total leverage exposure across the nine. This is not a regulatory ratio; each bank's reported ratio is in the table below.
- Combined tier 1 leverage ratio = sum of tier 1 capital / sum of average assets for the leverage ratio. Before 26Q3 the denominator is backed out of FDIC's fields as `RBCT1J / (RBC1AAJ / 100)`; for 26Q3 it is RCFAA224 directly. The two methods agree for 25Q3-26Q2.
- Unrealized loss = amortized cost less fair value, held-to-maturity and available-for-sale separately.
- Runs: consecutive quarters in which the group's combined dividends exceeded its combined net income.
- Retained income for a calendar year = net income less dividends declared, both year to date at December 31 (FDIC `NETINC` less `EQCDIV`; for 2026, FFIEC RIAD4340 less RIAD4460 and RIAD4470, year to date at September 30). This is a flow, bank charter basis.
- "Room" (the article's word) = what a bank may declare beyond its current-year net income without approval = retained income of the two preceding calendar years, after the offset rule described under "The dividend limit".

## The nine, quarter by quarter (FFIEC call reports)

| Quarter | Net income | Dividends declared | Payout | Tier 1 capital | Total leverage exposure | Combined SLR | Combined tier 1 leverage ratio |
|---|---|---|---|---|---|---|---|
| 25Q2 | n/a | n/a | n/a | 938.27 | 13,784.9 | 6.807% | 8.183% |
| 25Q3 | 36.774 | 30.402 | 82.7% | 949.81 | 14,077.0 | 6.747% | 8.134% |
| 25Q4 | 35.076 | 40.793 | 116.3% | 947.73 | 14,270.5 | 6.641% | 8.026% |
| 26Q1 | 38.522 | 43.732 | 113.5% | 954.60 | 14,924.1 | 6.396% | 7.789% |
| 26Q2 | 43.970 | 46.497 | 105.7% | 953.07 | 15,395.4 | 6.191% | 7.554% |
| 26Q3 | 39.016 | 39.299 | 100.7% | 933.29 | 15,629.4 | 5.971% | 7.321% |

- Four quarters 25Q4-26Q3: net income 156.58, dividends 170.32, payout 108.8%, excess 13.74.
- Calendar 2026 through September: dividends 129.53, net income 121.51.
- 26Q3 margin: dividends exceeded net income by 0.283.
- Tier 1 capital, 25Q3 to 26Q3: down 16.52 (1.7%); down 19.78 in 26Q3 alone. Total leverage exposure up 1,552.4 (11.0%). Risk-weighted assets up 9.1%, total assets up 9.1%.
- Tier 1 capital at December 31, 2025 (not in the article): 947.727.
- Old-rule arithmetic: 6% of the nine's September 30, 2026 exposure is 937.8, against 933.3 of tier 1 capital.

By bank, four quarters 25Q4-26Q3:

| Bank | Net income | Dividends declared | Payout |
|---|---|---|---|
| JPMorgan Chase Bank, N.A. | 55.90 | 42.00 | 75% |
| Bank of America, N.A. | 29.51 | 39.55 | 134% |
| Wells Fargo Bank, N.A. | 25.96 | 29.10 | 112% |
| Citibank, N.A. | 18.96 | 25.51 | 135% |
| Goldman Sachs Bank USA | 8.51 | 17.50 | 206% |
| The Bank of New York Mellon | 5.69 | 5.95 | 105% |
| Morgan Stanley Bank, N.A. | 5.46 | 4.15 | 76% |
| State Street Bank and Trust Company | 3.69 | 3.35 | 91% |
| Morgan Stanley Private Bank, N.A. | 2.89 | 3.20 | 111% |
| Nine combined | 156.58 | 170.32 | 108.8% |

Six of nine above 100%. Excluding JPMorgan's bank, the other eight paid out 127.5%.

Capital by bank (ratios as reported on the call report):

| Bank | SLR, Sep 30, 2025 | SLR, Sep 30, 2026 | Leverage buffer standard | Tier 1 capital 25Q3 | Tier 1 capital 26Q3 | Tier 1 leverage ratio 26Q3 | CET1 ratio 26Q3 |
|---|---|---|---|---|---|---|---|
| Goldman Sachs Bank USA | 7.34% | 5.09% | 0.75% | 64.25 | 54.54 | 6.93% | 11.98% |
| Bank of America, N.A. | 6.33% | 5.83% | 0.75% | 196.60 | 183.95 | 7.08% | 11.73% |
| JPMorgan Chase Bank, N.A. | 6.47% | 5.89% | 1.00% | 291.29 | 296.41 | 7.24% | 14.19% |
| Citibank, N.A. | 6.89% | 5.99% (5.9876%) | 1.00% | 160.88 | 153.68 | 7.65% | 14.52% |
| Wells Fargo Bank, N.A. | 7.13% | 6.23% | 0.50% | 150.61 | 143.44 | 7.65% | 11.66% |
| Morgan Stanley Private Bank, N.A. | 7.37% | 6.48% | 0.00% as filed | 17.61 | 17.24 | 6.66% | 26.18% |
| State Street Bank and Trust Company | 7.08% | 6.79% | 0.50% | 20.35 | 20.32 | 5.82% | 14.74% |
| The Bank of New York Mellon | 7.67% | 6.81% | 0.50% | 22.27 | 21.59 | 6.00% | 14.19% |
| Morgan Stanley Bank, N.A. | 7.77% | 6.82% | 0.50% | 25.95 | 42.12 | 10.15% | 17.94% |

- The four below 6% hold 9,640.6 of 26,677.3 in total assets of all call-report filers (FDIC-insured banks and savings institutions): 36.1%. Adding US branches and agencies of foreign banks (3,493.8 at June 30, 2026, Federal Reserve "Assets and Liabilities of U.S. Branches and Agencies of Foreign Banks", https://www.federalreserve.gov/data/assetliab/assetsliab20260630.htm) gives 32.0%, which is why the capital chart says "of all FDIC-insured bank assets". The share is not in the article's text.
- The banks' own filings agree: Bank of America's 10-Q gives BANA's SLR as 5.8% against a 3.75% requirement; Citigroup's gives Citibank's as 5.99% against 4.0%; Goldman's gives its bank's requirement as 3.75%; JPMorgan's gives its bank's requirement as 4.0%. The same filings state the prior requirement for the bank subsidiary as 6.0%.
- "3.5% to 4%" in the article is the 3% minimum plus buffers of 0.5 to 1.0 point. Morgan Stanley Private Bank's 0.00% is as filed for September 30 (0.50% in June); I have not established why.
- Lowest CET1 ratio among the nine: Wells Fargo Bank, 11.66%, against a 7.0% requirement including the 2.5-point conservation buffer.

Morgan Stanley. Morgan Stanley's 10-Q for March 31, 2026: "on February 14, 2026, the Fixed Income business of Morgan Stanley Capital Services LLC ('MSCS') was merged into MSBNA, and on March 14, 2026, Morgan Stanley Europe SE ('MSESE'), together with its subsidiary Morgan Stanley Bank AG ... was acquired by MSBNA". The bank's 26Q1 call report shows 10.41 of equity from "changes ... mergers" and 4.70 of "other transactions with stockholders (including parent)": 15.11 in all. Excluding Morgan Stanley Bank, N.A., tier 1 capital at the other eight fell from 923.86 to 891.17, down 32.69 (3.5%), and their exposure rose 9.2%.

Capital moved in from parents ("other transactions with stockholders"), all nine, 25Q4-26Q3: 7.21, of which Morgan Stanley Bank 4.71. Net of that, the group still paid out more than it earned.

## The rest of the industry (FFIEC call reports)

| Quarter | Filers | Net income | Dividends | Payout | Combined tier 1 leverage ratio |
|---|---|---|---|---|---|
| 25Q3 | 4,426 | 43.12 | 30.92 | 71.7% | 10.48% |
| 25Q4 | 4,385 | 43.34 | 37.62 | 86.8% | 10.44% |
| 26Q1 | 4,327 | 42.44 | 30.87 | 72.7% | 10.49% |
| 26Q2 | 4,288 | 46.98 | 32.25 | 68.6% | 10.40% |
| 26Q3 | 4,258 | 46.51 | 35.71 | 76.8% | 10.44% |

Four quarters 25Q4-26Q3: payout 76.1%. Quarterly flows here are approximate: a bank absent from the prior quarter's file contributes nothing to that quarter's flow. These combined ratios are my arithmetic and are not FDIC's published leverage ratio (8.98% for the whole industry at 26Q2).

## History of the nine (FDIC BankFind, 1984 to 26Q2, plus FFIEC for 26Q3)

- Charters present: six from March 1984; Morgan Stanley Bank from 1990, Morgan Stanley Private Bank from 1996, Goldman Sachs Bank USA from December 2008. All nine from 08Q4. Before a merger, a charter's history is the surviving charter's only.
- Runs of quarters with combined dividends above combined net income: two in 1989, three in 09Q2-09Q4 (net income was negative or tiny), three in 19Q3-20Q1, four in 25Q4-26Q3. On these nine charters, no run longer than three before 2026.
- Basis matters before 2010. The nine charters held only part of today's banks for most of the period: 19% (1984), 48% (2000) and 80% (2008) of the assets of all charters later merged into them. A pro-forma test that adds the 3,444 charters absorbed into the nine by unassisted merger since 1984 (FDIC structure history, change codes 221-224 and 810, each with its pre-merger history) finds longer runs: 88Q4-89Q4 (five quarters), 90Q2-91Q4 (seven) and 08Q4-09Q4 (five). That test includes banks that belonged to other groups at the time and some bridge banks of failed institutions, so it is a robustness check, not a replacement series. From 10Q1 on, both bases agree: the longest run before 2026 was three. The article therefore says "their longest such run since 2009".
- 19Q3-20Q1 payouts: 104.4%, 101.8%, 143.6%.
- Single quarters above 100% from 10Q1 to 25Q3: ten of 63 (10Q4, 11Q2, 12Q4, 17Q4, 18Q4, 19Q3, 19Q4, 20Q1, 21Q3, 23Q4), six of them fourth quarters.
- Calendar-year payout (year-end year-to-date figures): 2023 106.9% (net income 126.5, dividends 135.2; JPMorgan Chase Bank declared 35.0 in 23Q4 against 8.6 of net income that quarter, and without that 35.0 the year is 79%, my arithmetic; the call report cannot show whether the 35.0 was one declaration or several, so the article says "one outsized quarter of dividends"); 2024 67.8% (the article's "in 2024 the nine paid out 68%"); 2025 85.5%. Earlier years above 100%: 2002 (111%) and 2009 (132%). The article's "used only about a quarter of its room": JPMorgan Chase Bank retained 38.05 in 2021 and 18.84 in 2022, so 56.89 of room at January 1, 2023, and declared 13.50 more than it earned in 2023, 24% of that room (FDIC BankFind year-end figures; see "The dividend limit").
- (Not in the article; kept for the record.) Combined tier 1 leverage ratio: 7.199% (09Q3), 7.327% (09Q4), 7.689% (10Q1); 8.134% (25Q3), 7.554% (26Q2), 7.321% (26Q3). "Lowest since 2009" means lower than every quarter from 10Q1 on. It is 0.006 point below 09Q4. It also holds on the pro-forma basis above (09Q1: 7.313%).
- Citibank dividends: 5.55 (2024), 12.87 (2025), 20.17 (January-September 2026). Citigroup's 10-K gives 5.5 and 12.7 as dividends received "indirectly from Citibank" in 2024 and 2025.
- Goldman Sachs Bank USA dividends: 0 (2024), 7.5 (2025: 2.5 in each of 25Q2-25Q4), 3.0 (26Q1), 6.0 (26Q2), 6.0 (26Q3). Net income 2.37 (26Q2), 2.05 (26Q3), 6.38 (January-September 2026).

## 26Q3 and securities (not in the article; kept for the record)

- FOMC, September 16, 2026: target range raised by 1/4 point to 3-3/4 to 4 percent.
- 10-year Treasury yield (H.15): 4.44% on June 30, 2026; 5.29% on September 30, 2026.
- All nine report 0 for the AOCI opt-out election, so unrealized gains and losses on available-for-sale securities flow into their regulatory capital.
- Held-to-maturity unrealized losses at the nine: 156.94 (June 30) to 206.79 (September 30), up 31.8%. Bank of America, N.A.: 82.09 to 103.91, against tier 1 capital of 183.95.
- All filers: held-to-maturity unrealized losses 216.87 to 295.55; available-for-sale 109.81 to 190.48; total 326.68 to 486.03. The nine hold 70.0% of the held-to-maturity losses. FDIC's Quarterly Banking Profile printed 326.7 for 26Q2, which my sum reproduces. The 26Q3 total is not in the article.

Held-to-maturity by bank:

| Bank | Unrealized loss, June 30, 2026 | Unrealized loss, September 30, 2026 |
|---|---|---|
| Bank of America, N.A. | 82.09 | 103.91 |
| Wells Fargo Bank, N.A. | 32.50 | 43.32 |
| JPMorgan Chase Bank, N.A. | 18.20 | 25.87 |
| Citibank, N.A. | 10.20 | 13.98 |
| State Street Bank and Trust Company | 4.19 | 5.42 |
| Morgan Stanley Private Bank, N.A. | 4.18 | 5.09 |
| The Bank of New York Mellon | 2.94 | 4.17 |
| Morgan Stanley Bank, N.A. | 2.64 | 3.44 |
| Goldman Sachs Bank USA | 0.01 | 1.58 |
| Nine combined | 156.94 | 206.79 |

## The dividend limit (my arithmetic unless quoted; independently fact-checked November 19, 2026, with the room arithmetic reproduced by separate code)

### The rules (VERIFIED against eCFR, version of November 1, 2026, pulled November 19, 2026)

- National banks, 12 CFR 5.64(c)(1), implementing 12 U.S.C. 60: "unless approved by the OCC ... a national bank may not declare a dividend if the total amount of all dividends (common and preferred), including the proposed dividend, declared by the national bank in any current year exceeds the total of the national bank's net income for the current year to date, combined with its retained net income of current year minus one and current year minus two, less the sum of any transfers required by the OCC and any transfers required to be made to a fund for the retirement of any preferred stock."
- Offset rule, 12 CFR 5.64(c)(2): if a bank declared more than it earned in one of the two preceding years, "the excess does not reduce retained net income for the three-year period ... provided that the amount of excess dividends can be offset by retained net income in current year minus three or current year minus four." An excess in the preceding year is offset by the third year back, then the second; an excess two years back is offset by the fourth year back, then the third. Any amount not offset reduces the room.
- Where the request goes, 12 CFR 5.64(c)(3): "A national bank must submit a request for prior approval of a dividend under 12 U.S.C. 60 to the appropriate OCC supervisory office."
- State member banks, 12 CFR 208.5(c)(1): "A member bank may not declare or pay a dividend if the total of all dividends declared during the calendar year, including the proposed dividend, exceeds the sum of the bank's net income (as reportable in its Reports of Condition and Income) during the current calendar year and the retained net income of the prior two calendar years, unless the dividend has been approved by the Board." Footnote 3 gives the same offset: "the bank may attribute the excess to the prior two years, attributing the excess first to the earlier year and then to the immediately preceding year"; beyond that, "prior Board approval of the dividend is required and a negative amount would be carried forward", and "the Board could consider any request for different treatment of such negative amount, including advance waivers for future periods."
- Other routes need approval too: 12 CFR 5.46(h), "A national bank must submit an application and obtain prior approval ... for any reduction of its permanent capital"; 12 CFR 208.5(d)(2), a member bank "may not permit any portion of its permanent capital to be withdrawn unless the withdrawal has been approved by the Board."
- Who regulates which: Bank of America, N.A., Citibank, N.A., Wells Fargo Bank, N.A., JPMorgan Chase Bank, N.A. and the two Morgan Stanley banks are national banks (OCC). Goldman Sachs Bank USA, The Bank of New York Mellon and State Street Bank and Trust Company are state-chartered members of the Federal Reserve System (Federal Reserve, plus their state regulators under state law).
- The article's "a test Congress wrote into the National Bank Act in 1959" (VERIFIED against the U.S. Code, 2024 edition, https://www.govinfo.gov/link/uscode/12/60?type=usc&year=mostrecent&link-type=html, pulled November 19, 2026): 12 U.S.C. 60(b), "A national bank may not declare and pay dividends in any year in excess of an amount equal to the sum of the total of the net income of the bank for that year and the retained net income of the bank for the preceding 2 years, minus the sum of any transfers required by the Comptroller of the Currency and any transfers required to be made to a fund for the retirement of any preferred stock, unless the Comptroller of the Currency approves the declaration and payment of dividends in excess of such amount." The section derives from the National Bank Act of June 3, 1864; the amendment note says Pub. L. 86-230 (September 8, 1959) "added subsecs. (b) and (c)", and the section was restated in 1994 and 2006. The thesis paragraph's "much older" compares 1959 with the 2025 rule.

### Method

For each bank: retained income by calendar year (FDIC BankFind `NETINC` less `EQCDIV` at December 31, pulled live November 19, 2026 from index `risview_20261116221646`, identical to the earlier verified pull on all 45 bank-years). An excess in year Y is offset first against what is left of year Y-2's retained income, then year Y-1's; any remainder stays negative in year Y. Room at January 1 of year T = what is left of years T-1 and T-2. For 2026 the year-to-date figures are FFIEC call reports at September 30, 2026.

Inputs, net income / dividends declared, calendar years ($bn, FDIC BankFind):

| Bank | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| JPMorgan Chase Bank | 38.05 / 0.00 | 34.34 / 15.50 | 47.50 / 61.00 | 52.50 / 37.00 | 49.64 / 35.00 |
| Bank of America, N.A. | 26.31 / 15.59 | 27.41 / 22.00 | 28.78 / 22.18 | 27.20 / 20.80 | 30.38 / 33.60 |
| Citibank | 18.36 / 6.22 | 15.39 / 8.50 | 11.17 / 16.31 | 13.31 / 5.55 | 15.18 / 12.87 |
| Wells Fargo Bank | 17.58 / 15.00 | 16.05 / 14.40 | 21.99 / 22.30 | 22.63 / 18.60 | 24.64 / 22.40 |
| Goldman Sachs Bank USA | 3.35 / 16.90 | 3.28 / 0.00 | 5.47 / 0.00 | 7.71 / 0.00 | 8.74 / 7.50 |
| Morgan Stanley Bank | 2.54 / 0.00 | 3.62 / 0.00 | 4.52 / 3.23 | 4.71 / 4.55 | 4.50 / 1.70 |
| State Street Bank and Trust | 2.66 / 0.00 | 2.77 / 1.50 | 2.09 / 4.55 | 2.77 / 1.25 | 3.02 / 2.60 |
| The Bank of New York Mellon | 2.24 / 2.25 | 2.13 / 0.60 | 2.78 / 3.12 | 3.49 / 3.66 | 4.83 / 4.88 |
| Morgan Stanley Private Bank | 1.53 / 0.00 | 2.73 / 2.88 | 2.19 / 2.54 | 2.06 / 1.02 | 2.58 / 2.19 |

Results ($bn; "2026 to date" is January to September 2026, FFIEC call reports):

| Bank | Retained 2023 | Retained 2024 | Retained 2025 | Room, Jan 1, 2026 | Net income, 2026 to date | Dividends, 2026 to date | Retained, 2026 to date | Room left, Sep 30, 2026 | Room, Jan 1, 2027, if Q4 dividends equal Q4 income | Room, Jan 1, 2027, if all 2026 room is used |
|---|---|---|---|---|---|---|---|---|---|---|
| JPMorgan Chase Bank | -13.50 | 15.50 | 14.64 | 30.15 | 44.48 | 33.00 | 11.48 | 41.63 | 26.13 | 0.00 |
| Bank of America, N.A. | 6.60 | 6.40 | -3.22 | 6.40 | 21.67 | 26.55 | -4.88 | 1.52 | 0.00 | 0.00 |
| Citibank | -5.14 | 7.77 | 2.31 | 10.07 | 15.47 | 20.17 | -4.70 | 5.37 | 2.31 | 0.00 |
| Wells Fargo Bank | -0.31 | 4.03 | 2.24 | 6.27 | 19.73 | 23.00 | -3.27 | 3.00 | 2.24 | 0.00 |
| Goldman Sachs Bank USA | 5.47 | 7.71 | 1.24 | 8.94 | 6.38 | 15.00 | -8.62 | 0.33 | 0.33 | 0.00 |
| Morgan Stanley Bank | 1.29 | 0.16 | 2.80 | 2.96 | 4.33 | 2.45 | 1.89 | 4.84 | 4.68 | 0.00 |
| State Street Bank and Trust | -2.46 | 1.52 | 0.42 | 1.95 | 2.95 | 2.50 | 0.45 | 2.40 | 0.87 | 0.00 |
| The Bank of New York Mellon | -0.34 | -0.17 | -0.05 | 0.00 | 4.34 | 4.75 | -0.41 | -0.46 | -0.46 | -0.46 |
| Morgan Stanley Private Bank | -0.36 | 1.03 | 0.40 | 1.43 | 2.15 | 2.10 | 0.05 | 1.48 | 0.44 | 0.00 |

- All nine, room at January 1, 2026: 68.17, of which JPMorgan Chase Bank 30.15 (the article cites JPMorgan's own "$30.1 billion"). JPMorgan's bank kept 13.90 of its 55.90 of net income over the four quarters 25Q4-26Q3, 25% (the article's "kept a quarter of its earnings"), and 11.48 in 2026 to date, so its room grew: 41.63 at September 30 (the article's "about $42 billion of room left this year"), more than the other eight combined (18.9, counting The Bank of New York Mellon's -0.46 as zero). If its fourth-quarter dividends equal its fourth-quarter income, its room at January 1, 2027 is 26.13 (the article's "about $26 billion next year").
- "The four" in the dividend sections are Bank of America, N.A., Citibank, Wells Fargo Bank and Goldman Sachs Bank USA: the four largest excesses of dividends over net income in the four quarters 25Q4-26Q3 (10.04, 6.56, 3.14 and 8.99; total 28.73, the article's "$29 billion"; their net income 82.94, dividends 111.66). The next largest are Morgan Stanley Private Bank (0.31) and The Bank of New York Mellon (0.26), so the four account for 98% of the 29.3 gross excess. This is NOT the same four as the banks below the 6% line (Goldman, Bank of America, JPMorgan, Citibank); three banks are in both groups.
- The four, room at January 1, 2026: 6.40 + 10.07 + 6.27 + 8.94 = 31.68 ("about $32 billion"). Used in 2026 to date: 4.88 + 4.70 + 3.27 + 8.62 = 21.47 ("$21 billion"). Left at September 30: 10.21.
- Goldman Sachs Bank USA, room left: 0.33 ("about $0.3 billion"). Bank of America, N.A.: 1.52 by my arithmetic, 1.42 using the 10-K's 6.3 ("about $1.4 billion").
- The four, room at January 1, 2027, if each bank's fourth-quarter dividends equal its fourth-quarter income: 0.00 + 2.31 + 2.24 + 0.33 = 4.87 (the article's "about $5 billion of room between them"). This is not a maximum. Higher: each dollar Goldman's bank keeps in the fourth quarter adds a dollar until it has kept 0.91. If the other three match their income, keeping 0.127 takes the four to 5.00, and keeping 0.91 takes them to 5.78 (the article's "about $5.8 billion"). The other three banks add nothing until they keep more than their 2026 excess to date: 3.27 (Wells Fargo Bank), 4.70 (Citibank) or 4.88 (Bank of America, N.A.). Lower: the figure falls if fourth-quarter dividends exceed income by any amount at Goldman's bank, by more than 0.76 at Wells Fargo Bank or by more than 3.06 at Citibank; a bank that uses all its 2026 room starts 2027 with none. ASSUMPTION for the fourth quarter, stated: the result does not depend on a forecast of fourth-quarter income, only on the gap between it and fourth-quarter dividends.
- Bank of America, N.A., room at January 1, 2027: zero for any 2026 excess between 0 and 6.40. Its 2025 excess (3.22) is offset by 2023's retained income (6.60); its 2026 excess (4.88 so far) is offset by 2024's (6.40); nothing is left of 2025 or 2026 to count. It would be positive only if the bank retained more than 4.88 in the fourth quarter.
- First half of 2026, dividends less net income, the four: 3.70 + 4.97 + 3.39 + 4.67 = 16.73 (the forecast's "$16.7 billion").

### Cross-checks against the banks' own disclosures (VERIFIED quotations; the comparison is my arithmetic)

| Disclosure | Stated | My arithmetic | Gap |
|---|---|---|---|
| Bank of America 10-K for 2022: "In 2023, BANA can declare and pay dividends of approximately $16.1 billion to the Corporation plus an additional amount equal to its retained net profits for 2023" | 16.1 | 16.13 | 0.0 |
| Bank of America 10-K for 2023, same sentence for 2024 | 12.0 | 12.01 | 0.0 |
| Bank of America 10-K for 2024, same sentence for 2025 | 13.0 | 12.99 | 0.0 |
| Bank of America 10-K for 2025, same sentence for 2026 | 6.3 | 6.40 | 0.1 |
| JPMorgan Chase 10-K for 2025: at January 1, 2026 its bank "could pay approximately $30.1 billion in dividends to the Parent Company without the prior approval of its relevant banking regulators" | 30.1 | 30.15 | 0.0 |
| Wells Fargo 10-K for 2025: "Our national bank subsidiaries could have declared additional dividends of $6.3 billion at December 31, 2025, without obtaining prior regulatory approval" | 6.3 | 6.27 | 0.0 |
| Wells Fargo 10-K for 2024 ($5.8 billion "in aggregate at December 31, 2024") and for 2023 ($4.1 billion at December 31, 2023) | 5.8; 4.1 | 5.68; 3.92 | 0.1; 0.2 |

- The article's "within $0.1 billion of both" refers to Bank of America's 6.3 and JPMorgan's 30.1.
- A rough method that ignores the offset rule understates Bank of America's figure by about 3: it subtracts the 2025 excess (6.40 - 3.22 = 3.18). Under 12 CFR 5.64(c)(2) the 2025 excess is offset by 2023's retained income and does not reduce the 2026 room, which gives 6.40 against the stated "approximately $6.3 billion". The remaining 0.1 is unexplained (rounding, or an adjustment I cannot see); the same method matches the three earlier years to 0.0.
- Wells Fargo's figure is for all its national bank subsidiaries and is measured at December 31 of the year just ended (that year's retained income plus the two before), not at January 1 of the next. For 2025 the two bases give the same 6.27 because 2023 contributes nothing. My figures are for Wells Fargo Bank, N.A. alone; the 0.1 to 0.2 gaps in earlier years are consistent with small amounts at other subsidiaries, which I have not verified.
- Goldman Sachs and Citigroup publish no figure. Citigroup's 10-K for 2025 says only that "The approval of the Office of the Comptroller of the Currency is required if total dividends declared in any calendar year were to exceed amounts specified by the agency's regulations."
- Goldman Sachs 10-K for 2025 describes the "recent earnings test": dividends in a calendar year may not exceed "the current year's net income combined with the retained net income of the two preceding years" without approval. Neither that 10-K nor the 10-Q for September 2026 says the bank is at its limit.
- Goldman Sachs 10-K for 2021 (filed February 25, 2022, https://www.sec.gov/Archives/edgar/data/886982/000119312522052682/d192225d10k.htm): "As a result of dividends paid in connection with the acquisition of GSBE in July 2021, GS Bank USA cannot currently declare any additional dividends without prior regulatory approval." Goldman Sachs Bank USA declared 16.90 in 2021 against net income of 3.35 (FDIC BankFind). The article's "that sentence may return" is my inference.
- My arithmetic through September for Bank of America, N.A.: declared 26.55 against net income of 21.67, so 4.88 of the 6.3 was used (77%).

### BNY (the article's "The limit may also prove soft")

- BNY annual report for 2025 (exhibit to the 10-K filed February 25, 2026, https://www.sec.gov/Archives/edgar/data/1390777/000139077726000033/bk-20251231_d2.htm): "Subsequent to Dec. 31, 2025, our U.S. bank subsidiaries could declare dividends to the Parent of approximately $101 million, without the need for a regulatory waiver." The annual report for 2024 gave $82 million.
- The Bank of New York Mellon (FDIC cert 639), January to September 2026: net income 4.343, dividends declared 4.755, excess 0.412 (the article's "$0.4 billion more than it earned"). By my arithmetic its own room at January 1, 2026 was below zero: -0.05, its 2025 excess, carried forward under 12 CFR 208.5 footnote 3 (the results table shows the floor, 0.00); the $101 million is close to the 2025 retained income of BNY Mellon, National Association (cert 7946: 0.099).
- UNVERIFIED: whether the Federal Reserve granted a waiver. Nothing in BNY's 10-K or its 10-Q for September 30, 2026 says so; the H.2 release would not show it (see "Are approvals published?"). By the fact-check's arithmetic the main bank entered 2025 with zero room and was 0.20 over the test by September 30, 2025. The article quotes BNY exactly: "Subsequent to Dec. 31, 2025, our U.S. bank subsidiaries could declare dividends to the Parent of approximately $101 million, without the need for a regulatory waiver." The article says "Either a regulator waived the limit or the calculation has a term I cannot see."

## Are approvals published?

- OCC: 12 CFR 5.64(c)(3) sends dividend requests to the bank's supervisory office, not to the licensing office whose decisions the OCC publishes. UNVERIFIED that no public record exists; I found none.
- Federal Reserve: the H.2 does not show these approvals, so its silence proves nothing. It listed cash-dividend approvals for state member banks from 1996 to February 2001 (for example "First State Bank, Canisteo ... payment of a dividend. Approved, June 10, 1998", https://www.federalreserve.gov/releases/h2/19980613/h2.pdf) and none in any release sampled since. In 2025 it did list one noncash dividend: "The Northern Trust Company, Chicago, Illinois -- to make a noncash dividend. Approved: August 14, 2025" (https://www.federalreserve.gov/releases/h2/20250816/h2.pdf). The decisive case is Goldman Sachs Bank USA in 2021: room of 2.52 at January 1, 2021 (2019 retained 1.62 plus 2020 retained 0.91), dividends of 16.90 against net income of 3.35, so 11.03 over the test (the article's "about $11 billion more than the test allowed"), which required Federal Reserve approval (Reserve Banks hold it under delegated authority, 12 CFR 265.20(e)(4)); none of the 52 H.2 releases of 2021 mentions a dividend or Goldman Sachs Bank. The article therefore says the list "has not named a bank allowed to pay a cash dividend since 2001" in the releases sampled, and that it "never mentioned" Goldman's 2021 approval. Goldman's bank then declared nothing from 21Q4 to 25Q1. OCC: dividend requests go to the supervisory office (12 CFR 5.64(c)(3)); all 50 OCC Weekly Bulletins of 2025 contain no dividend or capital-reduction item. The same releases do list other approvals for Goldman Sachs Bank USA and State Street Bank and Trust (public welfare investments, foreign branches), so those banks' applications do appear there.
- The article therefore says "I can find no public record of such approvals", not that none exists.

## Parent-company payouts (holding-company basis; my arithmetic from SEC XBRL)

Source: SEC "companyfacts" XBRL API, pulled November 19, 2026. Flows from the consolidated cash-flow and income statements, year to date. Four quarters 25Q4-26Q3 = fiscal 2025 less the nine months to September 30, 2025 plus the nine months to September 30, 2026; the prior four quarters are built the same way one year earlier. Where a figure was restated, the latest filing's value is used. $bn, current vs prior:

| Parent | Buybacks (`PaymentsForRepurchaseOfCommonStock`) | Dividends paid | Net income (`NetIncomeLoss`) |
|---|---|---|---|
| JPMorgan Chase | 24.49 vs 27.63 | 17.45 vs 16.07 | 65.98 vs 58.03 |
| Bank of America | 25.56 vs 18.66 | 9.93 vs 9.48 | 32.24 vs 29.37 |
| Wells Fargo | 14.51 vs 16.52 | 5.66 vs 5.36 (common only) | 22.97 vs 21.06 |
| Goldman Sachs | 15.00 vs 11.36 | 6.31 vs 4.97 | 22.17 vs 16.67 |
| BNY | 4.07 vs 3.24 | not found on these tags | 6.54 vs 5.24 |
| State Street | 1.60 vs 1.35 | 1.17 vs 1.10 | 3.69 vs 2.98 |

- Six parents with XBRL buyback tags: buybacks 85.23 vs 78.76, up 8.2%; net income 153.59 vs 133.35, up 15.2%. The fact-check pass completed the other two from the filings: Citigroup, "Treasury stock acquired", 13,300 for January-September 2026 (10-Q, https://www.sec.gov/Archives/edgar/data/831001/000083100126000056/c-20260930.htm) and 13,250 / 2,474 for 2025 / 2024 (10-K), so four-quarter buybacks 17.80 vs 9.72 and net income 19.33 vs 14.69; Morgan Stanley, `StockRepurchasedDuringPeriodValue` (repurchases under its program), 6.29 vs 3.84, net income 20.45 vs 16.18. All eight: buybacks 109.3 vs 92.3 (up 18%), net income 193.4 vs 164.2 (up 18%), the article's "about 18% ... about as fast as net income". Citigroup and Morgan Stanley grew buybacks faster than Bank of America.
- Bank of America Corp.: buybacks 25.56 (21.433 - 15.123 + 19.251) plus dividends 9.93 (9.563 - 7.203 + 7.573, tag `PaymentsOfOrdinaryDividends`, common and preferred) = 35.49 (the article's "$35.5 billion"); net income 32.24 (30.509 - 22.862 + 24.591); ratio 110.1%. The nine-month 2025 net income was restated from 22.981 to 22.862 in the 10-Q for September 30, 2026; if fiscal 2025 is restated by a similar amount the ratio is about 110.5%. Its buybacks rose 37% while its net income rose 10% (not in the article).
- Morgan Stanley recast its earnings after these figures were pulled. Its 8-K of November 20, 2026 (https://www.sec.gov/Archives/edgar/data/895421/000089542126000358/a4q26mscarriedinterestreca.htm) recasts 2024-2026 for a change in how it books carried interest: net income changes by +0.05 over 25Q4-26Q3 and -0.09 over 24Q4-25Q3 (sum of the quarterly adjustments in its exhibit, $ millions: -2, -21, -6, +80 and +4, -45, -28, -22). On the recast figures the eight parents' net-income growth is about 0.1 point higher and still rounds to 18%; the article's "about 18%" is unchanged. Buybacks are unaffected.
- Its bank, Bank of America, N.A., declared 39.55 over the same four quarters (the article's "$39.6 billion", call-report basis). The two figures are set side by side in the article, not divided.

## Other findings tested and not used (scenario arithmetic; not in the article)

- Risk-based capital as the next constraint. Common equity tier 1 ratios, September 30, 2025 to September 30, 2026 (call reports): Goldman Sachs Bank USA 15.87% to 11.98%, Bank of America, N.A. 13.03% to 11.73%, Wells Fargo Bank 13.13% to 11.66%, JPMorgan Chase Bank 15.69% to 14.19%, Citibank 15.71% to 14.52%. The lowest, 11.66%, is 4.66 points above the 7.0% requirement. Not a dated constraint; used only as "risk-based ratios are well above their minimums".
- A repeat of 26Q3's capital loss. SCENARIO ARITHMETIC, not a forecast: subtracting 26Q3's change in tier 1 capital (-19.78) again, with exposure unchanged, takes the combined SLR from 5.971% to 5.845%. Every bank stays at least 0.9 point above its new floor (Goldman Sachs Bank USA: 4.65% against 3.75%, and most of its 26Q3 fall was dividends). No consequence to forecast.
- Where the money went. Bank dividends pass through intermediate holding companies that publish no statements, and parent-only statements are annual (next in the 10-K filings of February 2027). Not traceable now.

## Quotations (VERIFIED against the primary document)

- Final rule, 90 FR 55248: reductions of "$13 billion for GSIBs and $219 billion for major covered depository institutions"; for the latter "about 28 percent, in aggregate"; "most of this capital would be distributed to their parent GSIBs, which would not be able to make large distributions to external shareholders"; "GSIBs could use such potential capital distributions from their depository institution subsidiaries either for financing activities at other subsidiaries, such as market intermediation activity in their broker-dealer subsidiaries, or for paying down some of their external debt outstanding."
- Joint press release, November 25, 2025: effective April 1, 2026, with early adoption from January 1, 2026; the release puts bank subsidiaries' overall requirement at no more than four percent (paraphrased, not quoted).
- (Not quoted in the article.) Governor Cook, November 25, 2025: "we should carefully consider the implications of capital flowing out of GSIB bank subsidiaries, even if it stays within the organization."
- Governor Barr, November 25, 2025: "I cannot support today's final rule"; "the federal bank regulatory agencies have not yet adopted rules implementing the source of strength doctrine, as required by the Dodd-Frank Act." His main objection was the reduction in bank-level capital; the source-of-strength point is one of several. The doctrine itself is stated in the Federal Reserve's Regulation Y, 12 CFR 225.4(a)(1) (https://www.ecfr.gov/current/title-12/section-225.4); what Barr says is missing is the joint rulemaking the Dodd-Frank Act requires.
- Votes: Governors Barr and Cook voted against the final rule (Federal Reserve Board votes, 2025).
- Early adoption: Goldman Sachs, Morgan Stanley, Bank of America, JPMorgan Chase, Citigroup, Wells Fargo and State Street adopted from January 1, 2026, per their filings. BNY did not; its first-quarter 10-Q still shows the old 2% TLAC leverage buffer, and it moved to the new standard on April 1, 2026. Seven adopted early: the article's "seven of the eight groups adopted the new standard early, from January". All four banks below 6% belong to early adopters. The article's "Until this year" covers BNY too.
- (Not cited in the article.) Vice Chair Bowman, October 1, 2026, "Modernizing Financial Regulation: Initial Observations from eSLR": "Seven of the eight U.S. GSIBs adopted it early in the first quarter"; dealers' positions "from roughly $600 billion at the beginning of the modification period to over $700 billion at the end of April"; "For these firms, additional capacity was deployed to dealer subsidiaries." The speech contains no instance of the word "dividend". It also restates the old standard: a GSIB's insured bank needed an SLR "of at least six percent to be considered 'well capitalized.'"
- (Not quoted in the article.) Goldman Sachs 10-Q, September 2026 (filed November 2, 2026): GS Bank USA's risk-based ratios fell, "primarily reflecting a decrease in capital (principally due to dividend distributions, partially offset by net earnings) and increases in both Credit and Market RWAs."
- Citigroup 10-K for 2025: "policy statements of the federal bank regulatory agencies that indicate that banking organizations should generally pay dividends out of current operating earnings."
- FDIC Quarterly Banking Profile, 26Q1: "Capital ratios declined due to asset growth coupled with low capital accretion." 26Q2: "Capital ratios declined as asset growth outpaced capital accretion."
- (Not cited in the article.) Cetorelli and Kundu, "How Basel III Changes Where Capital Sits: Nonbank Subsidiaries as Equity Reservoirs," Liberty Street Economics, July 16, 2026: "Rather than distributing earnings upstream to the parent, banks increasingly retain them." Their finding covers holding companies with nonbank subsidiaries after 2015. Cetorelli is at the Federal Reserve Bank of New York; Kundu is at UCLA Anderson (author notes on the post: https://libertystreeteconomics.newyorkfed.org/2026/07/how-basel-iii-changes-where-capital-sits-nonbank-subsidiaries-as-equity-reservoirs/).

## Press and prior work credited (ATTRIBUTED; reported as published)

- Bank Policy Institute (Sarah Flowers), "No, the eSLR Proposal Doesn't Undermine Bank Resilience," July 9, 2025, https://bpi.com/no-the-eslr-proposal-doesnt-undermine-bank-resilience/: argued that the dividend limit, the approval requirement and supervisors' discretion stop freed capital leaving the banks at will. No numbers. Read by the fact-check pass; credited in the article.
- Kavita Kay, "Regulating Big-Bank Capital: Legal Vulnerabilities of the Enhanced Supplementary Leverage Ratio Reform," 30 N.C. Banking Inst. 186 (2026), https://scholarship.law.unc.edu/ncbi/vol30/iss1/10, posted by March 17, 2026. Not read: the repository refused the full text (HTTP 403) on November 19 and November 27, 2026. Only its title and date are known; from those it is a legal analysis of the rule, written before any quarter of call reports under it. Not cited.

- Risk.net (Risk Quantum), "SLRs at four US banks sink to record lows on early rule switch," April 27, 2026. Paywalled; headline and opening lines only.
- Risk.net (Risk Quantum), "Morgan Stanley joins Goldman below old 5% SLR threshold," August 19, 2026. Paywalled; headline, standfirst ("Four US G-Sibs reach record-low ratios as leverage requirements ease") and opening lines only.
- Risk.net (Risk Quantum), "US banks show little risk shift after eSLR relief," July 20, 2026. Headline only; not cited in the article.
- I could not read these pieces past the paywall. If any of them reports the bank subsidiaries' dividends or bank-level ratios, the article's "What I have not found" sentence must change.

## Forecast checks

The article has three prints, each a consequence of the dividend limit. All thresholds are my arithmetic from the tables under "The dividend limit".

1. Call reports for December 31, 2026. The February 4, 2027 date is my reading of the usual schedule (30 days after quarter-end, plus five for banks with more than one foreign office); the FFIEC has not yet published the 26Q4 filing letter. Forecast: Goldman Sachs Bank USA shows less than 3.0 of dividends declared in the fourth quarter, that is, calendar-2026 dividends (RIAD4460 + RIAD4470, year to date) below 18.0, against 15.0 at September 30. Wrong if 18.0 or more. Basis: the bank's room left at September 30 is 0.33, and its quarterly net income has run between 1.96 and 2.37 since the start of 2025, so about 2.4 can be declared without approval. It declared 6.0 in each of 26Q2 and 26Q3.
2. Bank of America's 10-K for fiscal 2026. "due by March 1, 2027" is the 60-day deadline for a large accelerated filer; the 10-K for 2025 was filed on February 25, 2026. Forecast: the sentence that gave "approximately $6.3 billion" for 2026 (and $13.0 billion for 2025) gives less than 1.0 for 2027. Wrong if 1.0 or more. If the 10-K gives no figure, the forecast is graded on my own arithmetic, as the article says; a statement that the bank needs approval should be reported alongside the grade.
3. Call reports for June 30, 2027. "due by August 4" is the same usual-schedule reading. Forecast: for Bank of America, N.A., Citibank, Wells Fargo Bank and Goldman Sachs Bank USA together, dividends declared in January to June 2027 less net income for the same period is below 5.0. Wrong if 5.0 or more. Comparison: 16.73 in January to June 2026. By my arithmetic the four's combined room at January 1, 2027 is 4.87 if each pays out exactly its fourth-quarter income, and 5.78 if Goldman's bank keeps 0.91 or more and the other three match their income. So a narrow miss need not mean an approval. An excess above their combined room at January 1, 2027 does (or my arithmetic is wrong). Capital returned outside dividends (call-report items RIAD4415, "other transactions with stockholders (including parent)", and RIADB509, "sale, conversion, acquisition, or retirement of capital stock, net") would not count toward the 5.0 but needs approval too, and should be reported alongside the grade.

## Charts

- "The banks have sent their parents more than they earned for a year": the nine combined, net income and dividends declared, each summed over the latest four quarters, 10Q1 to 26Q3; strip below marks each quarter in which dividends exceeded net income. FDIC BankFind (quarterly, 09Q2 to 26Q2) and FFIEC call reports (September 30, 2026). The four-quarter totals at 26Q3 are the article's $157 billion and $170 billion.
- "A year ago none was below the old 6% line. Now four are": each bank's supplementary leverage ratio as reported, September 30, 2025 and September 30, 2026, with the old 6% line and the new requirement band (3% plus a buffer of 0.5 to 1 point); total assets at September 30, 2026. The 36% asset share is the four banks' total assets over all call-report filers'.

## Checks before publication

Run on November 27, 2026, four days before publication. Nothing below changed a figure or sentence in the article.

- **FDIC BankFind, September 30, 2026** (index `risview_20261119164126`, built November 19). For all nine certificates, `NETINCQ`, `EQCDIVQ`, `RBCT1J` and `RBC1AAJ` match the FFIEC figures above: the nine's 26Q3 net income 39.016, dividends 39.299, margin 0.283, tier 1 capital 933.29. The 2021-2025 year-end net income and dividends behind the room arithmetic match the inputs table on all 45 bank-years. `validate.py`: 0 errors, 0 warnings on 54 records.
- **FFIEC September 30, 2026 bulk file**, re-downloaded. It is still the file stamped "as of 2026-11-14". The nine's latest submissions are dated November 4, 2026 (eight banks) and October 30, 2026 (Morgan Stanley Private Bank). Net income, dividends, tier 1 capital, leverage exposure and reported SLR are unchanged for all nine. The 26Q3 margin is 0.283. Citibank's SLR is 5.9876%, still below 6%, so the count stays at four. The room figures (Goldman Sachs Bank USA 0.33; Bank of America, N.A. 1.42 on its 10-K's 6.3; the four's 31.68 and 21.47; the 4.87 figure; JPMorgan's 41.63; The Bank of New York Mellon's 0.412 excess) are unchanged because their inputs are. The charts need no rebuild.
- **SEC EDGAR**, filings by the eight parents from November 19 to 27. None is a 10-Q/A or mentions a bank dividend approval. Bank of America filed an 8-K on November 20 (item 5.03, bylaws). Morgan Stanley's 8-K of November 20 recast its earnings (see "Parent-company payouts"); the article is unaffected.
- **Federal Reserve H.2**, weeks ending November 14 and November 21, 2026. Neither mentions a dividend. The November 14 release lists a hedging approval for State Street Bank and Trust Company.
- **Federal Register**, documents since November 19, 2026 under 12 CFR parts 5 and 208, or containing "retained net income" and "dividend": none.
- **Novelty.** Searches on November 27 found no piece that tallies the bank subsidiaries' dividends since the rule changed, or their remaining room under the dividend limit. They also found no Risk.net piece on third-quarter 2026 SLRs; Risk.net is paywalled, so this rests on headlines. The Kansas City Fed's November 2026 bank capital update reports a holding-company average SLR at June 30, 2026, not bank-level dividends.
- **Not used in the article**, so not re-checked: the FDIC Quarterly Banking Profile for 26Q3, the 10-year Treasury yield, and the securities figures under "26Q3 and securities".

Still open:

- Any call-report amendment filed after November 14 would appear in the next FFIEC bulk file or FDIC index. If one turns the 26Q3 margin negative, the run becomes three quarters, which would tie 19Q3-20Q1, and the article would be corrected. If one lifts Citibank's SLR to 6% or more, "four" becomes "three".
- The Federal Reserve staff note "Dealers' Treasury Market Activity and eSLR Rule Modification", if and when it is published.
- The FFIEC's 26Q4 filing deadline, once announced (the forecast's February 4, 2027 is my reading of the usual schedule).

## Corrections

None since publication.
