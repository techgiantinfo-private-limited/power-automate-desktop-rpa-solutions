# Implementation & Environment Checklist

This checklist is for the proposed PAD implementation, not a record of completed deployment.

## Environment

- [ ] Obtain an approved Windows test machine and a supported Power Automate Desktop installation.
- [ ] Confirm the intended attended or unattended execution mode, licensing, organization policies and runtime connectivity.
- [ ] Confirm Excel is installed if using desktop Excel actions; verify file access and workbook compatibility.
- [ ] Provision authorized sandbox accounts and the synthetic legacy target; do not experiment on live customer records.
- [ ] Create restricted input, staging, output and exception folders; separate read and write permissions.
- [ ] Configure the approved business date, regional mapping and validation rules from each demo configuration.
- [ ] Capture and verify UI elements in the actual target environment, including stable business-key lookup and post-save confirmation.
- [ ] Verify regional settings, date formats, decimal conventions, application versions, dialog handling and presence of target windows.

## Build

1. Create parent desktop flows with a run identifier, configuration and controlled exception handling.
2. Build subflows for ingest, validation, processing, output verification and audit.
3. Use application-supported actions where available; prefer stable selectors to coordinate clicks.
4. Keep credentials in an approved secret store or connection mechanism, never in a workbook, log or source repository.
5. Configure bounded timeouts and retry only when the previous attempt is known to be safe.
6. Stage output and publish only after reconciliation; preserve prior versions and source files.

## Acceptance

Run each demo's planned PAD acceptance cases in a sandbox. Record environment, flow version, evidence, actual outcome and defect disposition separately from the offline tests. Validate restart recovery, permission errors, locked files, dialog changes, no-data batches and manual exceptions. Confirm no duplicate writes after interrupted execution.

## Official guidance

- [PAD Excel actions](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/excel)
- [Error handling in desktop flows](https://learn.microsoft.com/en-us/power-automate/desktop-flows/errors)
- [Troubleshoot UI automation action failures](https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/desktop-flows/ui-automation/ui-automation-action-fails-errors)
- [Unattended execution troubleshooting](https://learn.microsoft.com/en-us/power-automate/desktop-flows/how-to/troubleshoot-unattended-execution-failures)
