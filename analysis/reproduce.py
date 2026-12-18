"""Aggregate the ABS data, audit the source ratios, and render the figures."""

import csv
import math
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
YEARS = range(2018, 2024)
INK = "#17283c"
MUTED = "#47596e"
GRID = "#dce5ec"
BLUE = "#1c609e"
ORANGE = "#a84b08"
TEAL = "#14725c"


def read_rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return [{key: int(value) for key, value in row.items()} for row in csv.DictReader(stream)]


def write_rows(name, rows):
    with (ROOT / "results" / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def annualize(quarters):
    expected = [(year, quarter) for year in YEARS for quarter in (1, 2, 3, 4)]
    if [(row["year"], row["quarter"]) for row in quarters] != expected:
        raise ValueError("Expected one ordered row for each quarter of 2018–2023.")
    annual = []
    for year in YEARS:
        rows = [row for row in quarters if row["year"] == year]
        december = rows[-1]
        transfers = sum(row["established_house_transfers"] + row["attached_dwelling_transfers"] for row in rows)
        stock = december["dwelling_stock_count"]
        annual.append({
            "year": year,
            "dec_mean_price_aud": december["dwelling_stock_mean_price_aud"],
            "dec_dwelling_stock_count": stock,
            "transfers": transfers,
            "transfers_per_100_dec_dwellings": round(100 * transfers / stock, 4),
            "starts_sa_sum": sum(row["starts_sa"] for row in rows),
            "completions_sa_sum": sum(row["completions_sa"] for row in rows),
        })
    return annual


def endpoint_ratios(rows, source, price_key, quantity_keys):
    if [row["year"] for row in rows] != list(YEARS):
        raise ValueError("Expected an annual series covering 2018–2023.")
    pairs = [*zip(rows, rows[1:]), (rows[0], rows[-1])]
    result = []
    for start, end in pairs:
        price_start, price_end = start[price_key], end[price_key]
        for quantity_key in quantity_keys:
            quantity_start, quantity_end = start[quantity_key], end[quantity_key]
            base_dp = price_end / price_start - 1
            base_dq = quantity_end / quantity_start - 1
            mid_dp = 2 * (price_end - price_start) / (price_start + price_end)
            mid_dq = 2 * (quantity_end - quantity_start) / (quantity_start + quantity_end)
            log_dp = math.log(price_end / price_start)
            log_dq = math.log(quantity_end / quantity_start)
            result.append({
                "source": source,
                "start_year": start["year"],
                "end_year": end["year"],
                "quantity": quantity_key,
                "price_growth_pct": round(base_dp * 100, 4),
                "quantity_growth_pct": round(base_dq * 100, 4),
                "base_ratio": round(base_dq / base_dp, 6) if base_dp else "",
                "midpoint_ratio": round(mid_dq / mid_dp, 6) if mid_dp else "",
                "log_ratio": round(log_dq / log_dp, 6) if log_dp else "",
            })
    return result


def label(x, y, value, size=15, color=INK, anchor="start", weight=400):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>'
    )


def line(x1, y1, x2, y2, color, width=1, dash=""):
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="{width}" stroke-dasharray="{dash}"/>'
    )


def chart_panel(top, title, unit, ticks, xs, xlabels, series, reference=None):
    left, right, height = 87, 900, 208
    px = lambda x: left + (right - left) * x / (len(xs) - 1)
    lo, hi = min(ticks), max(ticks)
    py = lambda y: top + height * (hi - y) / (hi - lo)
    elements = [label(46, top - 36, title, 21, weight=700), label(46, top - 13, unit, 14, MUTED)]
    for tick in ticks:
        y = py(tick)
        elements.extend((line(left, y, right, y, GRID), label(left - 12, y + 5, tick, 13, MUTED, "end")))
    if reference is not None:
        elements.append(line(left, py(reference), right, py(reference), "#8d9eaf", 1, "4 4"))
    for x, caption in xlabels:
        elements.extend((
            line(px(x), top + height, px(x), top + height + 5, MUTED),
            label(px(x), top + height + 24, caption, 13, MUTED, "middle"),
        ))
    for i, (name, color, dash, values) in enumerate(series):
        points = " ".join(f"{px(x):.2f},{py(y):.2f}" for x, y in zip(xs, values))
        elements.append(
            f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3" '
            f'stroke-dasharray="{dash}" stroke-linejoin="round" stroke-linecap="round"/>'
        )
        elements.extend(
            f'<circle cx="{px(x):.2f}" cy="{py(y):.2f}" r="3" fill="white" stroke="{color}" stroke-width="2"/>'
            for x, y in zip(xs, values)
        )
        legend_x = 87 + i * 255
        legend_y = top + height + 53
        elements.extend((
            line(legend_x, legend_y - 5, legend_x + 30, legend_y - 5, color, 3, dash),
            label(legend_x + 40, legend_y, name, 14, INK),
        ))
    return elements


