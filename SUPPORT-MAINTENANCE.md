# Dominican ERPNext Support and Maintenance Plan

Status: development and staging support model. Production support activation depends on completed deployment, certification, and operational ownership.

## Severity levels

### Sev 1

- Production fiscal transport failure with possible financial or filing impact
- Data loss or corruption
- Certificate/private-key compromise
- Incorrect statutory calculation or posting
- Security/access breach

Response:

1. Stop affected submissions and statutory processing.
2. Preserve database, logs, private files, and queue/audit state.
3. Notify the owner and Dominican compliance specialist.
4. Do not silently reprocess or correct fiscal records.
5. Restore a verified backup or rollback package only through the deployment runbook.

### Sev 2

- Queue retries or duplicate prevention anomaly
- Supplier draft/rejection workflow issue
- Reference report or custom-field defect
- Payroll mapping defect without production statutory activation

### Sev 3

- Documentation, UI label, translation, or non-blocking report usability issue

## Support records

Every incident must record:

- Site and Company
- App and framework versions
- Source DocType and record name
- Fiscal document code and number
- E-CF queue name/idempotency key
- Queue state and audit log
- Duplicate/rejection reason
- Certificate/transport status
- Database and private-file backup reference
- Reproduction steps and expected/actual behavior
- Specialist/owner decision

## Maintenance schedule

- App and dependency compatibility review for each ERPNext/Frappe/HRMS release.
- Migration smoke tests on every staging upgrade.
- Reference report smoke tests.
- Queue duplicate/retry audit review.
- Private-file privacy review.
- Production certificate expiry and secret rotation review.
- TSS/IR-3/holiday/export source review.
- DGII schema and endpoint review.

## Change control

Before any statutory or transport change:

1. Attach official source or independent specialist evidence.
2. Update the statutory evidence register.
3. Add standalone and live tests.
4. Update user/administrator documentation.
5. Review rollback and backup impact.
6. Obtain owner and compliance sign-off.

## Enhancement requests

Enhancements must identify:

- ERP-native implementation scope
- Dominican statutory dependency
- Official source evidence
- Accounting/GL impact
- Fiscal and recipient-state impact
- Test and rollback plan

## Post-deployment closure

Production support is active only after:

- Independent statutory sign-off
- DGII/transport certification
- Production deployment acceptance
- User and administrator training completion
- Support owner and escalation contacts confirmed
