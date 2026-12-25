# Automated Desktop Business Reporting

![Proposed solution architecture](../../assets/desktop-business-reporting-architecture.png)

## Business Scenario

An operations team exports job status data from a desktop application. The proposed flow turns an authorized export into a date-specific operational report, with team-level counts and validated complete-job duration metrics.

## Reference Business Rules

- Validate required CSV schema, stable job ID, allowed team, status (COMPLETE, PENDING, FAILED), ISO date and integer duration in the range 0–1440 minutes.
- Group IDs and flag conflicts across the full batch before filtering configured business date. Identical duplicates are ignored; invalid shared keys and conflicting groups require review.
- Keep only accepted jobs matching the configured report date. Audit excluded dates separately.
- Each accepted job contributes once to exactly one status. Average duration is calculated for COMPLETE jobs only, not pending or failed jobs; no completed jobs yields null in JSON and n.a. in workbook.
- Calculate team totals and overall totals from the accepted details. Reconcile status counts and complete minutes, and use escaped data in HTML output.

## Sample Inputs

- [operations-export.csv](sample-data/operations-export.csv) — Eleven synthetic data rows representing status, team, date and duration.

## Expected Outputs

- [daily-operations-report.xlsx](expected-output/daily-operations-report.xlsx) — Formula-backed summary and validated Jobs worksheet.
- [daily-operations-report.html](expected-output/daily-operations-report.html) — Regenerable HTML report.
- [validated-jobs.csv](expected-output/validated-jobs.csv) — Accepted records for the reporting date.
- [result.json](expected-output/result.json) — Team and overall metrics, details and exception audit.

For the synthetic date 2027-01-04, six accepted jobs are reported: three complete, two pending, one failed. Completed jobs total 120 minutes and average 40 minutes. Finance has no completed jobs, so its average is unavailable. One duplicate is ignored, one different-date row is excluded and three rows require review.

## Implementation Resources

- [Proposed PAD implementation guide](implementation-guide.md)
- [Manually authored workflow specification](configuration/workflow-specification.json)
- [Executable reference configuration](configuration/reference-config.json)
- [Planned native PAD acceptance tests](testing/acceptance-tests.md)

## Run the Offline Reference

From the repository root after installing the requirements:

```bash
python -m pad_reference.cli reporting
python -m pad_reference.cli reporting --output-dir run-output/reporting
```

See the [repository README](../../README.md) for test setup. Outputs written by the CLI are JSON and, where applicable, CSV and HTML; XLSX output snapshots are provided separately.

## Scope & Limitations

This is a proposed Power Automate Desktop design with a tested offline Python reference. Native UI interactions, application access, selectors, actual Excel desktop automation and production execution are not verified here. The workflow JSON is technical documentation rather than a native PAD flow package. All records and output figures are fictional.

[Back to portfolio](../../README.md)
