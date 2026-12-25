# Excel Data Consolidation & Validation

![Proposed solution architecture](../../assets/excel-data-consolidation-architecture.png)

## Business Scenario

Regional teams often deliver order workbooks with inconsistent headings. The proposed desktop flow consolidates approved workbooks into a consistent operations dataset, without modifying original files. The offline implementation reads the two actual XLSX input fixtures.

## Reference Business Rules

- Only configured source filenames, worksheets and header rows are expected. Both source worksheets are named Orders; required headers are on row 5 and differ by workbook.
- Map Order ID / Sales Ref to order_id, Region / Territory to region, SKU / Item to sku, Qty / Units to quantity, Unit cost (cents) / Unit price cents to unit_cost_cents, and Order date / Date to order_date.
- Validate supported IDs, regions and SKUs. Require positive integer quantity, nonnegative integer cents and ISO calendar date text. Source formula cells in required fields are rejected.
- Normalize rows, deduplicate identical orders across both workbooks and quarantine conflicts or invalid shared keys. Preserve workbook name and row number in audit records.
- Calculate extended cost as quantity times unit cost in integer cents. Control totals include accepted order count, total quantity and total extended cost.

## Sample Inputs

- [north-orders.xlsx](sample-data/north-orders.xlsx) — Northern workbook, five source rows.
- [south-orders.xlsx](sample-data/south-orders.xlsx) — Southern workbook, six source rows and a different header layout.

## Expected Outputs

- [consolidated-orders.xlsx](expected-output/consolidated-orders.xlsx) — Formula-backed snapshot with accepted records and control totals.
- [consolidated.csv](expected-output/consolidated.csv) — Regenerable canonical accepted dataset.
- [result.json](expected-output/result.json) — Regenerable accepted rows, row-level audit and control totals.

Eleven input rows yield five accepted orders, one ignored exact duplicate and five review entries. Accepted quantities sum to 12 units and extended costs sum to 11,200 cents. The workbook contains fixed-range line and total formulas; it is not a live import.

## Implementation Resources

- [Proposed PAD implementation guide](implementation-guide.md)
- [Manually authored workflow specification](configuration/workflow-specification.json)
- [Executable reference configuration](configuration/reference-config.json)
- [Planned native PAD acceptance tests](testing/acceptance-tests.md)

## Run the Offline Reference

From the repository root after installing the requirements:

```bash
python -m pad_reference.cli excel
python -m pad_reference.cli excel --output-dir run-output/excel
```

See the [repository README](../../README.md) for test setup. Outputs written by the CLI are JSON and, where applicable, CSV and HTML; XLSX output snapshots are provided separately.

## Scope & Limitations

This is a proposed Power Automate Desktop design with a tested offline Python reference. Native UI interactions, application access, selectors, actual Excel desktop automation and production execution are not verified here. The workflow JSON is technical documentation rather than a native PAD flow package. All records and output figures are fictional.

[Back to portfolio](../../README.md)
