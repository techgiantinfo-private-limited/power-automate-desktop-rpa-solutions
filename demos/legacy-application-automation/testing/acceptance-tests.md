# Planned Native PAD Acceptance Tests

These are proposed sandbox tests for Legacy Application & Customer Data Automation. They have **not** been executed in Microsoft Power Automate Desktop. Offline Python test results are separate.

| ID | Scenario | Expected acceptance criteria | Native status |
| --- | --- | --- | --- |
| PAD-01 | Valid new customer | One confirmed target creation; values match. | Not run |
| PAD-02 | Exact duplicate in same batch | One write only; duplicate is audited. | Not run |
| PAD-03 | Conflicting same-ID payloads | All conflicting rows quarantined; no write. | Not run |
| PAD-04 | Invalid region or malformed email | No target entry; validation code captured. | Not run |
| PAD-05 | Existing matching record | No second write; reconcile. | Not run |
| PAD-06 | Existing different record | No overwrite; review. | Not run |
| PAD-07 | Temporary pre-write timeout | Only safe bounded retry; final result verified. | Not run |
| PAD-08 | Timeout after possibly committed save | Search ID and compare; no blind re-submit. | Not run |
| PAD-09 | Save status remains unknown | Stop and route to human review. | Not run |
| PAD-10 | UI selector changed | No uncontrolled click; log and stop affected action. | Not run |
| PAD-11 | Interrupted run and restart | Previously committed records detected and not duplicated. | Not run |
| PAD-12 | Permission denied | No sensitive credential data in audit; stop. | Not run |

Record actual results, flow version, runtime, environment, run ID, sanitized evidence and reviewer during execution. Do not mark a scenario passed based solely on the Python simulation.
