# Planned Native PAD Acceptance Tests

These are proposed sandbox tests for Automated Desktop Business Reporting. They have **not** been executed in Microsoft Power Automate Desktop. Offline Python test results are separate.

| ID | Scenario | Expected acceptance criteria | Native status |
| --- | --- | --- | --- |
| PAD-01 | Valid target date | Only accepted records for that date included. | Not run |
| PAD-02 | Other date | Exclude and audit. | Not run |
| PAD-03 | Exact duplicate | One record contributes to metrics. | Not run |
| PAD-04 | Conflicting same ID | No conflicting record contributes. | Not run |
| PAD-05 | Invalid date | Review row. | Not run |
| PAD-06 | Unknown team/status | Review row. | Not run |
| PAD-07 | Duration outside 0–1440 | Review row. | Not run |
| PAD-08 | No completed jobs | Average unavailable; no divide-by-zero. | Not run |
| PAD-09 | Empty valid reporting set | Zero counts; unavailable average. | Not run |
| PAD-10 | Fixture overall reconciliation | 6 jobs = 3 + 2 + 1; 120 complete minutes; average 40. | Not run |
| PAD-11 | HTML escaping | No raw untrusted markup. | Not run |
| PAD-12 | Export or output failure | No false success or partial publish; log and recover. | Not run |
| PAD-13 | Rerun | Consistent totals; no overwrite. | Not run |

Record actual results, flow version, runtime, environment, run ID, sanitized evidence and reviewer during execution. Do not mark a scenario passed based solely on the Python simulation.
