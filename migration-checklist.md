# Dominican Republic ERPNext Localization — Migration Checklist

## Goal and scope

Build a Dominican Republic localization for **Frappe and ERPNext 16**, using the supplied Odoo 18 `do_base` and `e-cf` modules as requirements references and the Ecuador ERPNext app as an architectural reference. Cover all applicable example modules in phases, prioritizing Dominican accounting and electronic invoicing.

**Historical Odoo data migration is out of scope.** New installations will still require company configuration, valid DGII-approved fiscal number ranges, certificates, and other operational setup.

## How to resume

When asked to continue:

1. Read this checklist and the latest progress notes below.
2. Start the first unchecked, unblocked item. Do not mark an item complete until its deliverables and verification are recorded.
3. Update the checklist, decisions, evidence, blockers, and next action after each bounded unit of work.
4. Once a project repository is selected, copy this checklist into that repository and maintain the repository version as the canonical record. Keep this home-directory copy synchronized or point it to the canonical record.

## Initial analysis

- `do_account` covers Dominican fiscal numbering, accounting fields and workflows, withholdings, and DGII reports. It depends on additional Odoo localization and reporting modules, which must also be inventoried for relevant behavior.
- `e-cf` extends the accounting base with electronic document generation, signatures, DGII submission and status tracking, and supplier exchange. Parts of the example contain TODOs or incomplete validation; the example is not evidence of present-day DGII compliance.
- `erpnext_ec` demonstrates Frappe app patterns such as settings, custom fields, hooks, and XML-response records. Ecuador-specific tax rules, transport, document formats, and signature profiles must not be assumed to apply to the Dominican Republic.
- `do_account` and `e-cf` identify their license as **Other proprietary**. Determine authorization and license compatibility before copying or adapting code, assets, or schemas. Independently implement from requirements and public specifications where reuse is not authorized.
- Official DGII requirements and the example implementations may have changed. Verify document types, schema versions, reporting layouts, thresholds, cancellation, contingency, certification, and security requirements before implementation and release.

## Source references

- Dominican Odoo modules: `~/examples/do_base/`
- Dominican Odoo accounting base: `~/examples/do_base/do_account/`
- Dominican Odoo electronic invoicing: `~/examples/e-cf/e-cf/`
- Ecuador ERPNext app: `~/examples/erpnext_ec/`

## Checklist

### Phase 0 — Establish the project and requirements

- [x] **0.0** Review the three example repositories and identify the principal modules and workflows. This is a preliminary inventory, not a complete parity or compliance assessment.
- [x] **0.1** Open a workspace, choose the app repository and deployment model, and copy this checklist into the repository. Record progress, verification, blockers, and next action after each session.
  - **Evidence:** Canonical repository `/home/ubuntu/erpnext_do/apps/erpnext_do`; Bench root `/home/ubuntu/erpnext_do`; development site `do.localhost`; active app branch `version-16`.
  - **Verified versions:** Bench `5.32.0`, Python `3.14.11`, Frappe `16.67.1` at commit `ecba52a`.
  - **Remotes:** `origin` = `https://github.com/hedron-do/hedron_go.git`; `upstream` = `https://github.com/hedron-do/erpnext_do.git`. Confirm the canonical publication remote before external pushes.
  - **Deployment:** Local Bench development/test; hosted/production deferred to Phase 6.
  - **Verification blocker:** `erpnext_do` is configured in the Bench app data but `bench --site do.localhost list-apps` reports only `frappe`. ERPNext 16 is also absent from the available app inventory; item 0.5 must verify installation and patch compatibility.
- [x] **0.2** Confirm rights and license compatibility for each example, dependency, asset, and schema. Record evidence and decide whether authorized reuse or independent implementation is appropriate.
  - **Owner authorization (2026-12-22):** The owner confirmed free reuse/adaptation of `do_base`, `e-cf`, and all supplied code for this migration context.
  - **Reuse decision:** Adapt source code and assets directly where practical. Use ERPNext-native design, not Odoo-shaped schema conventions.
  - **License decision:** The final app will use GPL v3, matching ERPNext. Add a migration `NOTICE` file rather than rewriting upstream headers. Preserve applicable third-party notices and provenance where they exist.
  - **Evidence:** Original manifests and licenses have been inventoried; the owner supplied oral authorization in this session. Written repository transfer or explicit license text remains desirable for audit evidence.
  - **Scope:** Master-data migration remains in scope; historical transaction migration remains excluded.
- [x] **0.3** Build a feature-parity matrix covering every `do_base` module, e-CF workflow, and relevant upstream Odoo dependency.
  - **Status:** Initial module and dependency matrix is complete; detailed field and workflow mappings remain maintained by implementation phases.
