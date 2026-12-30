# Dominican Statutory Compliance Audit

Audit date: 2026-12-29

## Scope

This audit covers the ERP accounting, fiscal-document, reporting, supplier e-CF, and HRMS payroll/holiday implementation in `erpnext_do` and `hrms_do`. It is an implementation-safety audit, not an independent Dominican legal or DGII certification.

## Audit result

The implementation contains mappings and reference scaffolding, but statutory activation is not complete. Unsupported rules must remain disabled or explicitly identified as reference-only until independently verified by qualified Dominican specialists and official DGII/DT/TSS/IR-3 sources.

## ERP accounting and fiscal documents

- RNC/Cédula handling normalizes digits and checks only common 9/11-digit lengths. It does not assert DGII registry or checksum validity.
- The ITBIS indicator mapping is limited to reference labels 18/16/0 and returns no indicator for unsupported rates. It is not a complete tax determination engine.
- Purchase and sales withholding fields exist, but values are user-entered/report inputs. The app does not calculate or validate statutory withholding rates or thresholds.
- The decimal half-up helper is a general arithmetic utility. It does not assert DGII invoice rounding policy or ERP accounting-entry behavior.
- Credit/debit mappings, tax account setup, accounting-entry fixtures, goods/services classifications, and payment mappings remain implementation and release-review items.
- Production activation is blocked unless Dominican Republic Settings enables production and supplies a certificate attachment. A private-key attachment field exists, but signing and transport implementation is not active.
- The e-CF submission queue is durable and rejects duplicate fiscal-document/environment combinations, but live DGII transport is explicitly unconfigured. Processing records a no-network error and does not claim submission.

## DGII reports

- DGII 606, 607, 608, and 623 implementations are identified in code and UI as internal/reference reports, not official export layouts.
- Exact official layouts, separators, field lengths, correction rules, totals, and export formats remain unverified.
- The 606/607/608/623 reports must not be presented as certified declarations or submitted in production until compared against current official specifications.

## Supplier e-CF

- Inbound supplier records support private XML storage, SHA-256 replay hash generation, duplicate RNC/e-NCF protection, reference-XSD validation, draft Purchase Invoice creation, and local commercial states.
- Certificate/signature verification, endpoint authentication, replay nonce/resource controls, commercial/DGII acknowledgments, and full recipient transport remain unimplemented.
- Supplier e-CF acceptance/rejection is local state only and must not be interpreted as a DGII or recipient acknowledgement.

## HRMS payroll, holidays, and expenses

- TSS and IR-3 calculations are disabled and return zero reference values only.
- TSS/IR-3 custom fields are record-mapping fields, not statutory calculation engines.
- Dominican payroll sign-off fixture values are all false, including TSS, IR-3, holiday calendar, export layout, accounting sign-off, and production activation.
- Holiday rows are unverified reference fixtures and require an official or independently reviewed calendar source and version.
- Commission and expense mappings are reference-only; statutory treatment and accounting effects remain pending.
- Payroll and expense fixtures include company-isolation and required-role checks, but these checks do not replace statutory sign-off or an operational role/security audit.

## Unsupported assumptions removed or guarded

- No production submission is advertised as live or successful without transport and credentials.
- No report marked as a DGII reference layout is treated as official certification evidence.
- RNC/Cédula code explicitly documents formatting/length scope and does not claim checksum or registry validation.
- Rounding code explicitly says it is a general arithmetic helper, not DGII policy.
- TSS/IR-3 payroll code returns disabled or zero reference states and cannot produce statutory amounts.
- Holiday fixture code requires `Pending official review` for unverified data.
- Commission and expense treatment is labeled reference-only.

## Required release blockers

1. Independent verification of current DGII tax, e-CF, XSD, signature, endpoint, report, threshold, and certification requirements.
2. Independent review of RNC/Cédula validation and registry behavior.
3. Verified withholding statutes, tax account setup, credit/debit mappings, and accounting-entry fixtures.
4. Verified TSS, IR-3, payroll calendar, export, and expense/commission accounting rules.
5. Certified certificate and transport implementation, including replay protection and status recovery.
6. Completion of a formal production sign-off for all statutory domains.

Until these blockers are closed, Dominican localization remains a development/reference implementation and production activation must remain disabled.
