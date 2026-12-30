# Dominican ERPNext Training Curriculum

Status: development and staging training. This curriculum does not authorize production DGII, TSS, IR-3, or certificate use.

## Audience 1: Accounting users

### Module A — Dominican master data

- Company RNC/Cédula and fiscal type
- Customer/Supplier RNC and taxpayer type
- Goods/services classification
- Payment methods
- ITBIS indicator fields
- Official-data dependencies and reference-only disclaimers

Practice:

- Create a test Company/party fixture.
- Enter and review RNC formatting only.
- Demonstrate that checksum/registry validation is not currently certified.

### Module B — Sales and purchase invoices

- Fiscal document code and fiscal number
- Original fiscal number
- Credit/debit adjustment kind
- Withholding fields
- ERP accounting balance and invoice submission
- DGII state versus accounting state

Practice:

- Submit a normal Sales Invoice.
- Submit a Sales credit note.
- Submit a Purchase Invoice and purchase return.
- Inspect balanced GL entries.
- Verify that no DGII transport claim was made.

### Module C — Supplier e-CF

- Private XML storage
- Reference XSD validation
- RNC/e-NCF duplicate detection
- Draft Purchase Invoice review
- Local commercial acceptance/rejection
- Not-sent acknowledgement state

Practice:

- Receive a synthetic supplier XML fixture.
- Verify private storage and duplicate behavior.
- Create an unsubmitted draft Purchase Invoice.
- Review rather than submit or post it.

## Audience 2: Administrators

### Module D — Fiscal configuration

- Dominican Republic Settings
- Production disablement
- NCF/e-NCF range configuration
- Range overlap, expiration, exhaustion, and cancellation fields
- Custom fiscal fields and after-migrate synchronization

### Module E — Queue operations

- Durable e-CF submission queue
- Idempotency key
- Queue/retry/failure states
- Audit log and last transition
- Controlled reprocessing permissions
- Disabled no-network transport

Practice:

- Review a queue record.
- Inspect duplicate prevention.
- Inspect retry and audit entries.
- Reprocess only a Failed record with approved permissions.

### Module F — Reports and backup

- DGII 606/607/608/623 reference reports
- Fiscal Document state overlay
- Reference TSS/IR-3 reports
- Staging migration and rollback runbook
- Private-file and database backup scope

Practice:

- Execute empty-period report smoke tests.
- Verify report columns and reference status labels.
- Perform a coordinated staging backup/restore drill.

## Audience 3: Payroll administrators

- Employee RNC/Cédula, TSS affiliate, and IR-3 taxpayer fields
- Disabled TSS/IR-3 calculation fields
- Unverified holiday calendar source/version fields
- Commission and expense reference fields
- Hard statutory sign-off gate

Practice:

- Create mapping-only records.
- Demonstrate that TSS/IR-3 amounts remain zero or disabled.
- Review and document an official-source/sign-off gap.

## Certification boundary

Training completion does not certify:

- RNC/checksum validation
- ITBIS/ISR rates or withholding
- Tax-account posting
- Credit/debit mappings
- Official rounding
- DGII 606/607/608/623 layouts
- e-CF signature or transport
- Supplier acknowledgments
- TSS/IR-3 and holiday rules

## Completion checklist

- Accounting workflow demonstration passed.
- Supplier draft workflow demonstration passed.
- Queue audit demonstration passed.
- Reference report limitation understood.
- Payroll statutory-disablement understood.
- Production activation remains denied until independent approval.
