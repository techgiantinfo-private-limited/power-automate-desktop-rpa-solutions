# Legacy Application & Customer Data Automation

![Proposed solution architecture](../../assets/legacy-application-automation-architecture.png)

## Business Scenario

A typical legacy customer administration tool has a desktop interface but may lack a supported integration API. This proposed desktop flow takes a batch of validated customer records, uses stable customer IDs to match a register, and creates records only when appropriate.

## Reference Business Rules

- Customer ID is the stable lookup key. Normalize supported IDs and fields; validate name, email and permitted region.
- Group records by ID before processing. Identical duplicates are ignored; conflicting payloads are blocked. Invalid rows sharing a key quarantine that key.
- An existing target record is reconciled only if its fields match; a mismatch requires review.
- Retry at most three times only for a confirmed pre-write timeout. Selector errors and unknown save results are not blindly retried.
- After a simulated saved timeout, compare the scripted target state with the intended record before reconciling. For an unknown save, stop and route for review.

## Sample Inputs

- [customers.json](sample-data/customers.json) — 11 fictional customer input rows, a pre-existing target register and scripted outcome events.

## Expected Outputs

- [result.json](expected-output/result.json) — Reference outcomes and the simulated target register.

The example produces three simulated new records, including one reconciled after a scripted timeout. One pre-existing matching record is retained, one duplicate row ignored and six rows routed to review. The simulated final register has four records.

## Implementation Resources

- [Proposed PAD implementation guide](implementation-guide.md)
- [Manually authored workflow specification](configuration/workflow-specification.json)
- [Executable reference configuration](configuration/reference-config.json)
- [Planned native PAD acceptance tests](testing/acceptance-tests.md)

## Run the Offline Reference

From the repository root after installing the requirements:

```bash
python -m pad_reference.cli legacy
python -m pad_reference.cli legacy --output-dir run-output/legacy
```

See the [repository README](../../README.md) for test setup. Outputs written by the CLI are JSON and, where applicable, CSV and HTML; XLSX output snapshots are provided separately.

## Scope & Limitations

This is a proposed Power Automate Desktop design with a tested offline Python reference. Native UI interactions, application access, selectors, actual Excel desktop automation and production execution are not verified here. The workflow JSON is technical documentation rather than a native PAD flow package. All records and output figures are fictional.

[Back to portfolio](../../README.md)
