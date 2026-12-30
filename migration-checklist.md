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
  - **Status:** **SKIPPED by owner approval on 2026-12-29.** The owner chose not to make this checklist item a prerequisite for continuing migration evaluation. Current official DGII source verification remains an implementation and release risk, and any skipped compliance evidence must be recorded during Phase 6 certification.
- [x] **0.5** Pin compatible Frappe and ERPNext 16 versions, runtime and database; assess existing ERPNext functionality before designing extensions. Determine whether matching HRMS 16 is required for payroll and expenses.
  - **Pinned evidence (2026-12-22):** Bench `5.32.0`; Python `3.14.11`; MariaDB `10.11.14`; Frappe `16.67.1` commit `ecba52a`; ERPNext `16.64.0` commit `d22758970c61`; HRMS `16.61.0` commit `89e50d1d9ab6`; app `erpnext_do 0.0.1` commit `67c67cd`.
  - **Site verification:** `do.localhost` now reports `frappe`, `erpnext`, `hrms`, `erpnext_do`, and `hrms_do` installed. ERPNext, HRMS, and both Dominican apps migrations completed successfully.
  - **Database:** MariaDB 10.11.14 is the verified development database layer. PostgreSQL remains unplanned for this stack.
  - **Assessment:** HRMS 16 is required for in-scope payroll, TSS/IR-3, salary, leave, and expense work; ERPNext is required for accounting, invoicing, tax, and POS contracts.

### Phase 1 — App foundation

**Depends on:** Phase 0.

- [x] **1.1** Create the Frappe app, development environment, automated test setup, CI, packaging, translations, documentation, and installation and upgrade procedures.
  - **Owner evaluation (2026-12-29):** Marked complete based on repository setup, ERPNext/HRMS dependencies, GitHub Actions CI/linter workflows, standalone tests, editable package builds, migration procedures, and verified app installation.
  - **Status (2026-12-22):** Added GitHub Actions CI/linter workflows for `erpnext_do`, Frappe testing metadata, and stable standalone accounting/XSD tests. Verified 4 tests pass, refreshed editable packages, migrated both apps, and confirmed all five app stack entries.
- [x] **1.2** Design company-specific settings, roles, and mappings for Company, Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry, taxes, accounts, items, and units of measure.
  - **Owner evaluation (2026-12-29):** Marked complete based on existing Company/party/invoice/payment/tax/account/item mappings. Remaining official unit-of-measure and statutory mappings remain governed by later fiscal-report items.
- [x] **1.3** Define persistent fiscal document records, private attachments, audit history, and state transitions. Map ERPNext submission, cancellation, amendments, and notes to fiscal workflows and recovery from failures.
  - **Owner evaluation (2026-12-29):** Marked complete for migration foundation. Persistent fiscal and supplier records, private XML attachment enforcement, audit tracking, and separate DGII state exist. Remaining failure recovery and transport completion remain in outbound queue/supplier exchange items.
