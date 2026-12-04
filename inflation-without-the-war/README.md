# Inflation Without the War Is 2.7%. It Was 2.7% Before It.: data notes

Article: ["Inflation Without the War Is 2.7%. It Was 2.7% Before It."](https://thesounding.substack.com/p/inflation-without-the-war-is-27-it), The Sounding, December 3, 2026.

"My arithmetic" marks anything I computed. All rates are annualized percentage changes in seasonally adjusted monthly price indexes unless stated.

STATUS: written November 20, 2026 and revised November 25 after the October PCE release. Each version was fact-checked independently, with every figure recomputed by separate code. Corrections made before publication: the article uses BEA's published PCE excluding energy (Table 2.4.4U) rather than my approximation, and the pickup in services is attributed to phone bills and tuition, not child care, whose prices slowed.

## Sources at a glance

| Source | Series | Frequency | Range used |
|---|---|---|---|
| Bureau of Labor Statistics, consumer price index (CPI-U), via FRED and the BLS public API v1 | All items; all items less energy; all items less food and energy; energy commodities; energy services; food at home; food away from home; commodities less food and energy; services less energy services; shelter; medical care services; transportation services; public transportation; airline fares; motor vehicle insurance; tuition, other school fees and childcare (and its college, K-12 and day care components, not seasonally adjusted); telephone services (not seasonally adjusted; BLS publishes no seasonally adjusted version) | Monthly, seasonally adjusted unless stated | December 2024 to October 2026; October 2025 was not published |
| BLS, CPI relative importance | December 2024 and December 2025 weights, CPI-U | Annual | As dated |
| Bureau of Economic Analysis, NIPA flat file NipaDataM.txt (vintage of November 25, 2026) | PCE price index; PCE excluding food and energy; PCE excluding energy (Table 2.4.4U, line 373); PCE services excluding energy and housing (Table 2.8.4, line 28); air transportation price and spending; energy goods and services price and spending; total PCE | Monthly | December 2024 to October 2026 |
| BEA via FRED | Real PCE growth and real GDP growth, 26Q3 second estimate | Quarterly, annualized | 26Q3 |
| Federal Reserve Bank of Cleveland via FRED | Median CPI (monthly annualized change); trimmed-mean CPI | Monthly | February 2025 to October 2026 |
| Federal Reserve | Minutes of the FOMC meeting of October 27-28, 2026 | One-off | As published |
| FRED | Five-year breakeven inflation rate; five-year TIPS yield; Brent crude (EIA); US regular gasoline (EIA weekly); initial jobless claims (Department of Labor) | Daily / weekly | February 27, 2026 to November 24, 2026; claims 1967 to the week of November 21, 2026 |
| Press (attributed, not primary data) | CNBC, November 25 (Heather Long quotation; market pricing of a December hike); Reuters, November 13 (Goolsbee on CNBC). Every quotation and credit is under "Quotations and prior work" | One-off | As dated |

All files were pulled on November 25, 2026. Data files are in [data/](data/) and the scripts in [code/](code/); run the scripts from this folder.

## The matched windows

"February to September" runs from the February index level to the September level: seven monthly changes, annualized with the exponent 12/7. February 2026 is the last month before the war; Brent was $71.32 on February 27. The comparison stops at September because the October 2025 CPI was never published after the shutdown. "June to September" and "July to October" are three-month windows (exponent 12/3).

| Measure | Feb-Sep 2025 | Feb-Sep 2026 | Jul-Oct 2026 |
|---|---|---|---|
| CPI, all items | 2.46 | 4.67 | 5.72 |
| CPI, all items less energy | 2.69 | 2.66 | 3.58 |
| CPI, all items less food and energy | 2.62 | 2.78 | 3.75 |
| Median CPI (Cleveland Fed) | 3.41 | 3.00 | 2.86 |
| Trimmed-mean CPI (Cleveland Fed) | 2.82 | 2.80 | 3.57 |
| PCE | 2.51 | 4.00 | 4.71 |
| PCE excluding food and energy | 2.67 | 2.99 | 3.63 |
| PCE excluding energy (BEA) | 2.66 | 2.84 | 3.48 |
| PCE services excluding energy and housing (BEA) | 2.97 | 3.52 | 4.27 |

October 2026 year-over-year: PCE 3.84%, core PCE 3.26%, PCE excluding energy 3.16%. Scripts: `code/check.py` (CPI and PCE), `code/cleveland.py` (median and trimmed mean, compounding the Cleveland Fed's monthly annualized rates), `code/bea_series.py` (BEA ex-energy and services). `code/pcexe2.py` is my earlier share-based approximation of PCE excluding energy (2.70 to 2.85 for Feb-Sep 2026, depending on the share used), superseded by BEA's published series.

## Where the acceleration came from (my arithmetic)

Method, in `code/decomp.py`:
- A component's weight at the start of a window is its December relative importance, updated by its price change since December relative to all items: weight = RI(Dec) x (index at start / index in Dec) / (all items at start / all items in Dec).
- Its contribution is weight x (index at end / index at start - 1), scaled into annualized points by (annualized all-items rate / cumulative all-items change).
- Windows starting in February 2025 use the December 2024 weights; those starting in February 2026 use December 2025.

| Component (CPI) | Feb-Sep 2025 | Feb-Sep 2026 | Change |
|---|---|---|---|
| Energy (commodities and services) | -0.04 | 2.04 | +2.08 |
| Airline fares | 0.01 | 0.25 | +0.24 |
| Other public transportation | -0.02 | 0.01 | +0.03 |
| Food at home | 0.20 | 0.10 | -0.11 |
| Commodities less food and energy | 0.27 | 0.16 | -0.11 |
| Food away from home | 0.22 | 0.17 | -0.05 |
| Shelter | 1.14 | 1.31 | +0.17 |
| Medical care services | 0.30 | 0.12 | -0.17 |
| Other transportation services (insurance, repair, leasing, fees) | 0.10 | -0.12 | -0.22 |
| Other services (residual of services less energy) | 0.33 | 0.52 | +0.19 |
| Not explained by the method | -0.05 | 0.11 | +0.15 |
| **All items, annualized** | **2.46** | **4.67** | **+2.21** |

- The article's "everything else roughly cancelled out" is the sum of other public transportation, food away from home, shelter, medical care services, other transportation services and other services: -0.05.
- The unexplained line comes from updating weights with seasonally adjusted indexes; BLS's own aggregation is not exactly reproducible this way.
- The fact-check reran the breakdown two other ways. With not-seasonally-adjusted weight updating and seasonally adjusted changes, energy is 2.14, airline fares 0.24, groceries and goods -0.21, everything else -0.08, unexplained about 0.09. Entirely not seasonally adjusted, which adds up exactly, the acceleration is 2.30: energy 2.27, airline fares 0.24, other public transportation 0.03, groceries and goods -0.17, everything else -0.07. Both are in `code/decomp_alt.py`.
- Energy plus airline fares exceeds the acceleration under all three methods, by 0.10 points with seasonally adjusted weights (0.104 unrounded; the rounded table gives 0.11), 0.17 with the hybrid and 0.21 not seasonally adjusted: "all of it, with a little to spare".
- Large offsets sit inside "everything else" (not seasonally adjusted, Feb-Sep): shelter +0.17, car insurance -0.24, medical care -0.17, telephone services +0.18.

Own rates quoted in the article: airline fares 27.7% vs 1.4%; food at home 1.15% vs 2.54%; commodities less food and energy 0.85% vs 1.39% (2.09% for Jul-Oct 2026); electricity 4.69% vs 5.45%; medical care services 1.72% vs 4.41%; motor vehicle insurance -7.6% vs +1.2%. Food at home rose 0.44% in October 2026 (seasonally adjusted, one month), the largest monthly rise since April 2026 (0.68%): the article's "Groceries rose 0.4% in October, the most since April".

## Services

- CPI services less energy services ran at 3.44% Feb-Sep 2026 against 3.06% a year earlier. Without airline fares, they ran at 3.07% vs 3.08%, so airline fares explain the gap.
- CPI services less energy services, shelter and public transportation (`code/supercore.py`, my arithmetic):
  - Feb-Sep: 2.21% (2026) vs 3.03% (2025);
  - Jun-Sep: 3.38% vs 2.85%;
  - Jul-Oct 2026: 3.42%.
  - The Feb-Sep result rests on car insurance and medical care. Without them, the rest ran at about 4.4% vs 2.8%, mostly telephone services (fact-check arithmetic).
- PCE services excluding energy and housing (BEA): 3.52% vs 2.97% Feb-Sep. My approximation without air transportation is 3.15% vs 3.00%, so air travel explains most of the gap.
- What drives the June-September pickup:
  - **Telephone services** (not seasonally adjusted) fell 3.0% in June 2026 and rose 5.4% in August. The window starts at that dip. Annualized: 25.9% Jun-Sep 2026 vs -4.4% a year earlier; 9.4% vs -2.8% Feb-Sep.
  - **Tuition, other school fees and childcare** (seasonally adjusted): 8.1% vs 2.9%. Within it (not seasonally adjusted), college tuition ran 15.7% vs 6.3%, K-12 tuition 14.3% vs 8.3%, and day care and preschool 10.2% vs 12.0%. Day care slowed, so the article says tuition, not child care. Tuition resets once a year; its September year-over-year rise was 3.8% against 2.9%.
- Contributions to the Jun-Sep acceleration in this aggregate, in all-items points (not seasonally adjusted; fact-check arithmetic): telephone services +0.40, tuition +0.13, medical care services -0.10, car insurance -0.09, everything else -0.23.
- Medical care services, Jun-Sep: 2.39% vs 3.96%. Car insurance: -3.84% vs -0.25%.

## Markets and other figures

- Five-year breakeven:
  - 2.40% on February 27;
  - peak 2.72% on May 4;
  - 2.46% on October 30;
  - 2.11% on November 24.
  - Below 2.40% on every November trading day through the 24th.
- Five-year TIPS yield: 1.11% on February 27, 2.58% on November 24.
- Brent:
  - $71.32 on February 27;
  - peak $138.21 on April 7;
  - $120.15 on October 30;
  - $91.80 on November 24, down 23.6% from October 30 and $20.48 above the pre-war price.
- Gasoline (EIA, US regular, weekly): $4.153 on November 2 and $3.642 on November 23.
- Shelter rose 0.61% in April 2026, against an average monthly rise of 0.27% from January 2025. The reason is in Bowman and Brown, Monthly Labor Review (May 2026), on the shutdown's missing October 2025 rents.
- Real PCE rose at 4.2% annualized in 26Q3 in the November 25 second estimate (3.8% in the advance estimate). Real GDP: 4.3%. Data: `data/DPCERL1Q225SBEA.csv`, `data/A191RL1Q225SBEA.csv`.
- Initial jobless claims (seasonally adjusted, weekly) were 189,000 in the week ending November 21, 2026. The series begins in January 1967. Before 2026 the last week at or below 189,000 was the week ending September 6, 1969 (182,000); since then only the week ending July 18, 2026 (189,000) has matched it. Hence the article's "near their lowest since 1969". Data: `data/ICSA.csv`.
- The forecast: all items less energy must rise 3.0% or less annualized from July 2026 to January 2027. With July to October at 3.58%, that needs about 2.4% annualized over November to January.

## Quotations and prior work (each source read November 27, 2026)

VERIFIED means read in the source itself. ATTRIBUTED means the words appear in a press report of what someone said.

- **Heather Long**, chief economist, Navy Federal Credit Union, quoted by CNBC (Jeff Cox), November 25, 2026, https://www.cnbc.com/2026/11/25/pce-inflation-report-october-2026.html: "America's inflation problem is bigger than an energy shock." ATTRIBUTED. The same report has "the market fully pricing in a quarter percentage point interest rate hike" for December 8-9; the article's "the market was fully pricing" refers to this. The 3.3% year-over-year core PCE figure is BEA's (3.26%, above), not CNBC's.
- **Robin Brooks**, "The Fed Is Making a Terrible Mistake," Substack, November 17, 2026, https://robinjbrooks.substack.com/p/the-fed-is-making-a-terrible-mistake: "What matters is inflation once you take those supply shocks out." The same post notes that break-evens "have fallen sharply" as oil fell. He argued against hiking on November 13 ("The Case Against Fed Rate Hikes") and November 26 too. His gauge is defined in "Is US inflation picking up?", May 13, 2026, https://robinjbrooks.substack.com/p/is-us-inflation-picking-up: it "drops owners' equivalent rent (OER), healthcare (HC) and transportation (T)" from core services. VERIFIED.
- (Not cited in the article.) **Treasury Secretary Scott Bessent**, CNBC Squawk Box, November 13, 2026, CNBC's transcript excerpts, https://www.cnbc.com/2026/11/13/cnbc-excerpts-us-treasury-secretary-scott-bessent-speaks-with-cnbcs-squawk-box-today.html: "to hike too much into an energy supply shock when it's coming down." VERIFIED.
- **Michael Lebowitz**, "The Fed Risks Policy Error Fighting Oil Prices," Real Investment Advice, October 28, 2026, https://realinvestmentadvice.com/resources/blog/the-fed-risks-policy-error-fighting-oil-prices/: a version of core CPI that excludes airline fares, other intercity transportation (bus, rail and ship fares) and delivery services. VERIFIED.
- **Rufus Pollock**, "Energy accounts for almost all of the rise in US inflation since February, from 2.4% to 3.7%," DataHub blog, November 13, 2026, https://datahub.io/blog/us-inflation-components: everything except energy contributed 2.382 points to 12-month CPI inflation in February and 2.384 in September, "both rounding to 2.38." VERIFIED.
- **Matthew C. Klein**, "U.S. Inflation Not Getting (Much) Worse, or Better, but Consumers are Fine," The Overshoot, October 22, 2026, https://theovershoot.co/p/us-inflation-not-getting-much-worse: the pandemic "reset underlying inflation to be modestly faster than it was before," even before the tariffs, the data center boom and the war. VERIFIED (the free part of the post; the rest is for paying subscribers).
- (Not cited in the article.) **Fernando M. Martin**, "Between Headline and Core: Inflation Excluding Energy Goods," St. Louis Fed On the Economy, July 15, 2026, https://www.stlouisfed.org/on-the-economy/2026/jul/between-headline-core-inflation-excluding-energy-goods: a PCE index excluding only energy goods; the concurrent rise in core inflation "suggests that there may be other inflationary pressures at play." VERIFIED.
- (Not cited in the article.) **Oil as a tax**, March 2026: RIA Team, "Will Oil Prices Unleash A Wave Of Inflation?", Real Investment Advice, March 6, https://realinvestmentadvice.com/resources/blog/will-oil-prices-unleash-a-wave-of-inflation/ ("oil price spikes often act as a tax on consumers"); James Carter and Jack Smith, "Oil above $100: Inflation shock or growth trap?", W1M, March 30, https://www.w1m.com/insights/oil-at-100-inflation-shock-or-growth-trap/ ("higher energy prices act like a tax on consumers"). VERIFIED.
- **Ken Foster and Bernhard Dalheimer**, Purdue Agricultural Economics, "The Iran Conflict and Consumer Food Prices: A Broad but Lagged and Sticky Shock," March 31, 2026, https://ag.purdue.edu/commercialag/home/paer-article/the-iran-conflict-and-consumer-food-prices-a-broad-but-lagged-and-sticky-shock: "cost shocks take three to six months to fully reach grocery shelves." VERIFIED.
- **FMI, The Food Industry Association** (the article's "food-industry trade group"), statement by Andy Harig, November 10, 2026, https://www.fmi.org/newsroom/latest-news/view/2026/11/10/fmi-statement-on-october-2026-cpi-food-price-numbers: when fuel and diesel costs rise, "it can take months for them to show up in grocery prices," "which we are now witnessing." VERIFIED.
- **Chicago Fed President Austan Goolsbee**, CNBC interview, November 13, 2026, as reported by Reuters the same day (copies at https://www.devdiscourse.com/article/international/4006719-bessent-feds-goolsbee-divided-on-role-of-energy-shock-in-inflation and https://www.kitco.com/news/off-the-wire/2026-11-13/bessent-feds-goolsbee-divided-role-energy-shock-inflation): "Services inflation, which is probably not coming from tariffs or oil," "is one of the more troubling aspects"; and, of stalled progress in categories not driven by oil or tariffs, "That is not going away no matter what happens to the price of oil." ATTRIBUTED (verbatim in Reuters; CNBC's written stories do not carry these sentences).
- **FOMC minutes**, meeting of October 27-28, 2026, https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm: "Many participants viewed the AI buildout as a material source of inflation risk." VERIFIED.
- **Mark Bowman and Craig Brown**, "Counterfactual imputation approaches for the housing component of the October 2025 CPI," Monthly Labor Review, May 2026, https://www.bls.gov/opub/mlr/2026/article/counterfactual-imputation-approaches-for-the-housing-component-of-the-october-2025-cpi.htm: rents for October 2025 were missing, and the level "would be corrected" when the panel was collected again in April 2026. VERIFIED.

## Checks on publish day (December 3, 2026)

The latest FRED readings when the article went out at noon MST on December 3:

- Five-year breakeven: 2.19% on December 2. It has been below the pre-war 2.40% on every trading day since November 2.
- Five-year TIPS yield: 2.69% on December 1.
- Brent: $98.28 on December 1, $26.96 above the pre-war price. The article's "still about $20 above" is as of November 24 ($91.80); Brent rose after that date.
- Gasoline (EIA, weekly): $3.505 on November 30.
- October CPI: the index values for all items less energy (340.771) and core (339.900) are unchanged from the files used here.
- December hike pricing was not re-checked; the article cites CNBC on November 25.
