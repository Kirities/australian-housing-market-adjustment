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
