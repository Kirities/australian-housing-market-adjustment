# Price Dynamics and Supply Adjustment in Australian Housing

[简体中文](report.zh-CN.md) · [Project overview](README.md)

**Turnover and the construction pipeline, 2018–2023**

## Abstract

This report traces the pandemic-era cycle across three margins of the Australian housing market: dwelling values, property turnover and construction. The analysis combines 24 quarters of Australian Bureau of Statistics (ABS) data with a replication of an earlier price–quantity exercise. In 2021, transfers reached 644,739 and starts exceeded completions by 49,879. The December mean dwelling price fell in 2022 and then recovered to A$945,000 in 2023, when turnover remained a fifth below its 2021 peak. Completions in 2023 were a fifth below 2018. The changing alignment of these series illustrates how financing conditions can reprice the existing stock while new housing moves through a multistage production process. This distinction also informs how buyer support, infrastructure, construction capacity and housing standards should be evaluated.

## Market chronology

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

**2018–2019.** Turnover stayed near 4.2 per 100 dwellings while construction slowed. Annual starts fell 21.9%, more than twice the percentage decline in completions, which still reflected work from earlier cohorts.

**2020–2021.** Transfers increased 37.1% from 2020 and the December mean dwelling price rose 24.1%. The RBA linked the broader expansion to low interest rates, housing support including HomeBuilder, and changes in preferences for space. In 2021 Q2, starts reached 66,440 while completions were 45,946. The 20,494 difference describes that quarter’s two flows. On a calendar-year basis the difference expanded from 1,802 in 2020 to 49,879 in 2021. [RBA, February 2022](https://www.rba.gov.au/publications/smp/2022/feb/domestic-economic-conditions.html) · [RBA, August 2022](https://www.rba.gov.au/publications/smp/2022/aug/domestic-economic-conditions.html)

**2022.** Transfers fell 20.8%, the December mean price declined 2.8%, and starts fell 20.3%. The cash rate target rose from 0.10% at the start of the year to 3.10% in December. Completions fell 3.0%. The faster reversal in starts is consistent with existing commitments carrying activity forward while new projects faced changed financing and cost conditions. [RBA cash rate history](https://www.rba.gov.au/statistics/cash-rate/) · [RBA, August 2022](https://www.rba.gov.au/publications/smp/2022/aug/domestic-economic-conditions.html)

**2023.** The December mean price rose 6.1%. Annual transfers gained 0.8%, and turnover per 100 dwellings slipped from 4.66 to 4.63 as the stock grew. Starts fell another 9.5%, and completions increased 1.0%. At year-end the cash rate target was 4.35%. The ABS 2022–23 migration release recorded a net gain of 518,000 people during that financial year. The rebound in population growth adds context for housing-service demand during the construction slowdown. [RBA cash rate history](https://www.rba.gov.au/statistics/cash-rate/) · [ABS, Overseas Migration, 2022–23](https://www.abs.gov.au/statistics/people/population/overseas-migration/2022-23-financial-year)

### Melbourne and Darwin

December-quarter established-house transfer medians show a contrast in levels and a shared cyclical turn. Melbourne rose from A$735,000 in 2018 to A$940,000 in 2021 before easing to A$864,000 in 2023. Darwin moved from A$510,000 to A$600,000 to A$587,300. In 2023 Q4 those medians summarize 14,293 established-house transfers in Melbourne and 332 in Darwin. The mix of homes sold can change these unstratified medians. Comparing the supply response across cities would require matching local construction by dwelling type with developable land, infrastructure and planning conditions. [ABS, Total Value of Dwellings, Table 2](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/total-value-dwellings/mar-quarter-2024)

## Microeconomic interpretation

Housing services, ownership transfers and new construction respond to different margins. Household formation creates demand for space. Employment and income affect budgets, while borrowing rates, deposits and lending standards shape access to ownership. Higher rents can make buying more attractive for households that qualify for financing and simultaneously make saving a deposit harder for renters. A buyer grant eases the deposit or purchase-cost constraint for eligible households. The division of its benefits between buyers and sellers depends on local supply conditions and buyer competition. [Saunders and Tulip, 2019](https://www.rba.gov.au/publications/rdp/2019/2019-01/)

The existing stock turns over as buyers and sellers agree on transactions. New supply requires land with infrastructure, approvals, funding, workers and materials. Approvals can become starts, and starts can become completions after construction. The net addition to the stock also includes removals and conversions. Materials costs, skilled labour availability and approval time can affect both project feasibility and the time to delivery. The 2021 starts surge and much smaller change in completions are consistent with this lagged adjustment mechanism. [Saunders and Tulip, construction appendix](https://www.rba.gov.au/publications/rdp/2019/2019-01/appendix-b.html) · [National Housing Supply and Affordability Council, 2024](https://nhsac.gov.au/sites/nhsac.gov.au/files/2024-05/state-of-the-housing-system-2024.pdf)

## Price–quantity audit

For each pair of endpoints, the analysis computes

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

## Affordability and housing quality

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

The [analysis script](analysis/reproduce.py) reads the [quarterly extract](data/abs-quarterly.csv) and source tables and rebuilds the results and figure. The extracts freeze published vintages because historical observations may be revised. The national data combine local markets and dwelling types. The results are a historical description and an arithmetic replication.

The ABS extracts, derived tables and figure are based on Australian Bureau of Statistics data, © Commonwealth of Australia, reused under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [ABS copyright and reuse terms](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer)
