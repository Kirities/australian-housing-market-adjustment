# Price Dynamics and Supply Adjustment in Australian Housing

[简体中文](README.zh-CN.md)

## Turnover and the construction pipeline, 2018–2023

This research report examines why housing prices, property transfers and new construction followed different paths through Australia’s pandemic-era housing cycle. It reconstructs a national quarterly record from two historical Australian Bureau of Statistics releases and uses it to revisit the original study’s price–quantity calculations.

![Two panels show a transfer peak in 2021, a price rebound in 2023, and a surge in starts in mid-2021 while completions remained subdued.](figures/housing-cycle.svg)

- **The 2021 boom lifted prices and turnover.** Annual transfers reached 644,739, or 5.96 per 100 December dwellings, and the December mean dwelling price rose 24.1% from a year earlier.
- **The construction surge entered the pipeline first.** Seasonally adjusted starts hit 66,440 in the June 2021 quarter. Starts in 2021 exceeded completions by 49,879, compared with 1,802 in 2020.
- **The 2023 price rebound came with a much smaller recovery in trading.** The December mean dwelling price reached A$945,000. Transfers were up 0.8% from 2022 and down 20.2% from the 2021 peak. Annual completions were 20.1% below 2018.

The report traces these differences through financing conditions, household formation and build times. It also examines how buyer assistance, serviced land, construction capacity and housing quality affect affordability and well-being.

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
```

Data and figure attribution appear in the [report’s data notes](report.md#data-and-reproduction).
