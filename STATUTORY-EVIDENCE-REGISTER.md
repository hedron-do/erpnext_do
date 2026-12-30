# Dominican Statutory Evidence Register

Register date: 2026-12-30

## Purpose

This register tracks evidence required to close migration item 2.2.5 and production statutory activation. It intentionally separates implementation evidence from independent Dominican legal, DGII, TSS, DT, and accounting approval.

## Evidence status

| Domain | Required evidence | Current implementation evidence | Independent evidence | Status |
|---|---|---|---|---|
| RNC/Cédula | Current checksum and registry behavior, accepted identifiers, exception handling | 9/11-digit length and formatting helpers | None recorded | Blocked |
| ITBIS | Current rates, taxable/exempt categories, thresholds, effective dates | 18/16/0 reference indicator mapping | None recorded | Blocked |
| ITBIS withholding | Current rates, thresholds, payer/supplier applicability, accounts | User-entered fields and bounded upper-bound validation | None recorded | Blocked |
| ISR withholding | Current rates, thresholds, categories, effective dates, accounts | User-entered fields and bounded upper-bound validation | None recorded | Blocked |
| Tax accounts | Chart of accounts setup and debit/credit sign conventions | DGII account classification field and live account/link fixtures | None recorded | Blocked |
| Credit/debit notes | Official codes, original-document rules, accounting sign, cancellation behavior | Historical 33/34 reference mapping and ERP-native fields | None recorded | Blocked |
| DGII rounding | Amount precision, line/tax/total rounding order, negative adjustments | Decimal half-up general helper only | None recorded | Blocked |
| Official 606/607/608/623 | Layout, fields, separators, corrections, totals, export format | Internal reference reports and smoke tests | None recorded | Blocked |
| e-CF schemas and transport | Current XSD versions, signature profile, endpoints, status/acknowledgment contracts | Historical authorized assets and disabled queue | None recorded | Blocked |
| TSS/IR-3 | Current contribution and withholding rules, export layouts, accounting entries | Disabled/reference payroll fields and reports | None recorded | Blocked |

## Required evidence artifact

For each domain, the final evidence package must include:

1. Official source title and issuing authority.
2. Publication or revision date and source URL/file identity.
3. Scope and effective date.
4. Representative worked examples or supplied certification scenarios.
5. Independent Dominican specialist review and sign-off.
6. ERPNext implementation mapping and test cases.
7. Recorded exceptions and unresolved questions.
8. Production enablement decision.

## Current migration evidence already retained

- Live and standalone ERP-native accounting-entry fixture evidence.
- Live Dominican custom-field, tax-account, and rounding-account linkage evidence.
- Historical XSD and endpoint evidence with disclaimers.
- Reference 606/607/608/623 report smoke tests.
- Disabled TSS/IR-3 payroll and reference holiday/expense/commission behavior.
- Current statutory-compliance, asset-provenance, and feature-parity audits.

## Release gate

No statutory amount, tax account, export layout, RNC/checksum rule, withholding rule, or DGII/e-CF state transition should be marked certified until its independent evidence row is complete. Development fixtures may continue to demonstrate ERP-native integration without asserting statutory approval.
