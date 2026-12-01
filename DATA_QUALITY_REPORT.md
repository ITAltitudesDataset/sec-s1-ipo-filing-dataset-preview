# Data Quality Report

## Report status

**Documentation status: preliminary.** This report records the dataset scope supplied by IT Altitudes Inc.; it is not a completed statistical validation report.

## Published dataset parameters

| Check | Current documented value | Status |
|---|---:|---|
| Curated record count | 5,000 | Publisher-supplied |
| Coverage period | January 2010 – October 2026 | Publisher-supplied |
| Preview size | 50 rows | Publisher-supplied |
| Field-level completeness | Not provided | Pending validation |
| Duplicate-record rate | Not provided | Pending validation |
| Date validity checks | Not provided | Pending validation |
| SEC accession / filing identifier uniqueness | Not provided | Pending validation |
| Source-record reconciliation | Not provided | Pending validation |

## What this report does and does not establish

The record count and date range above are product specifications. They should not be interpreted as evidence that every record has been independently reconciled to an original SEC filing, that every field is complete, or that the dataset contains no duplicates or errors.

No percentages, pass rates, or error counts are stated because a dataset file and reproducible validation results have not yet been provided for this report.

## Recommended validation before release

When the final dataset files are available, document and run at least:
1. Total row count and column count by file.
2. Duplicate checks using a stable filing identifier, where available.
3. Missing-value counts and percentages for every field.
4. Date parsing and coverage-boundary checks.
5. Identifier format checks and invalid-value counts.
6. Cross-format row and value consistency checks (Excel, CSV, and JSON, if supplied).
7. A sample of records checked against original SEC filing records.

Update this report with actual measured results, date of execution, and the validation method. Do not mark checks as passed until results have been produced.