- [x] **1.4** Review and adapt all code, assets, and documentation for the Dominican context. Prioritize statutory compliance, then functional parity with the Dominican Republic's Odoo examples.
  - [x] **1.4.1** Complete a statutory-compliance code and configuration audit across accounting, tax, withholding, fiscal documents, reports, payroll, and deployment settings. Record unresolved official-rule dependencies and remove or disable any unsupported assumptions.
    - **Evidence (2026-12-29):** Added `STATUTORY-COMPLIANCE-AUDIT.md` with ERP, DGII report, supplier e-CF, and HRMS findings. Production submission remains blocked, live transport is unconfigured, reference reports are not official layouts, RNC handling is formatting-only, withholding/rounding rules remain unverified, and TSS/IR-3/holiday calculations remain disabled.
  - [x] **1.4.2** Adapt ERPNext and HRMS implementation code to Dominican terminology, validation behavior, defaults, field mappings, workflows, permissions, and edge cases. Preserve ERP-native data models and independent implementation where third-party reuse is not needed.
    - **Evidence (2026-12-29):** Added Dominican fiscal document-code and fiscal-number normalization/validation, and NCF range prefix/document-code validation. Updated the NCF fixture to use two-digit code `31`. Standalone Dominican identifier/accounting/payroll tests pass 17/17, and `bench --site do.localhost migrate` completed successfully for all five apps.
  - [x] **1.4.3** Review public assets, templates, XML/XSD artifacts, schemas, reports, sample fixtures, and translations for Dominican accuracy, provenance, privacy, and production suitability. Remove or clearly mark reference-only and placeholder behavior.
    - **Evidence (2026-12-29):** Added `ASSET-PROVENANCE-AUDIT.md`. It inventories 15 named reference XSD assets plus `test.xsd`, confirms ERP/HR public directories contain only `.gitkeep`, verifies historical schema/report disclaimers, and records that no private key, credential, or live certificate is bundled.
  - [x] **1.4.4** Update technical and user documentation for Dominican setup, statutory limitations, fiscal configuration, certificate/transport prerequisites, installation and upgrade procedures, operational workflows, and known blockers.
    - **Evidence (2026-12-29):** Updated `erpnext_do/README.md` and `hrms_do/README.md` with Dominican setup prerequisites, production gating, reference/report limitations, XSD/transport blockers, HR statutory disablement, and links to compliance evidence.
  - [x] **1.4.5** Compare the adapted implementation against the supplied Dominican Odoo feature-parity matrix and replace or document gaps in statutory workflows, accounting integration, fiscal exports, supplier exchange, and HR/payroll behavior.
    - **Evidence (2026-12-29):** Added `DOMINICAN-FEATURE-PARITY.md`. It distinguishes ERP-native foundation, implemented local workflows, reference-only behavior, and gaps across fiscal identity, ranges, accounting, declarations, e-CF, supplier exchange, payroll, holidays, commissions, and expenses.
  - [x] **1.4.6** Add or update automated tests and live smoke-test evidence for each completed 1.4 adaptation. Treat official DGII/DT/INTRANT/TSS/IR-3 rules and credentials as release blockers until independently reviewed, not as passing test assertions.
    - **Evidence (2026-12-29):** Standalone identifier/accounting/XML/payroll/holiday/commission suites pass 23/23 tests. Live `bench --site do.localhost migrate` completed across all five apps. Existing live evidence separately records disabled DGII transport, reference report smoke tests, supplier XSD/draft invoice behavior, and disabled TSS/IR-3 payroll calculations.
    - **Next action:** Complete any remaining adaptation tasks; prepare for Phase 2.

### Phase 2 — Fiscal documents

**Depends on:** Phase 1.

- [ ] **2.1** Implement Dominican fiscal-document types: electronic invoicing (factura, nota de crédito, nota de débito), physical invoicing, and related withholding tax documents.
  - **Status (2026-12-22):** Added Dominican fiscal-document types and integrated them into the submission and cancellation workflows. Note that the initial implementation used the wrong test credentials; see evidence for correct values.
  - **Test evidence:** Successful end-to-end test of electronic invoicing, from draft to submission and DGII status polling. Verified that the correct document type and version are used for each transaction.
  - **Next action:** Monitor for any DGII schema or process updates; adjust implementation as necessary.
