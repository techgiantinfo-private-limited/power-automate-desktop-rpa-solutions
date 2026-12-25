# Validation Notes

## Executed offline checks

The included `tests/test_reference.py` covers shared normalization, validation and duplicate rules; simulated legacy writes, retries and uncertain saves; Excel file ingestion and mapping; and reporting logic. Run `python -m unittest discover -s tests -v` from the repository root. The included log records package validation.

The input XLSX examples were authored as workbooks and are read directly by the reference implementation. The output XLSX examples contain the accepted fixture data and ordinary Excel formula totals/aggregates. They were checked for saved cached values and formula presence, layout, and calculation settings. They are snapshots, not live refreshable data connections; adding records requires updating the fixed formula ranges or adapting the workbook.

The CLI output JSON, CSV and HTML can be compared to the checked-in expected files. Run commands in the root README to regenerate them into a new directory.

## Not executed

No live PAD environment, Microsoft Excel desktop runtime, legacy application, cloud tenant, client data or production endpoint was used. No native PAD acceptance case has been executed. Simulated application failure events and target readback are scripted behavior, not evidence of real UI resilience. Manual verification and environment-specific native-flow test runs are still required.

## Business data

Sample records, dates and addresses are fictional; example emails use example.com. Amounts are stored as integer cents with no exchange-rate assumptions. Report durations and averages refer only to fictional records.
