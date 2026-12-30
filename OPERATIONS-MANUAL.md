# Dominican ERPNext Operations Manual

Status: development and reference operations. This manual does not certify DGII, TSS, IR-3, or Dominican tax compliance.

## Administrator setup

1. Install and migrate ERPNext, HRMS, `erpnext_do`, and `hrms_do` using `DEPLOYMENT-RUNBOOK.md`.
2. Open **Dominican Republic Settings** for the Company.
3. Keep localization disabled until the operational owner approves the development/staging scope.
4. Keep `Enable Production` disabled until DGII certification and live signing/transport approval are complete.
5. Do not place certificates or private keys in app files or Git; use the approved private attachment and secret-management process.
6. Configure approved DGII NCF/e-NCF ranges through **NCF Range**. Range allocation does not prove DGII approval.
7. Configure Company, Customer, Supplier, Item, Account, Payment Entry, and invoice mappings as reference setup data.

## Fiscal documents

- Use **Dominican Fiscal Document** to preserve source-voucher, fiscal number, accounting state, fiscal state, DGII state, XML, QR, and Track ID records.
- The fiscal number, DGII state, and accounting state are separate concerns.
- Do not mark a reference row as accepted or submitted unless the persistent record and official transport evidence say so.
- Credit/debit codes 33/34 are historical/reference classifications until independently confirmed.

## E-CF submission queue

- Submitted Sales/Purchase Invoices create queue records only when localization is enabled and fiscal code/number fields are present.
- The hourly worker processes queue records but live DGII submission transport is disabled.
- Use **Dominican ECF Submission** for duplicate prevention, retry state, audit log, and controlled reprocessing.
- Reprocessing is limited to Failed records and requires write permission.
- A queue `Sent`, `Accepted`, or `Rejected` state must never be fabricated in a no-network environment.

## Supplier e-CF

- Supplier XML must be private.
- Reference XSD validation is historical evidence only.
- Signature, endpoint authentication, replay nonce/resource limits, and recipient transport remain blocked.
- Commercial acceptance/rejection and acknowledgement fields are local states only.
- Create and review draft Purchase Invoices; do not submit or post automatically.

## Reference reports

The 606/607/608/623 reports and HRMS TSS/IR-3 reports are internal/reference outputs only. They are not official export layouts or filing evidence.

## Payroll

- Keep TSS/IR-3 calculation enablement disabled.
- Do not use zero reference amounts as statutory payroll amounts.
- Review holiday source/version fields before use.
- Commission and expense statutory treatment remains pending independent accounting and tax review.

## Daily operations

1. Review duplicate, rejected, and failed fiscal records.
2. Review supplier e-CF validation and draft Purchase Invoice status.
3. Review queue retry dates and audit logs.
4. Do not retry or reprocess a record solely to make a state appear successful.
5. Escalate missing fiscal evidence, certificate, transport, or statutory-rule issues to the migration owner.

## Support escalation

Record the following:

- Company and site
- Source DocType and source record
- Fiscal document code and number
- E-CF submission name and idempotency key
- State transitions and audit log
- Duplicate/rejection reason
- Certificate/transport status
- Official source or specialist approval, if available
