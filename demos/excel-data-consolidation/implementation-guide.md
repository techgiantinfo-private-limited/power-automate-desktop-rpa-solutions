# Proposed PAD Implementation — Excel Data Consolidation & Validation

## Prerequisites

Complete the [implementation checklist](../../docs/implementation-checklist.md). Verify action availability, permissions, UI selectors and file conventions in your installed PAD version and authorized test environment. Use the demo's [business-rule configuration](configuration/reference-config.json) and synthetic input fixtures first.

## Suggested Flow

### 1. Initialize files

Use the configuration to locate the two workbooks. Preserve originals and reject unexpected file layouts. Create an isolated staging folder.

### 2. Read sources

In the proposed native flow, use Launch Excel / Read from Excel worksheet with the configured header row and source mapping; use no write actions on the original workbooks. Detect formula source fields before accepting raw values.

### 3. Map and validate

Build a canonical data table. Validate required headers, positive quantity, integer cents, supported region and ISO date. Keep workbook and row provenance.

### 4. Resolve duplicates

Group canonical IDs across all workbooks before accepting any record. Ignore repeated identical payloads; quarantine all conflicts and shared invalid keys.

### 5. Calculate totals

Compute accepted line costs using integer cents; verify accepted counts and sums. Keep review rows out of financial totals.

### 6. Write staged output

Create a new workbook with output columns and line formulas or validated computed amounts. Create a row-level audit report. Compare workbook output and data-table control totals.

### 7. Close and publish

Close Excel instances cleanly; stage validated output under a new versioned name. Do not replace inputs. On lock or error, retain inputs and route to support.

## Exception & Recovery Strategy

Use a separate error subflow, explicit reason codes and controlled review. Never expose raw credentials in logs. For interrupted runs, reconcile durable state and output before replay. See [operational controls](../../docs/operational-controls.md).

## Acceptance & Handover

Verify sample output against the [demo README](README.md), then execute the [planned acceptance scenarios](testing/acceptance-tests.md) in a sandbox. Record actual results and evidence. The reference model does not execute PAD and does not substitute for native acceptance testing.