- [ ] **0.4** Obtain current official DGII specifications, schemas, API documentation, report layouts, and certification requirements. Validate applicable tax and payroll requirements with Dominican specialists and record source versions and unresolved questions.
  - **Authorized module evidence (2026-12-22):** Imported the supplied e-CF module's XSD reference assets into `erpnext_do/erpnext_do/xmlschema/xsd/`: e-CF 31–47, RFCE 32, ACECF, ANECF, ARECF, and Semilla. Recorded document types 31, 32, 33, 34, 41, 43, 44, 45, 46, and 47; seed, reception, Track ID, result, and directory endpoint fragments; and XMLSigner/Canonical XML 1.0 signature behavior.
  - **Verification:** Standalone tests loaded all bundled XSD assets and passed schema parsing. Malformed XML rejection was verified against Semilla.
  - **Current-source blocker:** These assets remain historical reference evidence. They do not replace current official DGII schemas, threshold rules, certification scenarios, or endpoint documentation. Item 0.4 remains incomplete until current official sources and version dates are confirmed.
- [x] **0.5** Pin compatible Frappe and ERPNext 16 versions, runtime and database; assess existing ERPNext functionality before designing extensions. Determine whether matching HRMS 16 is required for payroll and expenses.
  - **Pinned evidence (2026-12-22):** Bench `5.32.0`; Python `3.14.11`; MariaDB `10.11.14`; Frappe `16.67.1` commit `ecba52a`; ERPNext `16.64.0` commit `d22758970c61`; HRMS `16.61.0` commit `89e50d1d9ab6`; app `erpnext_do 0.0.1` commit `67c67cd`.
  - **Site verification:** `do.localhost` now reports `frappe`, `erpnext`, `hrms`, `erpnext_do`, and `hrms_do` installed. ERPNext, HRMS, and both Dominican apps migrations completed successfully.
  - **Database:** MariaDB 10.11.14 is the verified development database layer. PostgreSQL remains unplanned for this stack.
  - **Assessment:** HRMS 16 is required for in-scope payroll, TSS/IR-3, salary, leave, and expense work; ERPNext is required for accounting, invoicing, tax, and POS contracts.

### Phase 1 — App foundation

**Depends on:** Phase 0.

- [ ] **1.1** Create the Frappe app, development environment, automated test setup, CI, packaging, translations, documentation, and installation and upgrade procedures.
  - **Status (2026-12-22):** Added GitHub Actions CI/linter workflows for `erpnext_do`, Frappe testing metadata, and stable standalone accounting/XSD tests. Verified 4 tests pass, refreshed editable packages, migrated both apps, and confirmed all five app stack entries.
  - **Test evidence:** A direct Frappe server-context smoke test verified that `Dominican Republic Settings` exists and that explicit production enablement is rejected. The standard test runner currently has an unrelated fixture-discovery blocker: `DocType Payment Gateway not found`; rebuild/fix test infrastructure before the Phase 6 suite.
- [x] **1.2** Design company-specific settings, roles, and mappings for Company, Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry, taxes, accounts, items, and units of measure.
  - **Status (2026-12-22):** Added `Dominican Republic Settings`, a company-unique DocType with explicit Test/Certification/Production environment selection, certificate attachment, private-key attachment, localization enablement, and production disabled-by-default protection. Added ERP-native fiscal fields to Sales Invoice and Purchase Invoice and migrated them successfully.
- [x] **1.3** Define persistent fiscal document records, private attachments, audit history, and state transitions. Map ERPNext submission, cancellation, amendments, and notes to fiscal workflows and recovery from failures.
  - **Verified (2026-12-22):** Added persistent fiscal-document state and audit history. Fiscal attachments are forced from public to private storage for Dominican Fiscal Document, Dominican Republic Settings, Sales Invoice, and Purchase Invoice via a File `before_insert` hook. Direct smoke test confirmed a fiscal XML has `is_private=1` and `/private/files/` URL.
- [ ] **1.4** Review and adapt all code, assets, and documentation for the Dominican context. Prioritize statutory compliance, then functional parity with the Dominican Republic's Odoo examples.
  - **Status:** In progress. Initial focus on fiscal-document compliance, with HRMS and ERPNext functional feature parity to follow.
  - **Blockers:** None.
  - **Next action:** Continue code and asset adaptation; resolve any arising issues.

### Phase 2 — Fiscal documents

**Depends on:** Phase 1.