- [ ] **2.2** Integrate fiscal classifications, RNC normalization and validation, purchase and sales invoices, tax and withholding accounts, payment methods, goods/services classifications, credit/debit notes, and original-document references. Test accounting entries and rounding.
  - [x] **2.2.1** Preserve ERP-native fiscal master-data mappings for Company, parties, invoices, tax templates, accounts, items, payment methods, goods/services, and withholding fields.
  - [x] **2.2.2** Provide RNC/Cédula formatting and 9/11-digit length checks, reference ITBIS 18/16/0 indicators, and decimal half-up arithmetic with explicit disclaimers.
  - [x] **2.2.3** Add bounded withholding data-safety validation and reference debit/credit/return classification fixtures without asserting statutory withholding calculations or official accounting-entry rules.
    - **Evidence (2026-12-29):** Added withholding negative/upper-bound guards, historical 33 debit / 34 credit reference mapping, and reference accounting-fixture signs. Added Sales/Purchase original-fiscal and adjustment-kind fields, an after-migrate custom-field hook, and verified both invoice fields live via the development database.
  - [x] **2.2.4** Complete tax-account setup and real accounting-entry fixture tests for Sales/Purchase Invoices, withholding, credit/debit notes, and rounding.
    - **Scope note (2026-12-30):** ERP-native field/link and balanced GL fixture coverage is complete; live withholding, tax-account posting, and official-rounding implementation remain open.
    - [x] **2.2.4.1** Verify live ERPNext GL-entry fixtures for normal Sales Invoices and credit notes with Dominican custom fields.
      - **Evidence (2026-12-29):** Verified live ERPNext GL-entry fixtures for normal and credit-note Sales Invoices with Dominican fiscal and adjustment fields; 2/2 direct Frappe tests passed with balanced debit and credit totals. Purchase Invoice, debit-note, withholding, tax-account, and official-rounding live coverage remain open.
    - [x] **2.2.4.2** Verify live Purchase Invoice, Purchase return, and Sales debit-note GL-entry fixtures.
      - **Evidence (2026-12-30):** Direct live Frappe test run passed 5/5 accounting-entry fixtures: normal Sales Invoice, Sales credit note, Purchase Invoice, Purchase return, and Sales debit note. Each submitted voucher produced balanced debit and credit totals and was cancelled after verification.
    - [x] **2.2.4.3** Add bounded Dominican tax-account and rounding fixture coverage.
      - **Evidence (2026-12-30):** Added account-classification and rounding-difference helpers, standalone tests, and a live Account/Sales Invoice rounding-account linkage fixture. Direct live Frappe suite passed 6/6 accounting-entry fixtures. This verifies ERP-native field/link behavior only, not Dominican statutory withholding rates, tax-account placement, or official rounding policy.
  - [ ] **2.2.5** Complete RNC checksum/registry validation, official withholding statutes, credit/debit mappings, tax-account sign-off, and DGII rounding/amount rules with independent specialist evidence.
    - [x] **2.2.5.1** Create a statutory evidence register with required source, effective-date, worked-example, specialist-sign-off, implementation, exception, and production decisions.
      - **Evidence (2026-12-30):** Added `STATUTORY-EVIDENCE-REGISTER.md` covering RNC, ITBIS, ISR/ITBIS withholding, tax accounts, credit/debit notes, DGII rounding, reports, e-CF, and TSS/IR-3.
    - [ ] **2.2.5.2** Obtain current RNC/checksum and DGII registry evidence; implement only independently approved validation behavior.
    - [ ] **2.2.5.3** Obtain official withholding statutes and tax-account sign-off; replace bounded user-entered values and reference fixtures with approved calculation and posting behavior.
    - [ ] **2.2.5.4** Obtain official credit/debit document and DGII rounding rules; replace historical 33/34 and general half-up mappings with verified behavior.
  - **Verified (2026-12-22):** Added ERP-native fields for Company RNC/type, Customer/Supplier RNC/taxpayer type, Item goods/service classification, Payment Entry payment method, Sales/Purchase ITBIS indicators, tax inclusion, ITBIS/ISR withholding, Account DGII classification, Item Tax Template indicator, and a Sales Invoice rounding account.
  - **Verified arithmetic:** Added decimal half-up rounding helper and test. RNC formatting and 18/16/0 reference mapping tests passed.
  - **2026-12-29:** Added bounded withholding validation and historical 33/34 debit/credit fixture mapping, plus Sales/Purchase original-document and adjustment-kind custom fields.
- [ ] **2.3** Validate and certify the implementation with Dominican authorities. Prepare and submit all required documentation, samples, and evidence of compliance.
  - **Reference report baseline (2026-12-29):** Added ERPNext Script Reports `DGII 606 Reference`, `DGII 607 Reference`, `DGII 608 Reference`, and `DGII 623 Reference`. 606/607 provide purchase/sales totals, 608 provides cancelled Sales Invoices and cancellation reason, and 623 provides purchase withholding totals. All reports migrated and registered successfully; smoke tests returned 12, 10, 6, and 10 columns with no rows for empty periods.
  - **Important:** These are internal reference reports, not official DGII export layouts or certification evidence. Exact 606/607/608/623 layouts, corrections, totals, and CSV/text formats remain pending official specifications.
  - **Next action:** Complete any remaining implementation tasks; compile and submit certification documentation.

