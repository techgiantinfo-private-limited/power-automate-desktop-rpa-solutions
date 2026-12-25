# Power Automate Desktop & RPA

![TechGiantInfo — Power Automate Desktop & RPA](assets/power-automate-desktop-rpa-solutions-banner.webp)

**Enterprise Desktop Automation · Business Operations**

A technical solutions portfolio by [TechGiantInfo Private Limited](https://techgiantinfo.com/), exploring how Microsoft Power Automate Desktop can support legacy application workflows, Excel-based operations and reproducible business reporting.

The three demonstrations pair proposed desktop-flow designs with fictional datasets, business rules, expected outputs and executable offline reference implementations. This repository is focused on enterprise desktop operations rather than cloud-only workflow orchestration.

## Featured Solutions

| Solution | Business scenario | Key capabilities |
| --- | --- | --- |
| [Legacy Application & Customer Data Automation](demos/legacy-application-automation/README.md) | Enter validated customer records into a legacy desktop register. | UI selectors, field mapping, stable IDs, existing-record checks, bounded retries, uncertain-save reconciliation |
| [Excel Data Consolidation & Validation](demos/excel-data-consolidation/README.md) | Combine regional order workbooks into a controlled operations dataset. | Excel worksheet reading, schema mapping, input validation, conflict handling, duplicate prevention, control totals |
| [Automated Desktop Business Reporting](demos/desktop-business-reporting/README.md) | Turn a daily operational export into a structured business report. | CSV validation, date filtering, status aggregation, team reporting, Excel formulas, HTML output |

## Proposed Solution Architecture

![Enterprise desktop automation architecture](assets/desktop-rpa-architecture.png)

The proposed flows follow a shared lifecycle: **Business input → Desktop automation → Data validation → Business output**, with decision paths for exceptions, existing records and human review.

- **Legacy integration:** read customer records, validate business keys, look up the target record, submit only if appropriate and reconcile ambiguous saves.
- **Excel processing:** discover configured worksheets, map regional formats, validate typed values, resolve duplicates and calculate control totals.
- **Reporting:** normalize and validate exported data, select a business date, compute consistent summaries and generate controlled outputs.

## Technology & Capabilities

| Technology | Role |
| --- | --- |
| Microsoft Power Automate Desktop | Proposed desktop flow orchestration and UI interaction |
| Windows desktop applications | Intended source and target interfaces |
| Microsoft Excel | Illustrative source workbooks and formula-backed output snapshots |
| Python 3.10+ | Executable offline reference logic |
| openpyxl | Read-only XLSX reader used by the offline implementation |
| JSON, CSV, HTML | Configuration references, fictional records, audit and report outputs |
| Graphviz | Editable architecture diagrams and PNG exports |

## Repository Structure

```text
.
├── README.md
├── assets/
│   ├── power-automate-desktop-rpa-solutions-banner.webp
│   ├── desktop-rpa-architecture.png
│   ├── legacy-application-automation-architecture.png
│   ├── excel-data-consolidation-architecture.png
│   ├── desktop-business-reporting-architecture.png
│   └── diagrams/
├── demos/
│   ├── legacy-application-automation/
│   ├── excel-data-consolidation/
│   └── desktop-business-reporting/
├── docs/
├── pad_reference/
├── tests/
└── requirements.txt
```

Each demo includes a README, proposed implementation guide, manually authored workflow specification, business-rule configuration, sample input, expected output and planned PAD acceptance tests.

## Quick Start — Offline Reference Testing

From the repository root, using Python 3.10 or newer:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Run the three reference demos without a Microsoft account or live business application:

```bash
python -m pad_reference.cli legacy
python -m pad_reference.cli excel
python -m pad_reference.cli reporting
```

To write the output to new directories (existing directories are never overwritten):

```bash
python -m pad_reference.cli legacy --output-dir run-output/legacy
python -m pad_reference.cli excel --output-dir run-output/excel
python -m pad_reference.cli reporting --output-dir run-output/reporting
```

The CLI regenerates the JSON results, consolidated CSV, validated jobs CSV and HTML report. The two expected-output XLSX files are separately authored, formula-backed snapshots of the same included datasets; the CLI does not generate or modify them.

## Validation Summary

| Scope | Offline automated tests passed |
| --- | ---: |
| Shared validation and deduplication | 9 / 9 |
| Legacy application reference model | 16 / 16 |
| Excel consolidation reference model | 16 / 16 |
| Desktop reporting reference model | 16 / 16 |
| **Total** | **57 / 57** |

See [validation notes](docs/validation.md) and [test log](docs/offline-test-log.txt). These checks validate the included Python reference logic, fixture results and read-only Excel ingestion, **not** actual desktop-flow execution.

Illustrative results for the supplied fixtures:
- Legacy: three simulated customer creations (one reconciled after a scripted timeout), one pre-existing matching record retained, and six review outcomes.
- Excel: five accepted order records, 12 units and 11,200 cents in extended cost.
- Reporting: six accepted jobs, three complete, two pending, one failed; the mean duration of completed jobs is 40 minutes.

These are fictional fixture results, not client metrics, ROI or production performance.

## Delivery & Governance

- [Implementation and environment checklist](docs/implementation-checklist.md)
- [Operational controls and recovery](docs/operational-controls.md)
- [Validation scope](docs/validation.md)

The proposed PAD designs require a compatible Windows machine, installed desktop runtime, appropriately licensed execution mode, authorized application access, environment-specific UI selectors and acceptance testing. Use test accounts and synthetic data first.

## Project Status

**Solution designs with locally tested offline reference demonstrations.** No native PAD flow exports, live legacy application access, verified unattended runs or production deployments are included. JSON specifications are implementation references, not importable Microsoft flow packages. The offline legacy target and failure events are scripted; XLSX submissions and report publication are not automated through an installed Excel UI. All inputs and results are synthetic.

## About TechGiantInfo

TechGiantInfo Private Limited focuses on Microsoft Power Platform, AI integration, robotic process automation and custom business applications.

- [Company website](https://techgiantinfo.com/)
- [AI & Automation services](https://techgiantinfo.com/ai-automation/)
- [GitHub organization](https://github.com/techgiantinfo-private-limited/)

## Microsoft Resources

- [Desktop flows documentation](https://learn.microsoft.com/en-us/power-automate/desktop-flows/)
- [Excel automation actions](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/excel)
- [Desktop flow error handling](https://learn.microsoft.com/en-us/power-automate/desktop-flows/errors)

Independent portfolio; not affiliated with or endorsed by Microsoft.
