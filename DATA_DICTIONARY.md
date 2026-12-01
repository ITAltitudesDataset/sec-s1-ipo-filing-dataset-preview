# Data Dictionary — 50-Row Preview

The preview contains 50 records and five columns. Field names below match the supplied CSV, JSON, and Excel preview files.

| Field | Description | Format / notes |
|---|---|---|
| Company Name | Company or issuer name as represented in the filing reference record. | Text |
| Filing Date | Filing date associated with the record. | YYYY-MM-DD |
| CIK | SEC Central Index Key identifying the registrant. | Text identifier; preserve leading zeros. Do not convert to a number. |
| SEC Industry Group | Broad industry-group label included in the preview. | Text category. Sample categories include Manufacturing, Services, Finance, Insurance & Real Estate, Retail Trade, Mining, Agriculture, Wholesale Trade, and Transportation & Utilities. |
| Official SEC Filing Link | Link to the corresponding SEC EDGAR filing resource. | URL; consult the original filing for source verification. |

## Full-kit fields
The supplied workbook's START HERE sheet states that the full kit includes accession numbers and SEC SIC codes and descriptions where available. Those fields are not part of the five-column preview and are not defined in this preview dictionary.

## Usage notes
- Preserve CIK values as strings so leading zeroes are not lost.
- Parse Filing Date as a date using YYYY-MM-DD.
- Treat SEC Industry Group as a categorical label, not a numeric measure.
- Review the original SEC filing before relying on a record.