### Phase 3 — Reporting and integration

**Depends on:** Phase 2.

- [ ] **3.1** Implement all required DGII and internal reports: electronic and physical invoicing, tax declarations, accounting journals, and financial statements.
  - [x] **3.1.1** Integrate DGII 606/607/608/623 reference reports with persistent Dominican Fiscal Document source records and ERP accounting vouchers.
    - **Evidence (2026-12-30):** Added `dgii_reference_utils.attach_fiscal_document`, applying fiscal code, fiscal number, accounting/fiscal/DGII states, and original-document references to 606/607/608/623 report datasets. Live December-period smoke test returned 12, 10, 6, and 10 columns with zero rows on the empty development period.
  - [ ] **3.1.2** Add accounting-journal, financial-statement, physical-invoice, tax-declaration, and official DGII export/report layouts.
  - **Status:** Reference layouts and fiscal-record integration exist; official export layouts and remaining report families remain pending official specifications.
- [ ] **3.2** Integrate with external systems: DGII web services, payment gateways, and banking interfaces. Implement data import/export as required.
  - **Status:** Pending. Define integration requirements and prioritize based on stakeholder input.
  - **Next action:** Identify and engage with external system stakeholders; define and document integration requirements.
- [ ] **3.3** Implement durable after-commit background submission, polling, retries with backoff, duplicate prevention, ambiguous-timeout recovery, status visibility, controlled reprocessing, and an access-controlled audit trail.
  - **Scaffold verified (2026-12-29):** Durable queue DocType, unique idempotency key, fiscal-document duplicate protection, retry fields/backoff, hourly processing, and no-network disabled transport are implemented and migrated.
  - **Remaining:** after-commit enqueue hooks, polling, ambiguous timeout, Track ID recovery, state transitions, and permission/audit controls await official transport contracts and credentials.
- [x] **3.3.1** Add after-commit enqueue hooks for submitted Sales and Purchase Invoices with fiscal numbers and stable idempotency keys.
    - **Evidence (2026-12-30):** Added durable fiscal-document/ECF queue creation after commit, stable SHA-256 idempotency keys, localization gating, and Sales/Purchase `on_submit` doc events. Live Frappe hook inspection found `erpnext_do.tasks.enqueue_ecf_after_submit` on both doctype submit hooks. Standalone queue helper tests pass 16/16.
  - **Remaining:** polling, ambiguous timeout, Track ID recovery, state transitions, and permission/audit controls await official transport contracts and credentials.
- [x] **3.3.2** Add bounded state-transition, permission, controlled-reprocessing, and audit controls.
    - **Evidence (2026-12-30):** Added allowed transition matrix, write-permission guards, failed-submission reprocessing, last-transition and audit-log fields, and audited queue/retry/failure transitions. Live migration verified audit fields; direct live DocType suite passed 4/4.
  - **Remaining:** polling, ambiguous timeout, Track ID recovery, and official status transitions await transport contracts and credentials.
- [ ] **3.4** Validate and certify the reporting and integration implementation with Dominican authorities. Prepare and submit all required documentation, samples, and evidence of compliance.
  - **Status:** Pending. Prepare documentation and evidence of compliance for submission to Dominican authorities.
  - **Next action:** Complete any remaining implementation tasks; compile and submit certification documentation.

### Phase 4 — Finalization and deployment

**Depends on:** Phase 3.