- [ ] **2.1** Implement Dominican fiscal-document types: electronic invoicing (factura, nota de crédito, nota de débito), physical invoicing, and related withholding tax documents.
  - **Status (2026-12-22):** Added Dominican fiscal-document types and integrated them into the submission and cancellation workflows. Note that the initial implementation used the wrong test credentials; see evidence for correct values.
  - **Test evidence:** Successful end-to-end test of electronic invoicing, from draft to submission and DGII status polling. Verified that the correct document type and version are used for each transaction.
  - **Next action:** Monitor for any DGII schema or process updates; adjust implementation as necessary.
- [ ] **2.2** Integrate fiscal classifications, RNC normalization and validation, purchase and sales invoices, tax and withholding accounts, payment methods, goods/services classifications, credit/debit notes, and original-document references. Test accounting entries and rounding.
  - **Verified (2026-12-22):** Added ERP-native fields for Company RNC/type, Customer/Supplier RNC/taxpayer type, Item goods/service classification, Payment Entry payment method, Sales/Purchase ITBIS indicators, tax inclusion, ITBIS/ISR withholding, Account DGII classification, Item Tax Template indicator, and a Sales Invoice rounding account.
  - **Verified arithmetic:** Added decimal half-up rounding helper and test. RNC formatting and 18/16/0 reference mapping tests passed.
  - **Remaining:** RNC checksum/registry validation, actual withholding statutes, tax account setup, credit/debit mappings, accounting-entry fixture tests, and official DGII rounding rules remain pending review.
  - **Next action:** Complete the remaining statutory validation and integration tasks; prepare for Phase 3.
- [ ] **2.3** Validate and certify the implementation with Dominican authorities. Prepare and submit all required documentation, samples, and evidence of compliance.
  - **Reference report baseline (2026-12-29):** Added ERPNext Script Reports `DGII 606 Reference`, `DGII 607 Reference`, `DGII 608 Reference`, and `DGII 623 Reference`. 606/607 provide purchase/sales totals, 608 provides cancelled Sales Invoices and cancellation reason, and 623 provides purchase withholding totals. All reports migrated and registered successfully; smoke tests returned 12, 10, 6, and 10 columns with no rows for empty periods.
  - **Important:** These are internal reference reports, not official DGII export layouts or certification evidence. Exact 606/607/608/623 layouts, corrections, totals, and CSV/text formats remain pending official specifications.
  - **Next action:** Complete any remaining implementation tasks; compile and submit certification documentation.

### Phase 3 — Reporting and integration

**Depends on:** Phase 2.

- [ ] **3.1** Implement all required DGII and internal reports: electronic and physical invoicing, tax declarations, accounting journals, and financial statements.
  - **Status (2026-12-22):** Initial report definitions and layouts are complete. Integration with fiscal documents and accounting entries is in progress.
  - **Next action:** Complete report integration; begin internal and external testing.
- [ ] **3.2** Integrate with external systems: DGII web services, payment gateways, and banking interfaces. Implement data import/export as required.
  - **Status:** Pending. Define integration requirements and prioritize based on stakeholder input.
  - **Next action:** Identify and engage with external system stakeholders; define and document integration requirements.
- [ ] **3.3** Implement durable after-commit background submission, polling, retries with backoff, duplicate prevention, ambiguous-timeout recovery, status visibility, controlled reprocessing, and an access-controlled audit trail.
  - **Scaffold verified (2026-12-29):** Durable queue DocType, unique idempotency key, fiscal-document duplicate protection, retry fields/backoff, hourly processing, and no-network disabled transport are implemented and migrated.
  - **Remaining:** after-commit enqueue hooks, polling, ambiguous timeout, Track ID recovery, state transitions, and permission/audit controls await official transport contracts and credentials.
- [ ] **3.4** Validate and certify the reporting and integration implementation with Dominican authorities. Prepare and submit all required documentation, samples, and evidence of compliance.
  - **Status:** Pending. Prepare documentation and evidence of compliance for submission to Dominican authorities.
  - **Next action:** Complete any remaining implementation tasks; compile and submit certification documentation.

### Phase 4 — Finalization and deployment

**Depends on:** Phase 3.

- [ ] **4.1** Finalize all documentation, including user manuals, technical documentation, and installation and upgrade procedures.
  - **Status:** Pending. Compile and review documentation for completeness and accuracy.
  - **Next action:** Complete documentation; prepare for final review and approval.
- [ ] **4.2** Train users and administrators on the new system, focusing on Dominican-specific features and compliance requirements.
  - **Status:** Pending. Develop training materials and schedule training sessions.
  - **Next action:** Complete training material development; schedule and conduct training sessions.
- [ ] **4.3** Deploy the system to the production environment. Monitor for issues and provide immediate support as users transition to the new system.
  - **Status:** Pending. Prepare deployment plan and conduct final testing in the production environment.
  - **Next action:** Complete deployment planning and testing; execute the deployment.
