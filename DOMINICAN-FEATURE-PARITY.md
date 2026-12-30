# Dominican Odoo-to-ERPNext Feature-Parity Review

Review date: 2026-12-29

## Basis

- Supplied `do_base/do_account` Dominican accounting requirements
- Supplied `e-cf` electronic fiscal document, transport, and supplier workflows
- ERP-native implementation in `erpnext_do` and `hrms_do`
- Frappe/ERPNext/HRMS 16 native data models

## Status legend

- **Foundation**: ERP-native fields, records, mappings, or reference fixtures exist.
- **Implemented**: A bounded local workflow exists and has test/live evidence.
- **Reference-only**: Adapted data or report behavior exists, but it is not official or certified.
- **Gap**: Official/statutory behavior or external integration remains blocked or incomplete.

| Domain | Odoo reference scope | ERPNext adaptation | Status | Remaining evidence/gap |
|---|---|---|---|---|
| Company fiscal identity | Dominican company RNC/type | Company custom fields and settings | Foundation | Official company/taxpayer setup and RNC registry validation |
| Party identity | Customer/supplier RNC and taxpayer types | Customer/Supplier custom fields | Foundation | 9/11-digit formatting exists; checksum/registry validation is blocked |
| Fiscal numbering | NCF/e-NCF ranges and validity | NCF Range, fiscal document, prefix/code validation | Implemented (local) | DGII-approved range proof and official prefix/sequence rules |
| Fiscal document records | Fiscal document workflow | Dominican Fiscal Document DocType and state separation | Implemented (local) | Cancellation, amendments, contingencies, and official transitions |
| Sales fiscal fields | Fiscal number, document code, original document, QR/security | Sales Invoice custom fields | Foundation | Invoice lifecycle hooks and official XML/Qr/security generation |
| Purchase fiscal fields | Supplier fiscal number, goods/services, withholding | Purchase Invoice custom fields | Foundation | Withholding accounting and credit/debit mappings |
| Tax/ITBIS mapping | Fiscal tax indicators and tax inclusions | ERP-native tax and Item Tax Template fields | Reference-only | Current statutes, rate determination, thresholds, and fixture accounting |
| Withholding accounting | ITBIS/ISR withholding | Currency fields and reference report rows | Gap | Statutory calculations, accounts, entries, and posting behavior |
| Goods/services types | Purchase goods/services classification | Purchase Invoice and Expense Claim fields | Foundation | Official applicability and validation rules |
| Payment methods | Dominican payment-method classifications | Payment Entry custom field | Foundation | Mapping completeness and official export use |
| Credit/debit notes | Original fiscal-document references | Fiscal number/original number fields and Odoo workflow evidence | Gap | ERP-native lifecycle, XML, cancellation, and accounting fixtures |
| 606 reference | Purchase declaration | DGII 606 Reference Script Report | Reference-only | Official layout, totals, corrections, and CSV/text export |
| 607 reference | Sales declaration | DGII 607 Reference Script Report | Reference-only | Official layout, totals, corrections, and CSV/text export |
| 608 reference | Cancellation declaration | DGII 608 Reference Script Report | Reference-only | Official layout, reason codes, totals, and export |
| 623 reference | Purchase withholding declaration | DGII 623 Reference Script Report | Reference-only | Official layout, withholding rules, totals, and export |
| Outbound e-CF | XML, signature, submission, status | Durable submission queue and disabled transport | Foundation | Signing, after-commit hooks, polling, Track ID recovery, official credentials |
| Supplier inbound e-CF | Reception, schema, replay, draft invoice | Supplier ECF record, private XML, hash, XSD, draft invoice | Implemented (reference) | Authentication, signature verification, nonce limits, acknowledgments, commercial transport |
| Commercial response | Accept/reject and recipient acknowledgement | Local recipient states and rejection reason | Reference-only | Official recipient/DGII acknowledgment and commercial-response transport |
| TSS payroll | Employee/employer contributions and export | HRMS fields and disabled reference report | Gap | Verified rates, formulas, ceilings, export, accounting, and sign-off |
| IR-3 payroll | Employee withholding and export | HRMS fields and disabled reference report | Gap | Verified annual/progressive rules, export, accounting, and sign-off |
| Holiday calendar | Dominican payroll and leave calendar | Holiday List reference fields/fixtures | Reference-only | Independently reviewed official calendar source and version |
| Payroll frequency | Dominican payroll periods | Payroll Entry and structure assignment fields | Foundation | Official schedule and statutory period mappings |
| Commission/expense | Dominican commission and deductible expense mappings | Additional Salary and Expense Claim fields | Reference-only | Statutory treatment, rates, accounts, and approval rules |

## Summary

ERPNext-native foundation and local workflow evidence exist across company/party fiscal fields, fiscal ranges, persistent fiscal records, supplier e-CF validation, and disabled/reference payroll/reporting scaffolds. The migration is not feature- or compliance-parity complete where the table identifies gaps or reference-only behavior.

The main replacement/documentation requirement is to preserve ERP-native models while avoiding unsupported Odoo-shaped statutory assumptions. Official DGII/DT/TSS/IR-3 rules, signature and transport contracts, exact report layouts, withholding and accounting behavior, and independent certification remain release blockers.
