# Price Dynamics and Supply Adjustment in Australian Housing

[简体中文](README.zh-CN.md)

## Turnover and the construction pipeline, 2018–2023

By the end of 2023, Australia’s mean dwelling value had surpassed its 2021 level, even as property turnover and new construction starts remained well below their 2021 highs. This report reconstructs 24 quarters from Australian Bureau of Statistics (ABS) releases to examine how that gap emerged and what it reveals about housing market adjustment.

![Two panels show a transfer peak in 2021, a price rebound in 2023, and a surge in starts in mid-2021 while completions remained subdued.](figures/housing-cycle.svg)

- **Prices recovered faster than trading.** The December 2023 mean reached A$945,000, 3.1% above December 2021. Annual transfers were still 20.2% below 2021, and turnover fell from 5.96 to 4.63 transfers per 100 dwellings over those two years.
- **The 2021 construction surge was concentrated in starts.** Quarterly starts reached 66,440 in the June quarter. Over the full year, starts exceeded completions by 49,879 dwellings.
- **By 2023, new projects had slowed while earlier projects were still being delivered.** Starts were 27.8% below 2021. Completions edged up 1.0% from 2022, while remaining 20.1% below 2018.

The report connects the chronology to financing conditions, household formation and construction delays. It then revisits the original price–quantity calculations and shows why affordability policy needs to track access to housing and actual delivery alongside prices.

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