def render_figure(annual, quarters):
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="788" viewBox="0 0 960 788" role="img" aria-labelledby="title desc">',
        '<title id="title">Price dynamics and supply adjustment in Australian housing, 2018–2023</title>',
        '<desc id="desc">Dwelling prices and transfers peak in different years, while completions stay below 2018 levels. Quarterly starts surge in mid-2021 and then fall.</desc>',
        '<rect width="960" height="788" fill="#fff"/>',
        '<g font-family="system-ui, Segoe UI, Arial, sans-serif">',
        label(46, 54, "Price dynamics and supply adjustment", 33, weight=700),
        label(46, 82, "Australian housing, 2018–2023", 17, MUTED),
    ]
    indexed = [
        (name, color, dash, [100 * row[key] / annual[0][key] for row in annual])
        for key, name, color, dash in (
            ("dec_mean_price_aud", "December mean stock price", BLUE, ""),
            ("transfers", "Annual dwelling transfers", ORANGE, "8 5"),
            ("completions_sa_sum", "Annual completions (SA sum)", TEAL, "3 5"),
        )
    ]
    elements.extend(chart_panel(
        160, "A   Annual market indicators", "Index (2018 = 100)", range(70, 161, 15),
        range(len(annual)), list(enumerate(YEARS)), indexed, reference=100,
    ))
    elements.extend(chart_panel(
        488, "B   Quarterly construction pipeline", "Thousands of dwellings, seasonally adjusted",
        range(30, 71, 10), range(len(quarters)), [(4 * i, f"{year} Q1") for i, year in enumerate(YEARS)],
        [
            ("Dwelling commencements", BLUE, "", [row["starts_sa"] / 1000 for row in quarters]),
            ("Dwelling completions", TEAL, "3 5", [row["completions_sa"] / 1000 for row in quarters]),
        ],
    ))
    elements.extend((label(46, 773, "Based on Australian Bureau of Statistics data, March 2024 releases.", 13, MUTED), "</g></svg>"))
    (ROOT / "figures" / "housing-cycle.svg").write_text("\n".join(elements) + "\n", encoding="utf-8", newline="\n")


def turnover_changes(quarters):
    """Compare adjacent four-quarter windows, splitting the ratio symmetrically."""
    annualize(quarters)
    results = []
    for end in range(8, len(quarters) + 1):
        before, after = quarters[end-8:end-4], quarters[end-4:end]
        date = after[-1]
        for basis in ("end", "mean"):
            def denominator(window):
                stocks = [q["dwelling_stock_count"] for q in window]
                return stocks[-1] if basis == "end" else sum(stocks) / 4

            a, b = denominator(before), denominator(after)
            if min(a, b) <= 0:
                raise ValueError("Stock must be positive")
            row = {"through": f"{date['year']}Q{date['quarter']}", "basis": basis}
            previous = current = 0
            for kind in ("established_house", "attached_dwelling"):
                old, new = (sum(q[kind + "_transfers"] for q in w) for w in (before, after))
                previous += old
                current += new
                row[kind + "_change"] = new - old
                row[kind + "_pp"] = round(50 * (new - old) * (1/a + 1/b), 7)
            row["stock_pp"] = round(50 * (previous + current) * (1/b - 1/a), 7)
            row["turnover_change_pp"] = round(100 * (current/b - previous/a), 7)
            results.append(row)
    return results


def render_turnover(rows):
    sample = [r for r in rows if r["basis"] == "end"]
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="480" viewBox="0 0 960 480" role="img">',
        '<title>Annual change in Australian housing turnover by component</title>',
        '<rect width="960" height="480" fill="white"/>',
        '<g font-family="system-ui, Segoe UI, Arial, sans-serif">',
        label(46, 52, "The composition of turnover growth", 31, weight=700),
    ]
    elements.extend(chart_panel(
        142, "Four-quarter transfers per 100 dwellings", "Change from a year earlier, by quarter ending",
        [-2, -1, 0, 1, 2], range(len(sample)),
        [(i, r["through"]) for i, r in enumerate(sample) if i % 4 == 0],
        [(name, color, dash, [r[key + "_pp"] for r in sample])
         for key, name, color, dash in (
             ("established_house", "Established houses", BLUE, ""),
             ("attached_dwelling", "Attached dwellings", ORANGE, "8 5"),
             ("stock", "Stock denominator", TEAL, "3 5"))], reference=0))
    elements.extend([label(46, 453, "ABS, March 2024 vintage. Components sum to the change in turnover using closing stock.", 15, MUTED), "</g></svg>"])
    (ROOT / "figures" / "turnover.svg").write_text("\n".join(elements) + "\n", encoding="utf8", newline="\n")


def main():
    quarters = read_rows("abs-quarterly.csv")
    annual = annualize(quarters)
    original = read_rows("source-tables.csv")
    for name in ("results", "figures"):
        (ROOT / name).mkdir(exist_ok=True)
    write_rows("annual-indicators.csv", annual)
    write_rows("endpoint-ratios.csv", [
        *endpoint_ratios(original, "source_tables", "reported_price", ("reported_transaction_volume", "reported_production")),
        *endpoint_ratios(annual, "abs", "dec_mean_price_aud", ("transfers", "completions_sa_sum")),
    ])
    changes = turnover_changes(quarters)
    write_rows('turnover.csv', changes)
    render_turnover(changes)
    render_figure(annual, quarters)


if __name__ == "__main__":
    main()
