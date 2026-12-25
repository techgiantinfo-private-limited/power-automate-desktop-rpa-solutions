# Proposed PAD Implementation — Legacy Application & Customer Data Automation

## Prerequisites

Complete the [implementation checklist](../../docs/implementation-checklist.md). Verify action availability, permissions, UI selectors and file conventions in your installed PAD version and authorized test environment. Use the demo's [business-rule configuration](configuration/reference-config.json) and synthetic input fixtures first.

## Suggested Flow

### 1. Initialize

Read configuration and JSON customer batch. Establish a run identifier, restrict local paths and prepare an audit data table. Use PAD file/JSON conversion actions appropriate to your version.

### 2. Validate batch

Normalize customer IDs, names, emails and regions. Group all rows by stable ID before any target interaction; flag duplicate and conflicting groups.

### 3. Launch authorized sandbox application

Capture stable window and control selectors for the customer lookup, result fields, entry form, Save and confirmation. Confirm application identity and permissions before processing.

### 4. Lookup and route

Search the stable ID. Compare canonical fields for an existing record; route mismatches to manual review. Never infer a missing record just from an empty page or timeout.

### 5. Enter new record

Populate the validated form fields using desktop UI automation. Verify displayed values before Save. Keep a unique key constraint where the application supports it.

### 6. Recover safely

Retry only confirmed pre-write temporary failures, up to the configured attempt cap. Following an ambiguous save, re-query using the stable ID and compare values. If not confirmed, stop rather than save again.

### 7. Finalize

Write outcome code, attempt count and business key to a restricted audit file. Reconcile accepted writes, existing matches and unresolved items; preserve the original batch.

## Exception & Recovery Strategy

Use a separate error subflow, explicit reason codes and controlled review. Never expose raw credentials in logs. For interrupted runs, reconcile durable state and output before replay. See [operational controls](../../docs/operational-controls.md).

## Acceptance & Handover

Verify sample output against the [demo README](README.md), then execute the [planned acceptance scenarios](testing/acceptance-tests.md) in a sandbox. Record actual results and evidence. The reference model does not execute PAD and does not substitute for native acceptance testing.
