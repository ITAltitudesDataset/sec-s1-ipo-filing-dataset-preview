# Preview Charts & Visual Interpretation

These visuals summarize only the 50-row public preview, not the full 5,000-record buyer dataset.

## Filing records by year

![Filing records by year](ipo_filings_by_year.svg)

The sample contains 26 records dated in 2026 and fewer examples in each earlier year. This distribution reflects the way the small preview sample was assembled; it is not a measure of total annual SEC S-1 filing activity.

## Records by SEC Industry Group

![Industry-group distribution](ipo_industry_group_distribution.svg)

Sample counts:
- Services: 19
- Manufacturing: 13
- Finance, Insurance & Real Estate: 6
- Retail Trade: 5
- Mining: 3
- Agriculture: 2
- Wholesale Trade: 1
- Transportation & Utilities: 1

## Reproduce

Run `python ipo_preview_charts.py` after installing `requirements.txt`. The script reads the public CSV preview and regenerates the SVG charts and summary CSV files.

## Interpretation boundaries

- Sample size is 50 records.
- The preview is selected and not statistically representative of all SEC filings.
- Industry labels are used as supplied; they have not been independently reclassified here.
- These charts do not indicate IPO completion, offering success, investment performance, or market share.