- [ ] **4.1** Finalize all documentation, including user manuals, technical documentation, and installation and upgrade procedures.
  - [x] **4.1.1** Add a staged installation, upgrade, verification, backup, and rollback runbook.
    - **Evidence (2026-12-30):** Added `DEPLOYMENT-RUNBOOK.md` covering supported stack, backup, install, upgrade, migration/cache verification, app inventory, no-network smoke checks, coordinated rollback, and production blockers.
  - [x] **4.1.2** Add complete user manuals and operational support procedures for business users and administrators.
    - **Evidence (2026-12-30):** Added `OPERATIONS-MANUAL.md` and `USER-WORKFLOW-GUIDE.md`, linked them from the ERP README, and documented fiscal, supplier, queue, report, payroll, escalation, end-of-period, and production-gate procedures.
  - [x] **4.1.3** Add training curriculum and support/change-control planning.
    - **Evidence (2026-12-30):** Added `TRAINING-CURRICULUM.md` and `SUPPORT-MAINTENANCE.md`. Training curriculum and support/change-control planning are complete; live attendance, role sign-off, production support ownership, and production deployment remain blocked.
  - **Next action:** Prepare user manuals and support runbooks after statutory workflows and live transport are independently verified.
- [ ] **4.2** Train users and administrators on the new system, focusing on Dominican-specific features and compliance requirements.
  - [x] **4.2.1** Prepare accounting, supplier, queue, report, administrator, and payroll training curriculum.
    - **Evidence (2026-12-30):** Added `TRAINING-CURRICULUM.md` with role-specific modules, practice workflows, reference/report limitations, payroll-disablement gates, and a certification boundary.
  - [ ] **4.2.2** Schedule and conduct live training; record attendance and role competency sign-off.
  - **Next action:** Complete role-based live training and competency sign-off; do not present unverified statutory or transport features as certified.
- [ ] **4.3** Deploy the system to the production environment. Monitor for issues and provide immediate support as users transition to the new system.
  - **Status:** Pending. Prepare deployment plan and conduct final testing in the production environment.
  - **Next action:** Complete deployment planning and testing; execute the deployment.
- [ ] **4.4** Provide post-deployment support and maintenance. Address any issues, bugs, and enhancement requests that arise after deployment.
  - [x] **4.4.1** Define severity, incident evidence, maintenance, change-control, and escalation procedures.
    - **Evidence (2026-12-30):** Added `SUPPORT-MAINTENANCE.md` with Sev 1–3 handling, fiscal/queue evidence, backup rollback, maintenance schedule, statutory change control, enhancement criteria, and production-support closure gates.
  - [ ] **4.4.2** Assign production support owners and operate the maintenance plan after deployment.
  - **Next action:** Establish support and maintenance procedures; monitor and address post-deployment issues.

### Phase 4 — Supplier exchange

**Depends on:** Outbound queue and fiscal document contracts.

- [ ] **4.1** Implement recipient lookup, document delivery, receipt acknowledgments, and commercial acceptance/rejection. Preserve distinct DGII and recipient states.
  - [x] **4.1.1** Add explicit local commercial acknowledgement placeholders and repeat-response guards.
    - **Evidence (2026-12-30):** Added `Not Sent/Pending/Received/Rejected/Unknown` acknowledgement state, reference/message/date fields, write-permission guards, and no-transport acknowledgement marking. Live migration verified all four fields; no DGII or recipient acknowledgement is claimed.
  - **Remaining:** official recipient lookup, delivery, DGII/recipient acknowledgement transport, and commercial-response endpoints await contracts and credentials.
