# Price Dynamics and Supply Adjustment in Australian Housing

*Turnover, dwelling values and the construction pipeline, 2018–2023*

[简体中文](report.zh-CN.md) · [Project overview](README.md)

**Keywords**  Housing turnover · Stock–flow analysis · Construction lags

## Abstract

By December 2023 the mean value of an Australian dwelling had reached A$945,000, 3.1% above December 2021. Annual transfers were down 20.2% and starts were down 27.8% over the same interval. Construction followed a different timetable. In 2021 builders started 49,879 more dwellings than they completed. In 2023 completions exceeded starts by 10,192. Across 24 quarters of Australian Bureau of Statistics (ABS) data, the timing of this reversal helps explain why starts alone give an incomplete picture of the housing available to households. A decomposition of trading activity shows that attached dwellings accounted for all the net increase in transfers in 2023. The small decline in turnover survives a change in the stock denominator.

## Dwelling values, market turnover and construction starts

![Annual indices show the different paths of prices, transfers and completions. Quarterly starts surge in mid-2021 and then retreat, while completions change more gradually.](figures/housing-cycle.svg)

**Figure 1.** Panel A indexes each series to its own 2018 level. Panel B shows national quarterly construction flows. Annual construction figures sum four seasonally adjusted quarterly observations. Based on Australian Bureau of Statistics data. [Quarterly data](data/abs-quarterly.csv) · [Annual results](results/annual-indicators.csv)

| Calendar year | December mean stock price (A$) | Transfers | Transfers per 100 December dwellings | Starts (SA sum) | Completions (SA sum) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2018 | 661,400 | 432,340 | 4.21 | 224,454 | 219,475 |
| 2019 | 686,800 | 434,412 | 4.16 | 175,370 | 202,718 |
| 2020 | 738,900 | 470,264 | 4.43 | 183,701 | 181,899 |
| 2021 | 916,800 | 644,739 | 5.96 | 228,777 | 178,898 |
| 2022 | 891,000 | 510,802 | 4.66 | 182,406 | 173,557 |
| 2023 | 945,000 | 514,763 | 4.63 | 165,132 | 175,324 |

