# Price Dynamics and Supply Adjustment in Australian Housing

*Turnover, dwelling values and the construction pipeline, 2018–2023*

[简体中文](README.zh-CN.md) · [Full report](report.md) · [Python analysis](analysis/reproduce.py)

Australia’s housing market moves on three different schedules. Sales respond to financing conditions, valuations reflect the entire dwelling stock, and completions depend on projects started several quarters earlier. This study aligns 24 quarters of national data and separates changes in trading activity from growth in the housing stock.

![4.63 transfers per 100 dwellings in 2023](overview.svg)

[Figure data](results/annual-indicators.csv) · [Figure code](tools/render_overview.py)

## Market activity and construction

In 2023 Australia recorded 3,961 more housing transfers than in 2022, yet turnover fell slightly. The housing stock grew faster than the number of sales. Over the same year the mean value of a dwelling rose 6.1%, and builders completed 10,192 more homes than they started.

![Two panels show a transfer peak in 2021, a price rebound in 2023, and a surge in starts in mid-2021 while completions remained subdued.](figures/housing-cycle.svg)

- **Prices recovered faster than trading.** The December 2023 mean reached A$945,000, 3.1% above December 2021. Annual transfers were still 20.2% below 2021, and turnover fell from 5.96 to 4.63 transfers per 100 dwellings over those two years.
- **The 2021 construction surge was concentrated in starts.** Quarterly starts reached 66,440 in the June quarter. Over the full year, starts exceeded completions by 49,879 dwellings.
- **The gap reversed in 2023.** Builders started 165,132 dwellings and completed 175,324. Compared with 2022, starts fell 9.5% while completions rose 1.0%.

The [report](report.md) tracks these changes over 24 quarters of Australian Bureau of Statistics (ABS) data. It also examines why two measures of transaction volume give opposite signs for the 2021–2022 price–quantity ratio.

The [rolling decomposition](results/turnover.csv) separates changes in established-house and attached-dwelling transfers from growth in housing stock. In 2023 the two segments moved in opposite directions. Turnover fell by 0.029 transfers per 100 dwellings using December stock and 0.030 using average quarterly stock. [View the components](figures/turnover.svg)

### A measure of time gained

A development that delivers a hundred homes one quarter early provides a hundred additional dwelling-quarters of potential use, even if both schedules finish with exactly the same number of units. The paper applies this distinction to the assessment of construction delays. Comparing occupied homes at a fixed date measures the lasting difference in availability. Summing the quarterly differences also captures the value of earlier access for families who would otherwise have had to extend a lease or remain in temporary accommodation.

## Within-year contributions to annual growth

A comparison of the same quarters a year apart reveals a reversal within 2023. In March, transfers were down 27,257. The following quarter narrowed the loss by recording a smaller year-on-year decline of 7,675. By September the market had begun to recover, with 15,683 more transactions than a year earlier. The final quarter supplied another 23,210. The increase for the year therefore depended on a strong second half and a relatively low base at the end of 2022. Even after the recovery, the December quarter recorded 31,993 fewer transactions than in the corresponding quarter of 2021.

The sequence also changes the interpretation of demand for different forms of housing. Attached dwellings led the annual gain, but established houses accounted for 11,427 of the extra transactions in the final quarter, almost half the increase. A prospective buyer looking at the annual totals might reasonably infer that activity in the established market was still contracting at year end. The quarterly observations place most of the weakness early in the year. In the [ABS extract](data/abs-quarterly.csv), the two markets had both moved above their year-earlier counts by September.

## Transaction volume at constant turnover

Australia added 154,400 dwellings to its measured stock between the final quarters of 2022 and 2023. If each additional hundred dwellings had generated the previous national average of about 4.66 annual transactions, total transfers would have grown by roughly 7,190. The observed increase covered about 55% of that amount. A shortfall of about 3,229 sales relative to this benchmark is small compared with the 133,937 transactions lost in 2022. The earlier contraction accounts for most of the distance from the boom.

This calculation gives equal weight to a dwelling entering the stock in December and one available throughout the year. Using the average of quarterly stocks allows for their different exposure to the market. The near agreement of the two estimates makes it useful to turn to the regional and tenure composition of the stock. A new rental development kept under one owner could house many households with few individual transfers. A neighbourhood of established owner-occupied dwellings could generate many sales through moves within the existing stock. Either pattern can change the national rate without changing the ease of finding a rental home in the other market.

## The legacy of the building surge

The flow of work entering construction exceeded completions by 49,879 dwellings in 2021 and another 8,849 in 2022. The reversal in 2023 absorbed about a sixth of the combined excess. Across these three years, builders started 48,536 more dwellings than they completed. Tracking the sequence helps distinguish a recent slowdown in commitments from the accumulated work that may still be available to sustain delivery. Measuring the actual unfinished inventory would also require a starting balance and information on projects leaving construction before completion.

The corresponding 2019 episode offers a useful comparison. That year completions exceeded starts by 27,348 and more than 200,000 homes were completed. By 2023 the market again delivered more units than it started, this time at an annual pace of just over 175,000 completions. A negative balance can arise during a period of high output or as both flows fall to relatively low levels. For planning schools, utilities and transport, the level and location of delivery matter alongside the direction of change in the pipeline.

## From national indicators to local decisions

For a housing authority assessing buyer assistance, the most informative comparison would follow eligible households through loan approval, purchase and occupancy. Higher counts alone could capture purchases brought forward from the following year. For an authority financing utility connections, the corresponding evidence would link individual sites to approval, connection, start and completion dates. This would show whether an earlier connection advances the date a household can move in or merely shifts waiting time to another stage of construction.

The [price and quantity comparisons](results/endpoint-ratios.csv) explain why these questions require different evidence. Changing the growth formula alters the magnitude of a ratio. Changing the transaction series reverses its sign in 2022. Substituting completions changes the underlying economic question again, because the homes delivered during a downturn may have been financed under very different conditions. The paper follows these distinctions through the original annual tables and the quarterly official series.

## Read and reproduce

| Material | Contents |
| --- | --- |
| [Research report](report.md) | Market chronology, microeconomic framework, price–quantity audit and policy analysis |
| [ABS quarterly data](data/abs-quarterly.csv) | 24 quarters of prices, stock, national transfer totals, starts and completions |
| [Source tables](data/source-tables.csv) | Six annual observations transcribed for the calculation audit |
| [Annual indicators](results/annual-indicators.csv) and [endpoint ratios](results/endpoint-ratios.csv) | Computed results and sensitivity to the choice of percentage-change formula |

Run with Python 3.10 or later from the repository root. The script uses the standard library and the bundled CSV inputs.

```sh
python analysis/reproduce.py
python -m unittest discover -s tests -v
```

Data and figure attribution appear in the [report’s data notes](report.md#data-and-reproduction).

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
