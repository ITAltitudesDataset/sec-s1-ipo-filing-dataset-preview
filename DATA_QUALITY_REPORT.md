# Data Quality Report — 50-Row Preview

## Scope
This report covers only the supplied CSV, JSON, and Excel preview files. It does **not** validate the separate 5,000-record full dataset.

## Preview validation results

| Check | Result |
|---|---:|
| Data rows | 50 |
| Columns | 5 |
| Blank cells in CSV preview | 0 |
| Duplicate CIK values | 0 |
| Duplicate company names | 0 |
| Duplicate complete rows | 0 |
| Filing dates parsing successfully | 50 of 50 |
| SEC links beginning with https://www.sec.gov/ | 50 of 50 |
| CIK values represented as 10-character strings | 50 of 50 |
| CSV and JSON rows match exactly | Yes |
| Excel 50-Row Preview matches CSV rows | Yes |

**Sample filing-date span:** 2010-12-30 to 2026-10-23.

## Industry-group counts in the sample

| SEC Industry Group | Records |
|---|---:|
| Services | 19 |
| Manufacturing | 13 |
| Finance, Insurance & Real Estate | 6 |
| Retail Trade | 5 |
| Mining | 3 |
| Agriculture | 2 |
| Wholesale Trade | 1 |
| Transportation & Utilities | 1 |
| **Total** | **50** |

## Limitations
These checks establish basic structural completeness and cross-format consistency for this 50-row sample only. They do not confirm that every SEC URL remains live, that each industry assignment is correct against the original filing, or that the full 5,000-record dataset is free of missing values, duplicates, or errors.

The workbook states that 4,784 of 5,000 full-kit records (95.68%) have SEC SIC classifications. That is a publisher-supplied full-kit note, not independently recalculated in this preview validation.

## Validation date
2026-12-01
