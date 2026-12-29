#!/usr/bin/env python3
"""Sea level rise: two regression lines and the 2050 prediction.

    python3 sea_level_predictor.py            # writes sea_level_plot.png and prints the predictions

The freeCodeCamp Data Analysis project asks for one plot with two lines: a fit on
all the data since 1880, and a fit on the years from 2000 on, both extended to
2050. The numbers below come from the real NOAA/CSIRO series in
epa-sea-level.csv, not from a remembered answer.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent / "epa-sea-level.csv"
TARGET_YEAR = 2050


def load(path: Path = DATA) -> tuple[np.ndarray, np.ndarray]:
    """Return (years, sea level in inches) for the rows that carry a value."""
    years, levels = [], []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            value = row["CSIRO Adjusted Sea Level"].strip()
            if not value:
                continue
            years.append(int(row["Year"]))
            levels.append(float(value))
    return np.array(years), np.array(levels)


def fit(years: np.ndarray, levels: np.ndarray) -> tuple[float, float]:
    """Least-squares line: returns (slope, intercept) in inches per year."""
    slope, intercept = np.polyfit(years, levels, 1)
    return float(slope), float(intercept)


def predict(years: np.ndarray, levels: np.ndarray, target: int = TARGET_YEAR) -> float:
    slope, intercept = fit(years, levels)
    return round(slope * target + intercept, 2)


def predictions() -> dict:
    years, levels = load()
    recent = years >= 2000
    return {
        "first_year": int(years.min()),
        "last_year": int(years.max()),
        "rows": int(len(years)),
        "all_data_2050": predict(years, levels),
        "since_2000_2050": predict(years[recent], levels[recent]),
        "slope_all": round(fit(years, levels)[0], 4),
        "slope_since_2000": round(fit(years[recent], levels[recent])[0], 4),
    }


def plot(path: Path | None = None) -> Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    years, levels = load()
    recent = years >= 2000
    out = path or (Path(__file__).resolve().parent / "sea_level_plot.png")

    fig, axis = plt.subplots(figsize=(9, 5.5))
    axis.scatter(years, levels, s=10, color="#5b8cff", label="CSIRO adjusted sea level")
    for mask, colour, label in ((slice(None), "#e4572e", "fit on all years"), (recent, "#2fbf71", "fit from 2000")):
        slope, intercept = fit(years[mask], levels[mask])
        xs = np.arange(years[mask].min(), TARGET_YEAR + 1)
        axis.plot(xs, slope * xs + intercept, color=colour, linewidth=2, label=label)
    axis.axvline(TARGET_YEAR, color="#999", linestyle="--", linewidth=1)
    axis.set_xlabel("Year")
    axis.set_ylabel("Sea Level (inches)")
    axis.set_title("Rise in Sea Level")
    axis.legend()
    fig.tight_layout()
    fig.savefig(out, dpi=130)
    plt.close(fig)
    return out


def main() -> int:
    result = predictions()
    print(f"data: {result['rows']} rows, {result['first_year']}-{result['last_year']}")
    print(f"slope over all years: {result['slope_all']} in/year")
    print(f"slope since 2000:     {result['slope_since_2000']} in/year")
    print(f"prediction for {TARGET_YEAR}, fit on all years: {result['all_data_2050']} inches")
    print(f"prediction for {TARGET_YEAR}, fit from 2000:   {result['since_2000_2050']} inches")
    print(f"plot written to {plot().name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
