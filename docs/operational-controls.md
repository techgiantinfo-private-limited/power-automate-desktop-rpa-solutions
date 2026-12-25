# Operational Controls & Recovery

| Risk | Proposed control |
| --- | --- |
| Duplicate or conflicting business keys | Group normalized IDs before write or reporting; retain one identical record; quarantine all conflicting records. |
| Ambiguous application save | Re-query by stable ID and compare expected fields; if no definitive confirmation, stop for human review. Never blindly replay a possibly committed action. |
| Pre-write temporary failure | Retry only a confirmed non-mutating failure, with bounded attempts and environment-approved delay. |
| Selector or permission failure | Stop the affected UI operation; record sanitized reason and route to support. |
| Locked or malformed inputs | Preserve original files; stop the affected batch when its schema is not trustworthy. |
| Unexpected column or date format | Apply explicit configuration, validate types and reject invalid rows rather than guess. |
| Spreadsheet formula injection | Treat input formulas as invalid in required raw fields. Use typed workbook values; do not open untrusted exports as executable spreadsheet content. Validate exported text and protect it against spreadsheet interpretation before operational publication. |
| Partial output | Stage files in a new location; compare control totals and schema; use atomic publication or versioned destination appropriate to the real environment. |
| Personal data | Minimize captured fields, restrict access, avoid exposing raw values in routine diagnostic logs, use redaction and retention policies. |
| Interrupted or concurrent runs | Use durable run state, unique target keys, a locking or concurrency strategy, verified checkpoints and reconciliation. |

The reference code uses deterministic, in-memory batch operations and a new local output directory. It does not provide durable transaction storage, production concurrency control, enterprise authentication, actual application access or monitored unattended execution.

## Manual review

Record run ID, source row or business key, reason code, disposition and authorized reviewer in the deployment-specific exception register. Reprocess only approved corrected inputs, and repeat the stable-ID target lookup before any write.

## Output handling

The supplied XLSX workbooks are illustrative snapshots with fixed datasets and formula totals. Do not distribute actual client exports without authorization. Verify output against the accepted record set before publication; do not treat example report numbers as measured client outcomes.
