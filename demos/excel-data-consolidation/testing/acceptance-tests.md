# Planned Native PAD Acceptance Tests

These are proposed sandbox tests for Excel Data Consolidation & Validation. They have **not** been executed in Microsoft Power Automate Desktop. Offline Python test results are separate.

| ID | Scenario | Expected acceptance criteria | Native status |
| --- | --- | --- | --- |
| PAD-01 | Two supported column layouts | Canonical headings and values match mapping. | Not run |
| PAD-02 | Missing mapped heading | Reject source; no partial publish. | Not run |
| PAD-03 | Duplicate header | Reject ambiguous layout. | Not run |
| PAD-04 | Formula in required field | Reject row instead of treating formula as raw value. | Not run |
| PAD-05 | Zero / negative quantity | Review invalid row. | Not run |
| PAD-06 | Zero unit cost | Accept valid record; line cost zero. | Not run |
| PAD-07 | Invalid calendar date | Review invalid date. | Not run |
| PAD-08 | Unknown region | Review row. | Not run |
| PAD-09 | Identical repeated ID | One accepted record; duplicate audited. | Not run |
| PAD-10 | Conflicting repeated ID | Exclude all conflicting rows from totals. | Not run |
| PAD-11 | Locked or missing workbook | No input overwrite or partial result publication. | Not run |
| PAD-12 | Expected fixture totals | 5 orders, 12 units, 11,200 cents. | Not run |
| PAD-13 | Rerun same input | Deterministic totals; versioned/non-overwriting output. | Not run |

Record actual results, flow version, runtime, environment, run ID, sanitized evidence and reviewer during execution. Do not mark a scenario passed based solely on the Python simulation.