The divergence opened in 2022. Annual transfers fell 20.8%, the December mean price declined 2.8%, and starts fell 20.3%. Completions fell by a smaller 3.0%, reflecting work already in progress. The cash rate target rose from 0.10% at the start of the year to 3.10% in December, changing financing conditions for households and developers. [RBA cash rate history](https://www.rba.gov.au/statistics/cash-rate/) · [RBA, August 2022](https://www.rba.gov.au/publications/smp/2022/aug/domestic-economic-conditions.html)

In 2023, the December mean price rose 6.1% and transfers gained just 0.8%. The stock grew fast enough for turnover per 100 dwellings to slip from 4.66 to 4.63, compared with 5.96 in 2021. Annual starts fell another 9.5% while completions rose 1.0%. High borrowing costs and renewed population growth formed the backdrop to the rebound. The year-end cash rate target was 4.35%, and the ABS recorded net overseas migration of 518,000 people in the 2022–23 financial year. These developments operated on different margins. Borrowing costs affect purchase budgets and project finance, while new households add to demand for a place to live across tenures. [RBA cash rate history](https://www.rba.gov.au/statistics/cash-rate/) · [ABS, Overseas Migration, 2022–23](https://www.abs.gov.au/statistics/people/population/overseas-migration/2022-23-financial-year)

### Construction activity in 2021

Starts had already weakened before the pandemic. In 2019 they fell 21.9% while turnover held near 4.2 transfers per 100 dwellings. The 2021 boom accelerated the recovery in starts and lifted trading. Transfers reached 644,739, up 37.1% from 2020, and the December mean price rose 24.1%. The RBA linked this expansion to low interest rates, support including HomeBuilder, and changing preferences for space. [RBA, February 2022](https://www.rba.gov.au/publications/smp/2022/feb/domestic-economic-conditions.html) · [RBA, August 2022](https://www.rba.gov.au/publications/smp/2022/aug/domestic-economic-conditions.html)

Starts surged while completions changed little. In the June 2021 quarter, 66,440 dwellings started construction and 45,946 were completed, a gap of 20,494. The annual gap grew from 1,802 in 2020 to 49,879 in 2021. As starts subsequently fell, completions held much steadier. By 2023, starts were 27.8% below their 2021 level while completions were 2.0% lower. Yet annual completions in 2023 were still 20.1% below 2018. The timing illustrates how earlier building commitments can sustain completions after the flow of new projects weakens.

### The national rebound and two city markets

In Melbourne and Darwin, December-quarter sale medians for established houses were still below their 2021 levels in 2023. Melbourne rose from A$735,000 in 2018 to A$940,000 in 2021 before easing to A$864,000 in 2023. Darwin moved from A$510,000 to A$600,000 to A$587,300. In 2023 Q4 those medians summarize 14,293 established-house transfers in Melbourne and 332 in Darwin. These unstratified medians reflect the mix of homes sold, while the national measure values the broader dwelling stock. Comparing the supply response across cities would require matching local construction by dwelling type with developable land, infrastructure and planning conditions. [ABS, Total Value of Dwellings, Table 2](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/mar-quarter-2024)

## Housing transfers by dwelling type

A transfer count measures market activity. Dividing by stock asks how frequently a dwelling changes hands on average, allowing for repeated sales. The distinction becomes material when trading is nearly flat. In 2023 established-house transfers fell by 8,122 and attached-dwelling transfers increased by 12,083. The aggregate increase concealed opposite movements in the two segments.

For each quarter from 2019 Q4 onward, compare the latest four quarters (1) with the preceding four (0). Write $T=H+A$ for transfers of established houses and attached dwellings combined, $S$ for closing stock and $R=100T/S$. Averaging the two possible orders of updating counts and reciprocal stock gives an exact decomposition.

$$
\Delta R =
50(\Delta H+\Delta A)(1/S_0+1/S_1)
+50(T_0+T_1)(1/S_1-1/S_0).
$$

The first term assigns each segment the same average reciprocal stock. The second assigns stock growth the average transfer count. This splits the interaction equally and avoids choosing a base year for the weights. Each component is measured in annual transfers per 100 dwellings. Segment contributions use national stock throughout, so a larger contribution could reflect a larger segment or faster trading within it.

![Annual contributions reverse sharply in 2022. By late 2023 attached dwellings contribute positively while houses and stock growth contribute negatively.](figures/turnover.svg)

**Figure 2.** Components of the annual change in turnover. Adjacent estimates share observations. The 17 endpoints describe timing and cannot be treated as independent replications. [All windows and denominators](results/turnover.csv)

| Year ending December | Houses | Attached | Stock | Net | Net using mean quarterly stock |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2021 | +0.945 | +0.683 | −0.093 | +1.535 | +1.542 |
| 2022 | −0.822 | −0.408 | −0.076 | −1.305 | −1.318 |
| 2023 | −0.074 | +0.109 | −0.065 | −0.029 | −0.030 |

Values are rounded independently. In 2022 both segments contracted. In 2023 the combined count contribution recovered to +0.036 per 100 dwellings, too little to offset the denominator effect. Using the arithmetic mean of four quarter-end stocks approximates exposure during each year and leaves the result almost unchanged. Timing matters more. Through September 2023 the annual decline still reached 0.744 per 100. The near recovery visible in December therefore depends on the final quarter entering the window.

At the 2022 turnover rate, the extra 154,400 dwellings would have required about 7,190 additional transfers to maintain turnover in 2023. This accounting benchmark holds trading intensity constant. It says nothing about how many households were seeking homes or whether newly completed homes traded.

### A constant-turnover benchmark

Applying the 2022 turnover rate to the 2023 housing stock gives a benchmark of roughly 517,992 transfers (510,802 × 11,123,400 / 10,969,000). Actual transfers reached 514,763, about 3,229 below that benchmark. Holding turnover steady would have required roughly 7,190 additional transfers over the prior year, of which the market delivered 3,961. This comparison translates a change of just 0.029 transfers per 100 dwellings into the number of transactions needed to keep pace with stock growth. [Underlying estimates](results/annual-indicators.csv)

## Adjustment in prices, turnover and housing delivery

**Values and transfers.** Stock valuations can change as financing conditions, rents and expectations shift. A transfer occurs when a willing seller and a buyer who can fund the purchase agree on a price. Household formation adds demand for housing services. How much of that demand results in purchases depends on tenure choices, incomes, deposits and credit conditions. Higher rents can make buying more attractive for households with financing while making it harder for other renters to save a deposit. [Saunders and Tulip, 2019](https://www.rba.gov.au/publications/rdp/2019/2019-01/)

**Starts and completions.** New projects require serviced land, approvals, funding, workers and materials. Costs and approval times affect whether projects go ahead, and construction schedules determine when starts become completions. The net addition to the stock also reflects demolitions and conversions. The 2021–2023 sequence is consistent with a lag between the decision to build and delivery, leaving current starts and completions exposed to different sets of conditions. [Saunders and Tulip, construction appendix](https://www.rba.gov.au/publications/rdp/2019/2019-01/appendix-b.html) · [National Housing Supply and Affordability Council, 2024](https://nhsac.gov.au/sites/nhsac.gov.au/files/2024-05/state-of-the-housing-system-2024.pdf)

## Interpretation of price–quantity ratios

The 2021–2022 transfer result illustrates how much the interpretation depends on the quantity series. With the original table, lower prices coincide with higher reported transaction volume. In the ABS data, prices and transfers both fell. To compare the original and official observations across all intervals, the analysis computes

$$
R_{a,b} = \frac{g(Q_a,Q_b)}{g(P_a,P_b)}.
$$

Here $P$ is the price measure and $Q$ is the quantity of interest. The function $g(x_a,x_b)$ is evaluated as base-year growth $x_b/x_a-1$, midpoint growth $2(x_b-x_a)/(x_a+x_b)$ and log growth $\ln(x_b/x_a)$. The ratios summarize joint movements. A small price movement in the denominator can produce a large ratio.

| Quantity and source | Period | Base-year | Midpoint | Log |
| --- | --- | ---: | ---: | ---: |
| Original reported transaction volume | 2021–2022 | −1.96 | −1.88 | −1.88 |
| ABS transfers | 2021–2022 | +7.38 | +8.12 | +8.16 |
| Original reported production | 2021–2022 | +1.14 | +1.15 | +1.15 |
| ABS completions | 2021–2022 | +1.06 | +1.06 | +1.06 |
| Original reported transaction volume | 2018–2023 | +0.28 | +0.32 | +0.32 |
| ABS transfers | 2018–2023 | +0.44 | +0.49 | +0.49 |
| Original reported production | 2018–2023 | −0.47 | −0.64 | −0.63 |
| ABS completions | 2018–2023 | −0.47 | −0.63 | −0.63 |

The source’s 2021–2022 transaction ratio of −1.81 differs from all three calculations using its tabulated values. Its production table shows a fall of 5,592 units over the same interval. For 2022–2023, the source gives −0.09 for transactions and the three recalculations range from −0.82 to −0.78 at two decimal places. The 2018–2023 production ratio of −0.47 is consistent with the base-year convention, while the source transaction ratio of +0.32 is consistent with midpoint and log changes at two decimal places. With the ABS transfer data, the 2021–2022 ratio changes sign under every formula because official transfer counts fell. The [full result table](results/endpoint-ratios.csv) covers every consecutive year and the full window.

To see what would identify a structural elasticity, write a stylized single-market demand and supply model in logs:

$$
q_t = \alpha - \eta p_t + u_t,\qquad
q_t = \beta + \varepsilon p_t + v_t,
\qquad \eta,\varepsilon>0.
$$

Here $q_t$ denotes a common equilibrium quantity, $p_t$ the corresponding market price, and $u_t$ and $v_t$ shifts in demand and supply. The observed log change ratio is both $-\eta + \Delta u/\Delta p$ and $\varepsilon + \Delta v/\Delta p$. A movement along one curve requires identifying variation that holds that curve’s shifters fixed. The Australian indicators here describe different margins. A structural design would need a geographically and economically matched price and quantity, independently identified variation, and explicit modelling of construction lags. Comparing two endpoints five years apart adds elapsed time. A long-run elasticity would describe the adjustment to an identified shock over a specified horizon. [Saunders and Tulip, 2019](https://www.rba.gov.au/publications/rdp/2019/2019-01/)

## Policy implications for affordability and housing delivery

The findings point to three outcomes worth tracking together: who can secure a home, how quickly new dwellings reach the market, and what quality of housing households receive. Each calls for a different outcome measure.

- **Buyer assistance.** Judge grants and transaction concessions by their effect on entry into ownership and the distribution of benefits. Estimate price pass-through in eligible and comparable segments and track deposit burdens and purchase timing.
- **Serviced land and construction capacity.** Coordinate zoning and approval changes with transport, utility connections, workforce capacity and social or affordable housing delivery. Track time from approval to completion, delivery cost and the number of dwellings actually occupied.
- **Materials and standards.** Evaluate domestic or recycled substitutes on delivered cost, availability, compliance and life-cycle performance. Procurement pilots can track whether validated alternatives reduce disruption or improve dwelling quality.
- **Investor measures.** Examine transaction taxes, disclosure rules or tools targeting rapid resales jointly with rental availability, rents and new investment. Changes in ownership composition can affect both first-time buyers and renters.

Adequate, safe and affordable housing is directly addressed under UN Sustainable Development Goal 11.1. The health connection runs through crowding, indoor temperatures, injury hazards and accessibility, as described by the World Health Organization. Evaluating contributions to SDG 3 calls for household indicators such as housing cost burden, crowding, thermal conditions and residential stability alongside market indicators. [UN Goal 11](https://sdgs.un.org/goals/goal11) · [UN Goal 3](https://sdgs.un.org/goals/goal3) · [WHO Housing and Health Guidelines, 2018](https://www.who.int/publications/i/item/9789241550376)

## Data and reproduction

- **Prices and housing stock.** ABS *Total Value of Dwellings*, March Quarter 2024, Table 1, series `A83728647F` and `A83728645A`. The national stock mean (nominal A$) is a valuation of the dwelling stock per dwelling. The year-end level uses the December quarter. The extract converts series reported in thousands to dollars and dwelling counts. [Release and tables](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/mar-quarter-2024) · [ABS methodology](https://www.abs.gov.au/methodologies/total-value-dwellings-methodology/mar-quarter-2024)
- **Transfers.** The same release, Table 2, sheet `Data1`, columns `AF:AT` for established-house counts and `AU:BI` for attached-dwelling counts. Each quarterly total is the sum over the 15 published regions per type. Annual turnover is the calendar-year count per 100 December dwellings. The Melbourne and Darwin checks use `A83728549A`, `A83728569K`, `A83728547W` and `A83728567F`. [Release and tables](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/mar-quarter-2024)
- **Construction.** ABS *Building Activity, Australia*, March 2024, seasonally adjusted series in the national total-dwelling commencement and completion chart tables. Annual figures sum four quarterly values. Starts minus completions compares flows from different cohorts and serves as a pipeline indicator. [Release and chart tables](https://www.abs.gov.au/statistics/industry/building-and-construction/building-activity-australia/mar-2024)
- **Original input.** The [source-table extract](data/source-tables.csv) transcribes Tables 1 and 3 (original report pages 2 and 9), with published ratios compared against Tables 5 and 8 and the long-window text. The source labels the price as USD. Its first five observations exactly match the fixed-vintage ABS December stock means in AUD, and the source gives no conversion method. The final price differs from the fixed-vintage series. The transaction and production definitions are undocumented at the series level. They are retained as reported inputs for the audit. The source’s transaction volumes are roughly an order of magnitude above the ABS totals.

The [analysis script](analysis/reproduce.py) reads the [quarterly extract](data/abs-quarterly.csv) and source tables and rebuilds the results and figures. The extracts freeze published vintages because historical observations may be revised. The national data combine local markets and dwelling types. The results are a historical description and an arithmetic replication.

The ABS extracts, derived tables and figures are based on Australian Bureau of Statistics data, © Commonwealth of Australia, reused under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [ABS copyright and reuse terms](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer)

## Checks against the original releases

All 144 entries for 2018 Q1 through 2023 Q4 (24 quarters × six measures) agree with the ABS vintages above. On Table 1's Data1 sheet, multiply columns AK and AT by 1,000. Sum the two regional blocks in Table 2 separately each quarter. In the Building Activity charts the adjusted column follows trend for starts and precedes trend for completions. Table 2 also confirms all six Melbourne and Darwin medians and both final-quarter transfer counts quoted above.

The 18 original-table entries support arithmetic replication only. The underlying manuscript and series were unavailable for independent comparison. The 2023 input price is 949,400 against A$945,000 in this ABS vintage. With different currency labels, the numerical gap of 4,400 cannot be attributed to exchange rates or revisions.

RBA records confirm December targets of 0.10%, 3.10% and 4.35% in 2021, 2022 and 2023. The migration figure of 518,000 uses the cited ABS financial-year release. The two RBA statements provide market context. Trent Saunders and Peter Tulip, *A Model of the Australian Housing Market* (RBA Research Discussion Paper 2019-01, Appendix B), describe construction lags. The Council's 2024 report (PDF page 35) discusses financing costs. Neither supplies coefficients for the ratios. UN target 11.1, Goal 3 and the WHO guidelines frame the housing and health discussion. No health outcomes were measured.
