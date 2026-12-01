# Recent IPO Preview — Data Exploration & Visualization Demo

**IT Altitudes Inc. | Reproducible preview-only demonstration**

This example analyzes the actual 50-row IPO filing preview and regenerates the charts included in this repository. It is descriptive analytics—not a predictive ML model.

## Preview summary

- Records analyzed: 50
- Fields: 5
- Sample filing-date span: 2010-12-30 to 2026-10-23
- Industry groups: 8
- Most frequent sample groups: Services (19), Manufacturing (13)

![Filing records by year](ipo_filings_by_year.svg)

![Industry-group distribution](ipo_industry_group_distribution.svg)

## Jupyter Notebook

For an interactive walkthrough, open [IPO_S1_Preview_Exploration.ipynb](IPO_S1_Preview_Exploration.ipynb) in GitHub, Jupyter, or Google Colab. It loads the public preview CSV and runs structural checks, summaries, and charts.

## Run it

```bash
pip install -r requirements.txt
python ipo_preview_charts.py
```

The script reads `IPO_Dataset_50_Row_Buyer_Preview.csv` and creates two SVG charts, two PNG charts, and two CSV summary tables.

## Files

- `ipo_preview_charts.py` — reproducible chart-generation script
- `ipo_filings_by_year.svg` and `.png` — filing-year distribution in the sample
- `ipo_industry_group_distribution.svg` and `.png` — industry-group counts in the sample
- `ipo_preview_year_counts.csv` — annual preview counts
- `ipo_preview_industry_counts.csv` — industry-group preview counts

## Limitations

- Charts describe only the selected 50-row preview; they must not be interpreted as a representative time series or market-share view.
- The preview is not the complete 5,000-record buyer dataset.
- The demo does not predict IPO completion, listing performance, or investment outcomes.
- Verify filing details using the linked original SEC records.
