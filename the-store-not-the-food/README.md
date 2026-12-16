# Most of the Rise in Grocery Prices Since Late 2022 Is the Store, Not the Food: data notes

Article: "Most of the Rise in Grocery Prices Since Late 2022 Is the Store, Not the Food", The Sounding, December 15, 2026. https://thesounding.substack.com/p/most-of-the-rise-in-grocery-prices

"My arithmetic" marks anything I computed. Index changes are percentage changes in not seasonally adjusted monthly index levels unless stated.

## Known gaps

1. **Census annual gross margin for 2023-24** is left out of the article on purpose. See "Check item" below.
2. **Census Quarterly Financial Report**: I have not read the publication's own technical notes, so I do not know whether "income from operations" includes the chains' one-time charges. The article names the charges and says not to lean on the size of the fall.

## Fact-check (December 8, 2026)

A separate checker re-pulled every figure from the sources listed below (BLS and Census series from FRED's copies), recomputed the arithmetic and checked each quotation. Verdict: pass with fixes. Changes made:

- **Corrected:** the draft said the chains' own gross margins "have not risen". Kroger's rose (21.43% of sales in 2022, 22.24% in 2023, 22.26% in 2024, 22.9% in 2025, from its 10-Ks), helped by selling less fuel and selling its specialty pharmacy business. Albertsons' (28.8% to 27.2%) and Publix's (26.8% to 25.4%) fell. The article now says the chains' gross margins are mixed.
- **Title:** "Since 2022" became "Since Late 2022". Measured from December 2021 or January 2022 the store's share of the rise is 44% to 58%, not two-thirds; the finding holds from December 2022.
- **Cut:** an attribution for the point that grocers' 2025 margins were near a 25-year low. Its original could not be found, so the article states the Census figure directly: 2.7% in 2025, "among the lowest full years on record" (2.67%, the third-lowest full year of 2001 to 2025; see Profits).
- **Reworded:** Klitgaard's finding is about profit margins and carries his hedge ("appears to be"); "the two largest supermarket chains" (Walmart is the largest grocery seller); "a proposed opioid settlement" (the 10-K calls it a settlement framework); "excluding tariffs" for import prices; Publix says pharmacy growth lowered its margin rather than that pharmacy carries a lower margin; Albertsons and Publix held operating costs down as a share of sales in 2025, now said in the body; "the three words that keep coming up" rather than "explain most of this".
- **Fragile record:** on the December 8 figures the supermarket industry margin index led its previous high (September 2026) by 0.05%, both preliminary, and the draft said "level with its record". The December 15 revision moved both records and the article was changed; see the re-pull below.
- **Basis:** all price changes are not seasonally adjusted. On seasonally adjusted data (December 8 figures), December 2022 to October 2026: margin +18.0%, shelf +7.3%, store share 61% to 72%.
- **Census timing:** Kroger's $2.5bn charge falls in the Quarterly Financial Report's calendar 2025 (Kroger's fiscal 2025 ended January 31, 2026); Albertsons' $773.8m charge falls in 2026Q1. Adding Albertsons' charge back, 2026 Q1-Q3 is 2.42%, still below every full year.

## Sources at a glance

| Source | Series (FRED or API id) | Frequency, basis | Range used |
|---|---|---|---|
| BLS, producer price index, retail trade services: food and alcohol retailing | WPU5811 | Monthly, NSA, margin index (Mar 2009 = 100) | Dec 2019 to Nov 2026; record check over Mar 2009 to Nov 2026 |
| BLS, PPI by industry: supermarkets and other grocery stores | PCU445110445110 | Monthly, NSA, margin index (Dec 1999 = 100) | Dec 1999 to Nov 2026 |
| BLS, PPI final demand: finished consumer foods | WPUFD4111 | Monthly, NSA | Dec 2019 to Nov 2026 |
| BLS, CPI-U, food at home | CUUR0000SAF11 | Monthly, NSA | Dec 2019 to Nov 2026; no Oct 2025 index |
| BLS, PPI wholesale trade services: food and alcohol wholesaling | WPU5781 | Monthly, NSA, margin index | Dec 2022 to Nov 2026 |
| BLS, seasonally adjusted counterparts, for monthly changes only | WPS5811; WPSFD4111; CUSR0000SAF11 | Monthly, SA | Sep to Nov 2026 |
| BLS, import price index, foods, feeds and beverages | IR0 | Monthly, NSA, excludes duties | Dec 2022 to Oct 2026 |
| BLS payroll survey, average hourly earnings of all employees: food and beverage retailers; total private | CES4244500003; CES0500000003 | Monthly, SA, dollars | Dec 2019, Dec 2022, Oct 2026 |
| BLS productivity and costs, supermarkets and other grocery stores (NAICS 445110) | IPUHN445110L000000000 (labor productivity); IPUHN445110U100000000 (unit labor costs) | Annual, index 2017 = 100 | 2022 and 2025 |
| Census, annual retail survey (AIES, formerly ARTS), grocery stores (NAICS 4451) | AIES4451GMAUS (gross margin); AIES4451RCTUS (sales) | Annual, dollars, employer firms | 2019, 2022 (1993 to 2024 for the check item) |
| Census, Quarterly Financial Report, food and beverage stores (NAICS 445), assets of $50m and over | QFR101445USNO (net sales); QFR104445USNO (income from operations) | Quarterly, NSA, $ millions | 2000Q4 to 2026Q3 (2026Q3 released Dec 7, 2026) |
| SEC, XBRL company data and 10-K text | Kroger (CIK 56873), Albertsons (1646972), Publix (81061) | Annual | Fiscal years ending 2022 to 2026 |
| USDA Economic Research Service, Food Dollar Series, summary findings | Web page, updated Nov 17, 2026 | Annual | 2025 |

BLS and Census series were read from FRED's copies (`fredgraph.csv?id=`), into memory, with each title confirmed on its FRED page. Hourly earnings for food and beverage retailers came from the BLS public API v1. bls.gov web pages returned 403 when the data were pulled, so no BLS series was read from a bls.gov web page: the series came from FRED's copies and, where stated, the BLS API. The two BLS web pages cited in these notes were read in a browser: the release schedule on December 13, 2026 and the method article below on December 14, 2026. Pulled December 8, 2026 (first pull December 7). Snapshot: `data/article_numbers_2026-12-08.json`. Script: `code/article_numbers.py`. On December 15, 2026 the July to November 2026 producer price figures were re-read from BLS files on download.bls.gov and the BLS API v2, and the PPI release was read on bls.gov; see the re-pull below. Those figures are not in the snapshot.

Method citation for the margin indexes: BLS, Beyond the Numbers, "Wholesale and retail producer price indexes: margin prices" (2012), https://www.bls.gov/opub/btn/volume-1/wholesale-and-retail-producer-price-indexes-margin-prices.htm. Read at source on December 14, 2026 (Beyond the Numbers, August 2012, vol. 1, no. 8, by Producer Price Index program staff): margin indexes "track changes in prices received, less the acquisition price of goods sold" by wholesalers and retailers, and BLS calls using them as a proxy for the prices of the goods themselves a misuse.

## The three prices

| Index | Dec 2019 | Dec 2022 | Sep 2026 | Oct 2026 | Dec 2019 to Dec 2022 | Dec 2022 to Sep 2026 | Dec 2022 to Oct 2026 |
|---|---|---|---|---|---|---|---|
| Producer prices, finished consumer foods | 215.1 | 274.664 | 283.942 | 287.979 | +27.69% | +3.38% | +4.85% |
| CPI, food at home | 241.75 | 299.089 | 321.758 | 322.876 | +23.72% | +7.58% | +7.95% |
| Margin index, food and alcohol retailing | 134.1 | 169.627 | 201.196 | 203.219 | +26.49% | +18.61% | +19.80% |
| Margin index, supermarkets (industry) | 205.0 | 255.255 | 301.547 | 300.713 | +24.51% | +18.14% | +17.81% |

- The producer price indexes' September and October 2026 levels are as revised on December 15, 2026; the earlier figures and November are in the re-pull below.
- Article: "about 5%", "about 20% by October"; "28%, 24% and 26%"; "4.8%, 8.0% and 19.8%" (4.8% is 4.848%).
- Records, on the December 15 figures: the food and alcohol retailing index's highest level is July 2026, 203.630 (series from March 2009); November 2026 is 200.314, 1.6% below it. The supermarket industry index's highest level is June 2026, 301.569 (series from December 1999), with September 2026 at 301.547, preliminary; November 2026 is 296.330, 1.7% below June. Article: "This year the index reached its highest level since it began in 2009, and in November it was within 2% of that"; the sister index "also set its record this year, and in November was within 2% of it".
- "Up by about a twentieth ... and by a fifth": 4.85% and 19.80%, to October.
- Producer food prices, September to October 2026: 283.942 to 287.979, +1.42%. Article: "jumped 1.4% in October, before seasonal adjustment". Seasonally adjusted (WPSFD4111): 283.788 to 288.044, +1.50%.
- Margin index in May 2026: 201.684, +5.03% on May 2025 (192.029). Supermarket industry index in May 2026: 300.928, +3.99%.
- January to September 2026 average against January to September 2025 (not printed): producer foods +0.16%, CPI food at home +2.39%, margin index +5.34%. These are on the December 8 figures.

## The split (my arithmetic)

Shelf price change is approximated as (1 - s) x producer price change + s x margin change, where s is grocery stores' gross margin as a share of sales in the base year, from the Census annual survey (gross margin over sales, same survey): 27.47% in 2019, 29.39% in 2022.

| Window | Margin points | Food points | Sum | CPI food at home | Margin as share of sum | Margin points over CPI |
|---|---|---|---|---|---|---|
| Dec 2019 to Dec 2022 (s = 27.47%) | 7.28 | 20.08 | 27.36 | 23.72 | 26.6% | 30.7% |
| Dec 2022 to Sep 2026 (s = 29.39%) | 5.47 | 2.39 | 7.85 | 7.58 | 69.6% | 72.2% |
| Dec 2022 to Oct 2026 (s = 29.39%) | 5.82 | 3.42 | 9.24 | 7.95 | 63.0% | 73.2% |
| Dec 2022 to Nov 2026 (s = 29.39%) | 5.32 | 3.64 | 8.95 | 8.19 | 59.4% | 65.0% |

- "About two-thirds", which the article dates to October: 63% to 73% to October and 70% to 72% to September, depending on the denominator. The split reproduces the CPI closely to September and overshoots to October, because producer food prices jumped in October and shelf prices had not followed. To November it is 59% to 65%; the article gives that as "about three-fifths".
- "Between a quarter and a third" for 2019-22: 26.6% to 30.7%.
- "$100 then and about $108 now, more than $5 of the extra $8": CPI +7.95%; margin points 5.47 (September) and 5.82 (October).
- Using the supermarket industry index instead: margin points 5.33 to September, 5.23 to October and 4.73 to November. To November that is 56.5% of the two contributions and 57.8% of the rise in the CPI, below three-fifths.
- Limits: the producer index covers US-made food, including food sold to restaurants; it leaves out imports and wholesalers' margins; the weight is a Census share applied to a BLS index. The article states these, except the restaurant point.

## Profits

Census Quarterly Financial Report, food and beverage stores, corporations with domestic assets of $50 million and over. Income from operations divided by net sales, summed over the quarters of each year (my arithmetic).

| Year | Operating margin | Year | Operating margin |
|---|---|---|---|
| 2018 | 2.56% | 2023 | 4.23% |
| 2019 | 2.92% | 2024 | 3.57% |
| 2020 | 3.65% | 2025 | 2.67% |
| 2021 | 3.98% | 2026 Q1-Q3 | 2.25% |
| 2022 | 4.26% | | |

- Lowest full years in the series (2001 to 2025): 2018 (2.56%), 2017 (2.57%), 2025 (2.67%). The series starts in 2000Q4.
- Quarterly, 2025Q1 to 2026Q3: 2.79, 3.08, 2.28, 2.51, 2.17, 2.44, 2.14.
- Forecast leg 2 needs fourth-quarter income from operations below about 3.5% of sales (my arithmetic, assuming fourth-quarter sales near $160bn). Recent fourth quarters: 4.08% (2022), 3.88% (2023), 3.39% (2024), 2.51% (2025).
- Survey method, from census.gov/econ/qfr/about.html (read December 8 by plain curl): retail corporations are in scope with domestic assets of $50 million and over; corporations over $250 million may be included with certainty; one-eighth of the sample is replaced each quarter; the sample frame is updated annually. I found no one-time sample break. The retail third quarter covers fiscal quarters ending in August, September or October.
- Release dates, from census.gov/econ/qfr/release_schedule.html: 2026Q3 on December 7, 2026; 2026Q4 on March 22, 2027.

Listed chains, SEC XBRL company data (10-K, full fiscal years; `code/xbrl_grocers.py`, `code/xbrl_facts.py`):

| Company, fiscal year end | Operating income | Sales | Margin |
|---|---|---|---|
| Kroger, Jan 28, 2023 | $4,126m | $148,258m | 2.78% |
| Kroger, Jan 31, 2026 | $1,890m | $147,642m | 1.28% |
| Albertsons, Feb 26, 2022 | $2,437m | $71,887m | 3.39% |
| Albertsons, Feb 25, 2023 | $2,307m | $77,650m | 2.97% |
| Albertsons, Feb 28, 2026 | $728m | $83,172m | 0.87% |

- Kroger without charges: ($1,890m + $2,500m) / $147,642m = 2.97%. The $2.5bn is the 10-K's figure ("$2.5 billion of fulfillment network impairment and related charges"); the XBRL line for restructuring and impairment charges is $2,684m, which gives 3.10%. Article: "about 3.0%, the same as in 2022". On a like-for-like basis the two years are level: stripping Kroger's own 2022 adjusted items ($338m: Vitacost impairment, legal settlements, merger costs, pension withdrawal, Home Chef) gives 3.01% for 2022, against 2.97% for 2025.
- Albertsons without the opioid charge: ($728m + $773.8m) / $83,172m = 1.81%. Article: "1.8%, down from 3.0%".
- Albertsons gross margin: $20,722m / $71,887m = 28.83% (year to Feb 26, 2022); $22,607m / $83,172m = 27.18% (year to Feb 28, 2026; the 10-K says 27.2%).

## Costs

- BLS productivity, supermarkets: labor productivity 107.571 (2022), 107.939 (2025), +0.3%. Unit labor costs 114.174 (2022), 131.732 (2025), +15.4%.
- Hourly pay, all employees, food and beverage retailers: $16.10 (Dec 2019), $19.98 (Dec 2022), $22.80 (Oct 2026): +24.1% and +14.1%. Total private: $28.38, $32.94, $38.02: +16.1% and +15.4%.
- Imports: 209.0 (Dec 2022) to 229.5 (Oct 2026), +9.81%. Wholesale food margin index: 136.497 to 167.647 (October 2026), +22.82%, and to 175.777 (November 2026), +28.78%. Article: "up 23% to October and 29% to November".

## Quotations and prior work

| Who | What | How I read it |
|---|---|---|
| Kroger 10-K, filed March 31, 2026, Item 7 (MD&A), discussion of OG&A | "increased healthcare costs and increased multi-employer pension contributions"; "$2.5 billion of fulfillment network impairment and related charges"; pharmacy sales "have a lower gross margin rate". Gross margin 22.9% in 2025, 22.3% in 2024; OG&A 19.2% and 17.3% of sales | EDGAR HTML, read into memory, `code/edgar_mda.py` |
| Albertsons 10-K, filed April 27, 2026, Item 7 and Note 12 | "increases in delivery and handling costs related to the continued growth in our digital sales"; "increasing wage rates and other inflationary pressures on our operating expenses"; "strong growth in pharmacy sales, which carries an overall lower gross margin rate"; opioid charge of $773.8m in selling and administrative expenses. Excluding fuel and that charge, selling and administrative expenses fell 38 basis points as a share of sales | Same |
| Publix 10-K, filed March 2, 2026, Item 7 | Gross profit 25.4%, 25.6% and 26.3% of sales in 2025, 2024 and 2023; the 2025 decline "primarily due to the relative sales growth of pharmacy products" | Same |
| Thomas Klitgaard, "What Was Up with Grocery Prices?", Liberty Street Economics, July 16, 2024 | "even though profit margins for grocery stores have gone up, the increase appears to be only a small contributor to the rise in food prices relative to the increase in their operating costs." Uses the Census Quarterly Financial Report (2.9% in 2019, 4.4% in 2023). "An open question is whether grocery inflation can stay as moderate as it has been since early 2023 with grocery worker wage inflation still elevated." | Page read directly, plain curl |
| Alina Selyukh, NPR, September 9, 2024 | Grocers' profit margins "climbed more gradually in recent years but got sticky at the top" | Member-station copy (kunc.org) read directly |
| Ken Foster and Bernhard Dalheimer, Purdue Center for Commercial Agriculture, June 12, 2026 | "retail margin compression is currently active", inferred from food-at-home CPI of +0.1% in May 2026 against rising freight and input costs. No margin index cited | Page read directly in a browser, December 14, 2026: the quotation, the date and both authors are as given. "Margin" or "margins" appears four times on the page, never naming an index; "trade services" appears only in "final demand less foods, energy, and trade services" |
| USDA ERS, Food Dollar Series, summary findings, updated November 17, 2026 | Food retail value added +1.9% in 2025; spending on domestically produced food $2.08tn, +3.1%; so retail's share fell | Page read directly in a browser, December 14, 2026 (ers.usda.gov/data-products/food-dollar/summary-findings, "Updated: 11/17/2026"): figures as given |

Other related work found by the sweeps, not credited in the article: AP, "The 'rockets and feathers' effect", July 25, 2026 (no margin data); FTC grocery report, March 2024; Grocery Nerd (Errol Schweizer); FMI, Food Retailing Industry Speaks 2026 (profit margins of 2.1% in 2025; "gross margins remained low", snippet only); The Dispatch, September 17, 2026; Center for American Progress, February 19, 2026. The full list is kept with the working files.

## How the three objections were handled

- **Purdue.** Their compression is an inference from one month's prices against input costs. From May to November 2026 the margin index was above its year-earlier level in every month (+5.0% in May, +9.3% in November). The article credits them and keeps their mechanism as the risk.
- **USDA Food Dollar.** Value added is not the gross margin, it is summed over volume, and the food dollar includes restaurant meals. The article says both can be true and narrows its claim to the margin per item.
- **Census "record 31.2%".** Dropped from the article. See below.

## Check item: Census annual gross margin, 2023-24

Grocery stores' gross margin over sales, both from the annual survey: 27.47% (2019), 28.20%, 28.48%, 29.39% (2022), 30.77% (2023), 31.25% (2024). The 2022 figure is the highest of 1993 to 2022.

- The ratio is not an artifact of mixing surveys: it uses the annual survey's own sales series.
- Supermarkets' share of grocery-store sales is steady at 95.5% to 96.5% from 2015 to 2024, so I see no definition change in the sales series.
- Not settled: the 2023 and 2024 figures come from the new Annual Integrated Economic Survey; I cannot rule out channel mix inside the industry; and the three chains' own company-wide gross margins are mixed (Albertsons' and Publix's fell, Kroger's rose). The article therefore uses only the 2022 share, as a weight.

## Forecast

1. BLS margin index for food and alcohol retailing, average of November 2026 to January 2027, at least 4% above the average of November 2025 to January 2026 (188.66; threshold 196.21), and a larger rise than finished consumer foods over the same span (base 283.80). Graded on the January 2027 PPI, scheduled for February 12, 2027, 8:30 ET (bls.gov/schedule/news_release/ppi.htm, read December 13, 2026). For reference, on the December 15 figures the August to October 2026 average is 201.45, 6.8% above the base, and November 2026 alone is 200.314, 6.2% above the base and 9.3% above November 2025 (183.345).
2. Census Quarterly Financial Report, 2026Q4, March 22, 2027: income from operations under 2.56% of net sales for the four quarters of 2026.

## November CPI (pulled December 10, 2026)

BLS API, CPI for food at home. Seasonally adjusted (CUSR0000SAF11): 322.535 (Oct 2026) to 324.625 (Nov 2026), +0.65% on the month, the largest monthly rise since April 2026 (+0.68%); before that, August 2022. Not seasonally adjusted (CUUR0000SAF11): 323.570 in Nov 2026, +3.06% on Nov 2025; Sep 2026 was +1.81% on Sep 2025 (no October 2025 index, so no October twelve-month change). December 2022 to November 2026: +8.19% (to October: +7.95%). The article's split runs to October; the split to November is in the table above and in the December 15 re-pull below. Article text added: "in November grocery prices rose 0.6%, seasonally adjusted, the most since April; over twelve months they are up 3.1%, from 1.8% in September."

## Charts

Built December 10, 2026 (data read into memory from FRED and the BLS API; nothing saved): `grocery-store-vs-food.png` (the three indexes, December 2022 = 100, December 2019 to the latest month: October for the PPIs, November for the CPI) and `grocery-operating-margin.png` (Quarterly Financial Report, income from operations over net sales, four quarters summed per year, 2001 to 2025, and 2026 for the first three quarters). Annual ratios printed by the script match the Profits table above. The first chart was redrawn from the December 15 figures.

## Re-pull, December 15, 2026

November producer prices were published at 8:30 ET on December 15, 2026 (BLS release USDL 26-1858). The release says "data for July through October have been revised to reflect the availability of late reports and corrections by respondents."

FRED's copies still ended at October at 9:01 ET, so the figures were read at about 9:05 ET from the BLS's own files (download.bls.gov/pub/time.series/wp/wp.data.0.Current and pc/pc.data.29.FoodBeverageStores, the first dated 12/15/2026 8:30 AM) and confirmed against the BLS public API v2. Not seasonally adjusted. July is final; August to November are preliminary. "Before" is FRED's copy as read on December 14, 2026.

| Index | | Jul 2026 | Aug 2026 | Sep 2026 | Oct 2026 | Nov 2026 |
|---|---|---|---|---|---|---|
| Margin index, food and alcohol retailing (WPU5811) | before | 202.839 | 200.391 | 201.490 | 204.468 | |
| | December 15 | 203.630 | 199.927 | 201.196 | 203.219 | 200.314 |
| Producer prices, finished consumer foods (WPUFD4111) | before | 283.628 | 282.211 | 283.638 | 287.881 | |
| | December 15 | 283.604 | 282.212 | 283.942 | 287.979 | 288.806 |
| Margin index, supermarkets (PCU445110445110) | before | 297.517 | 300.289 | 301.575 | 301.713 | |
| | December 15 | 299.622 | 299.097 | 301.547 | 300.713 | 296.330 |
| Margin index, food and alcohol wholesaling (WPU5781) | before | 158.537 | 159.907 | 168.732 | 175.846 | |
| | December 15 | 158.556 | 159.896 | 168.117 | 167.647 | 175.777 |

What changed in the article:

The article was sent at 12:01 MST on December 15 with the earlier figures and corrected afterwards; a correction line at its foot says so.

- "4.8%, 8.0% and 20.5%" became "4.8%, 8.0% and 19.8%" (December 2022 to October 2026), and "is up about 20%" became "was up about 20% by October" (18.1% to November).
- "In October the index was the highest since it began in 2009" became "This year the index reached its highest level since it began in 2009, and in November it was within 2% of that". October was the highest on the earlier figures; on the revised ones July is, with October 0.2% below it and November 1.6%. "Now at a record" was cut from the subtitle.
- The supermarket index "was level with its record" became "also set its record this year, and in November was within 2% of it": June 2026, with October 0.3% below it and November 1.7%.
- "About two-thirds of the increase in grocery prices since December 2022" became "from December 2022 to October 2026".
- "It was higher still by October" (the margin index against May, in the Purdue paragraph) became "in November it stood 9% above" a year earlier (+9.3%). October is above May's level; November is not.
- "Jumped 1.5% in October" became "jumped 1.4% in October, before seasonal adjustment".
- The wholesale margin "is up 29%, much of it in the last two months" became "is up 23% to October and 29% to November".
- Added: "Run to November, on the producer prices published on December 15, the split puts the store's share at about three-fifths: the margin index fell 1.4% on the month, as it has in each November since 2022, and producer food prices rose 0.3%." The share is 59.4% of the two contributions and 65.0% of the rise in the CPI, which was 8.19% from December 2022 to November 2026. The margin index's October-to-November change, not seasonally adjusted: -1.30% (2022), -1.60% (2023), -0.75% (2024), -2.74% (2025), -1.43% (2026), from the BLS API, December 15, 2026; my arithmetic.

What did not change: "about 5%"; "4.8%" and "8.0%"; "about two-thirds" to October (64% to 76% on the earlier figures, 63% to 73% on the revised ones); "more than $5 of the extra $8"; the forecast and its base.

November, for the record. Not seasonally adjusted, the retail margin index fell 1.4% on the month and producer food prices rose 0.3%. Seasonally adjusted, the margin index rose 0.2% (WPS5811, 202.565 to 202.983) and finished consumer foods fell 0.3% (WPSFD4111, 288.044 to 287.048). The article's basis is not seasonally adjusted.

Not re-pulled or re-checked on December 15: the import price index for November; the seasonally adjusted figures in the December 8 fact-check above; the January to September averages; the Census Quarterly Financial Report; Kroger's and Albertsons' quarterly reports.

## Scripts

Run from this folder with `python3 code/<script>`; data paths are arguments.

- `code/article_numbers.py OUT.json`: re-pulls every BLS and Census figure and writes the snapshot. It reads FRED's copies, which still ended at October when the December 15 re-pull was made.
- `code/fred.py`: reads a FRED series into memory; year-over-year by date, so the missing October 2025 CPI cannot shift a comparison.
- `code/xbrl_grocers.py OUTDIR`, `code/xbrl_facts.py`: SEC company data. Every SEC request carries the User-Agent "SoundingResearch research@example.com".
- `code/edgar_mda.py CIK 'regex'`: prints matching paragraphs of a company's latest 10-K.
- `code/title.py`, `code/fsearch.py`: confirm FRED series titles; search FRED.
- Hourly earnings: BLS API v1 response saved as `data/bls_ces_grocery_2026-12-08.json`.