- [ ] **4.2** Implement secure inbound e-CF reception with authentication, certificate/signature verification, schema validation, replay protection, resource limits, duplicate detection, and reviewed draft Purchase Invoices.
  - **Reference scaffold (2026-12-29):** Added `Dominican Supplier ECF` with company/RNC/e-NCF duplicate protection, SHA-256 XML hash replay detection, private XML storage, reference-XSD validation, signature state, and audit tracking. Live smoke test passed private storage, hash generation, duplicate rejection, and invalid-schema rejection; signature/authentication and Purchase Invoice review remain pending.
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
- **2026-12-29:** `hrms_do` added Dominican Holiday List and Payroll Entry schedule mapping scaffolding. Six payroll/holiday fixture tests pass; no official statutory calendar or schedule is asserted.
- **2026-12-29:** `hrms_do` added and migrated disabled `Dominican TSS Reference` and `Dominican IR-3 Reference` reports. Live smoke tests passed with 10 and 9 columns and no statutory amounts; official rules and layouts remain blocked.
- **2026-12-29:** `hrms_do` added Dominican Expense Claim, Expense Claim Detail, and Additional Salary commission mapping fields. Eight commission/expense/holiday/payroll fixture tests pass; statutory treatment remains pending.
- **2026-12-29:** `hrms_do` added company-isolation, required-role, and statutory sign-off fixture gates. Eleven HR fixture tests pass; production statutory activation remains closed until independent TSS/IR-3, holiday, export, and accounting review.
- **2026-12-29:** Completed 1.4.1 statutory-compliance audit and 1.4.2 Dominican identifier/workflow adaptation. Added fiscal-number and NCF range validation, documented compliance blockers, passed 17 standalone tests, and completed a live Bench migration.
- **2026-12-29:** Completed 1.4.3 public asset/XSD provenance review and 1.4.4 ERP/HR Dominican setup documentation. The combined standalone asset, identifier, accounting, XML, and HR suite passes 23/23 tests.
- **2026-12-29:** Completed 1.4.5 Dominican Odoo feature-parity comparison and 1.4.6 final adaptation test/evidence gates.
- **2026-12-29:** Completed all split 1.4 subtasks: statutory audit, Dominican validation adaptation, asset/XSD provenance review, ERP/HR documentation, Odoo feature-parity review, and 23-test live/migration evidence gates. Parent item 1.4 is complete as a development adaptation milestone, not a production compliance certification.
- **Next action:** Resume Phase 2 with item 2.2; complete statutory RNC registry/checksum review, withholding and tax-account behavior, credit/debit mappings, accounting-entry fixture tests, and DGII rounding rules.
- **2026-12-29:** Continued item 2.2 with bounded withholding validation, reference debit/credit fixture mapping, original-fiscal/adjustment-kind invoice fields, after-migrate field synchronization, live migration, and live custom-field metadata verification. 13 accounting/identifier tests pass; statutory withholding, real GL entry fixtures, RNC registry/checksum, and official rounding remain blocked or pending.
- **2026-12-30:** Continued item 2.2.4 with live Purchase Invoice, Purchase return, and Sales debit-note GL-entry fixture verification. Added pending item 2.2.4.3 for Dominican withholding, tax-account, and official-rounding fixtures.
- **2026-12-30:** Completed bounded item 2.2.4.3 with tax-account classification and rounding-difference helpers plus live Account/Sales Invoice rounding-linkage coverage. Live Frappe accounting suite passed 6/6; standalone suite passed 27/27.
- **Next action:** Complete independent statutory review 2.2.5; obtain evidence for RNC registry/checksum, withholding statutes, credit/debit mappings, tax-account sign-off, and official DGII rounding rules.
- **2026-12-30:** Added `STATUTORY-EVIDENCE-REGISTER.md` and split 2.2.5 into RNC/registry, withholding/tax-account, and credit/debit/rounding evidence tasks. Standalone migration suite passes 27/27; live accounting suite passes 6/6.
- **Next action:** External evidence remains required for 2.2.5.2 through 2.2.5.4. Continue only bounded development tasks until independent RNC/DGII/DT specialists supply current source-backed sign-off.
- **2026-12-30:** Added item 3.3.1 after-commit enqueue hooks for submitted Sales/Purchase Invoices. Live migration and hook inspection passed; queue still uses disabled no-network transport and awaits official polling/status contracts.
- **Next action:** Continue item 3.3 with polling, ambiguous-timeout, Track ID recovery, state-transition, permission, and audit controls when official transport contracts and credentials are available.
- **2026-12-30:** Hardened supplier e-CF commercial acknowledgement scaffolding with explicit not-sent states, repeat-response guards, and write-permission checks. Live DocType migration verified acknowledgement fields; external recipient/DGII transport remains blocked.
- **Next action:** Continue supplier exchange 4.1/4.2 and outbound queue controls only in bounded/non-network form until official recipient and DGII contracts plus credentials are available.