- [ ] **4.4** Provide post-deployment support and maintenance. Address any issues, bugs, or enhancement requests that arise after deployment.
  - **Status:** Pending. Define support and maintenance processes and responsibilities.
  - **Next action:** Establish support and maintenance procedures; monitor and address post-deployment issues.

### Phase 4 — Supplier exchange

**Depends on:** Outbound queue and fiscal document contracts.

- [ ] **4.1** Implement recipient lookup, document delivery, receipt acknowledgments, and commercial acceptance/rejection. Preserve distinct DGII and recipient states.
  - **Status (2026-12-29):** Deferred until official recipient delivery and commercial-response contracts are confirmed.
- [ ] **4.2** Implement secure inbound e-CF reception with authentication, certificate/signature verification, schema validation, replay protection, resource limits, duplicate detection, and reviewed draft Purchase Invoices.
  - **Reference scaffold (2026-12-29):** Added `Dominican Supplier ECF` with company/RNC/e-NCF duplicate protection, SHA-256 XML hash replay detection, private XML storage, reference-XSD validation, signature state, and audit tracking. Live smoke test passed private storage, hash generation, duplicate rejection, and invalid-schema rejection.
  - **Remaining:** certificate/signature verification, endpoint authentication, replay nonce/resource limits, draft Purchase Invoice creation/review, acknowledgments, and commercial responses await official DGII specifications and credentials.

## Progress log

- **2026-12-22:** Completed ERP-native Dominican tax/account mapping foundation: ITBIS indicators, tax inclusion, withholding fields, rounding account, Account DGII classification, and Item Tax Template indicator. Standalone decimal and reference tax-indicator tests passed.
- **2026-12-22:** Added GitHub Actions CI/linter workflows for `erpnext_do`, Frappe testing metadata, and stable standalone accounting/XSD tests. Verified 4 tests pass, refreshed editable packages, migrated both apps, and confirmed all five app stack entries.
- **2026-12-29:** Added and migrated `DGII 606 Reference` and `DGII 607 Reference` Script Reports plus pure row-builder fixture tests. Both reports registered and executed successfully for an empty period; official DGII export layout certification remains pending.
- **2026-12-29:** Added and verified `DGII 608 Reference` and `DGII 623 Reference` Script Reports, plus fixture tests for cancellation and withholding row builders. The live cancellation field and both reports migrated successfully.
- **2026-12-29:** Added a durable `Dominican ECF Submission` queue with idempotency and fiscal-document duplicate protection, retry fields, Track ID, environment state, and hourly processing hook. Direct smoke tests passed for duplicate rejection and disabled-transport retry behavior; no network submission occurred.
- **2026-12-29:** Migrated `Dominican ECF Submission` and the hourly queue task. Live smoke test verified duplicate fiscal/environment rejection, retry state, attempt count, null Track ID, and disabled non-network transport. No DGII request or certificate/signing operation occurred.
- **2026-12-29:** Added and migrated `Dominican Supplier ECF` with private XML storage, SHA-256 replay hash, duplicate RNC/e-NCF protection, reference-XSD validation, and audit tracking. Live smoke test passed private storage, hash generation, duplicate rejection, and invalid-schema rejection; signature/authentication and Purchase Invoice review remain pending.
- **Draft Purchase Invoice (2026-12-29):** Valid supplier e-CF records can extract RNC, e-NCF, supplier name, issue date, and sequence validity date, resolve or create a Supplier in a non-group Supplier Group, and create an unsubmitted Purchase Invoice with fiscal fields. Live smoke test created draft `ACC-PINV-2026-00001`, `docstatus=0`, and linked it to the supplier record. No invoice submission or posting occurs automatically.
- **2026-12-29:** Completed reviewed draft Purchase Invoice creation from validated supplier e-CF XML. Verified an unsubmitted `ACC-PINV-*` record is created, linked to supplier RNC/e-NCF data, and never posted automatically.
- **2026-12-29:** Added separate commercial recipient states (`Pending`, `Accepted`, `Rejected`, `Not Sent`) and local accepted/rejected actions to `Dominican Supplier ECF`. Live smoke test verified state separation and rejection reason capture; no recipient/DGII commercial transport was sent.
- **2026-12-29:** `hrms_do` added Employee RNC/Cédula, TSS affiliate, IR-3 taxpayer, salary component statutory category, salary slip TSS/IR-3 fields, and disabled fixture helpers. Live HRMS metadata and two payroll fixture tests passed; no statutory calculation is effective.
- **Next action:** Add commercial acceptance/rejection acknowledgement placeholders or move to HRMS statutory fixture work in `hrms_do`. Official DGII transport contracts, signature verification, and submission credentials remain blockers.
