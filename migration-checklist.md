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
- [ ] **0.3** Build a feature-parity matrix covering every `do_base` module, e-CF workflow, and relevant upstream Odoo dependency. Record inputs, outputs, permissions, scheduled jobs, tests, missing behavior, and ERPNext equivalents or explicit exclusions.
  - **Status:** Initial module and dependency matrix completed on 2026-12-22. Detailed fields, permissions, cron schedules, fixtures, and ERPNext native mappings remain maintenance work during implementation.
  - **Initial evidence (2026-12-22):**

  | Source module | Principal behavior inventory | ERPNext 16 target/equivalent | Initial disposition |
  |---|---|---|---|
  | `do_account` | NCF sequences, fiscal fields/workflows, withholdings, DGII 606/607/608/623/IR-17/IT-1/Anexo A reports, accounting settings and partner/account/tax mappings. | Company-specific custom fields/DocTypes, Sales/Purchase Invoice, taxes, Payment Entry, and fiscal report exports. | Implement independently after license gate and official DGII data contracts. |
  | `do_currency_rate_live` | Scheduled official Dominican exchange-rate synchronization and provider views. | Currency Exchange record/scheduled sync or equivalent integration. | 5.2: require verified provider, no silent fallback. |
  | `do_dgii_rnc_sync` | RNC/DGII partner synchronization and partner validation views/cron. | Supplier/Customer RNC fields and scheduled secure synchronization. | 5.1: safe updates and stale-data handling. |
  | `do_expense` | Dominican expense views and workflow extensions. | ERPNext Expense Claim or HRMS Expense components. | 5.3; exact HRMS 16 dependency and statutory review required. |
  | `do_import` | Dominican controlled import tools for sales, purchase, and stock data. | Server-side import/export APIs and reviewed import tooling. | 5.4; historical migration remains excluded; controlled imports need fiscal validation. |
  | `do_payroll` | TSS, IR-3, salary structures, work entries, holidays, contracts, and payslip extensions. | HRMS 16 payroll/salary and fiscal export components, if compatible. | 5.3; specialist review and exact statutory rules required. |
  | `do_pos` | Dominican POS fields/control/receipt behavior. | ERPNext POS/HR-compatible POS features and print formats. | 5.4; preserve server-side fiscal controls. |
  | `link_tracker_qrcode` | QR link templates and tracked-link downloads. | Web routes/print assets or ERPNext link-tracking equivalent. | 5.4; assess only after core fiscal scope. |
  | `e-cf/e-cf` | Certificates, environment/settings, e-CF signing, Track ID, XML views/reports, sequences, product/UOM mappings, and cron submission. | Fiscal document/attachment/audit DocTypes, signatures, background jobs, inbound/outbound web services, QR/print formats. | 3.x: independently implement from current DGII specs; no proprietary code reuse. |
  | Upstream Odoo dependencies | `l10n_do`, `accountant`, `account_reports`, `l10n_do_reports`, payroll, stock, POS, and reporting modules. | ERPNext/HRMS native counterparts plus explicit customizations. | Record native behavior before designing extensions; do not assume Odoo parity or install Odoo dependencies in Frappe. |
- [ ] **0.4** Obtain current official DGII specifications, schemas, API documentation, report layouts, and certification requirements. Validate applicable tax and payroll requirements with Dominican specialists and record source versions and unresolved questions.
  - **Status (2026-12-22):** Waiting for owner-provided workspace attachments or secure links containing official DGII specifications, sandbox credentials, certificates, test RNCs, and certification instructions.
  - **Proceeding safely:** Use the pinned stack to build settings, records, test infrastructure, and behavior scaffolding. Do not implement DGII compliance assertions or production submission until source versions are attached and reviewed.
- [x] **0.5** Pin compatible Frappe and ERPNext 16 versions, runtime and database; assess existing ERPNext functionality before designing extensions. Determine whether matching HRMS 16 is required for payroll and expenses.
  - **Pinned evidence (2026-12-22):** Bench `5.32.0`; Python `3.14.11`; MariaDB `10.11.14`; Frappe `16.67.1` commit `ecba52a`; ERPNext `16.64.0` commit `d22758970c61`; HRMS `16.61.0` commit `89e50d1d9ab6`; app `erpnext_do 0.0.1` commit `67c67cd`.
  - **Site verification:** `do.localhost` now reports `frappe`, `erpnext`, `hrms`, and `erpnext_do` installed. ERPNext and HRMS migrations completed successfully.
  - **Database:** MariaDB 10.11.14 is the verified development database layer. PostgreSQL remains unplanned for this stack.
  - **Assessment:** HRMS 16 is required for in-scope payroll, TSS/IR-3, salary, leave, and expense work; ERPNext is required for accounting, invoicing, tax, and POS contracts.

### Phase 1 — App foundation

**Depends on:** Phase 0.

- [ ] **1.1** Create the Frappe app, development environment, automated test setup, CI, packaging, translations, documentation, and installation and upgrade procedures.
  - **Status (2026-12-22):** App repository, Bench, development site, ERPNext 16, HRMS 16, MariaDB, migration checklist, GPL-v3/NOTICE, and test configuration are active. The app is installed and migrated on `do.localhost`.
  - **Test evidence:** A direct Frappe server-context smoke test verified that `Dominican Republic Settings` exists and that explicit production enablement is rejected. The standard test runner currently has an unrelated fixture-discovery blocker: `DocType Payment Gateway not found`; rebuild/fix test infrastructure before the Phase 6 suite.
- [ ] **1.2** Design company-specific settings, roles, and mappings for Company, Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry, taxes, accounts, items, and units of measure.
  - **Status (2026-12-22):** Added `Dominican Republic Settings`, a company-unique DocType with explicit Test/Certification/Production environment selection, certificate attachment, private-key attachment, localization enablement, and production disabled-by-default protection. Direct server smoke validation passed: production was rejected when `enable_production` was false.
- [ ] **1.3** Define persistent fiscal document records, private attachments, audit history, and state transitions. Map ERPNext submission, cancellation, amendments, and notes to fiscal workflows and recovery from failures.
  - **Verified (2026-12-22):** Added `Dominican Fiscal Document` with company isolation, source document reference, fiscal number, original-document reference, XML attachment field with private-file enforcement pending, Track ID, failure message, and separate ERP accounting, fiscal workflow, and DGII states. Smoke tests rejected duplicate fiscal numbers and inconsistent accepted-DGII/cancelled-accounting state. Audit changes are enabled.

### Phase 2 — Dominican accounting and NCF

**Depends on:** Phase 1.

- [ ] **2.1** Implement company-specific approved NCF/e-NCF document types and range configuration, expiration, overlap and uniqueness checks, low-stock alerts, and atomic allocation. Define consumption, rollback, cancellation, and reconciliation behavior; test concurrency and company isolation.
  - **Status (2026-12-22):** Beginning with ERPNext-native range configuration and atomic allocation. Implementation does not claim DGII approval and can proceed without schemas, certificates, or keys.
  - **Verified (2026-12-22):** Migrated `NCF Range` to `do.localhost`. Direct server smoke test allocated `E310000000001` through `E310000000003`, rejected a fourth allocation, and reported remaining quantity `0`.
  - **RNC foundation:** Added non-DGII-dependent RNC/Cédula normalization and possible-length validation. Standalone unit tests passed for punctuation removal and 9/11-digit length handling. This explicitly does not claim checksum or taxpayer validation.
- [ ] **2.2** Integrate fiscal classifications, RNC normalization and validation, purchase and sales invoices, tax and withholding accounts, payment methods, goods/services classifications, credit/debit notes, and original-document references. Test accounting entries and rounding.
- [ ] **2.3** Implement applicable DGII reports: 606, 607, 608, 623, IR-17, IT-1, and Anexo A. Verify purpose, fields, periods, exact output formats, corrections, and totals against current official requirements. This work can proceed alongside Phase 3 after shared data contracts are fixed.

### Phase 3 — Outbound e-CF

**Depends on:** Items 2.1–2.2.

- [ ] **3.1** Add per-company test, certification, and production configuration; secure certificate and key provisioning, access, rotation, and expiry; and implement DGII authentication and the required XML signature profile using maintained established libraries. Redact secrets and disable production by default.
- [ ] **3.2** Generate and validate the required e-CF XML document types, notes, and RFCE documents, including schema versions, taxes, rounding, references, and unit mappings. Verify consumer thresholds and RFCE handling against current DGII rules rather than assuming example behavior is current.
- [ ] **3.3** Implement durable after-commit background submission, polling, retries with backoff, duplicate prevention, ambiguous-timeout recovery, status visibility, controlled reprocessing, and an access-controlled audit trail. Keep ERP accounting state distinct from DGII state.
- [ ] **3.4** Implement verified contingency, rejection, correction, and annulment workflows, plus required QR and security information and print formats.

### Phase 4 — Supplier exchange and reporting

**Depends on:** Phase 3.

- [ ] **4.1** Implement recipient lookup, document delivery, receipt acknowledgments, and commercial acceptance/rejection where required; preserve distinct DGII and recipient states.
- [ ] **4.2** Implement secure inbound e-CF reception, including authentication, certificate and signature verification, schema validation, replay protection, resource limits, duplicate detection, and reviewed draft Purchase Invoices. Securely generate required acknowledgments and commercial responses.
- [ ] **4.3** Complete and reconcile fiscal reports against accounting entries and electronic-document states. Add golden fixtures and validate exports against official examples or validators, including paper versus electronic reporting rules.

### Phase 5 — Remaining module parity

**Depends on:** Core data contracts; individual modules can proceed in parallel where appropriate.

- [ ] **5.1** Add optional DGII taxpayer/RNC synchronization with safe updates, secure downloads, monitoring, and stale-data handling.
- [ ] **5.2** Add a verified Dominican exchange-rate provider with explicit failure handling; do not silently fabricate fallback rates.
- [ ] **5.3** Implement applicable payroll and expense features using compatible HRMS components, including salary structures, holidays, commissions if applicable, TSS, and IR-3. Have statutory calculations and exports independently reviewed.
- [ ] **5.4** Assess POS, controlled imports, and QR/link-tracking features against actual source behavior. Implement applicable functionality without bypassing server-side fiscal controls, or document an explicit replacement or exclusion.

### Phase 6 — Certification and release

**Depends on:** All in-scope preceding work.

- [ ] **6.1** Run unit, integration, permissions, install/upgrade, concurrency, retry, duplicate/replay, XML/schema/signature, and multi-company tests. Validate accounting totals and report exports with representative fixtures.
- [ ] **6.2** Complete DGII sandbox and certification scenarios, including rejection, ambiguous timeouts, notes, consumer documents, contingency, and inbound/outbound exchange. Obtain required approvals and accounting sign-off before production release.
- [ ] **6.3** Deliver configuration, approved-range, certificate, monitoring, incident recovery, audit retention, backup/restore, and upgrade runbooks; document known gaps and perform a staged rollout.

## Decisions and open questions

- **Target:** Frappe/ERPNext 16.
- **Scope:** All applicable example modules, phased; accounting and e-CF first.
- **Historical data migration:** Master-data migration in scope; historical transactions excluded unless explicitly approved later.
- **Source reuse permissions and license compatibility:** **Authorized by owner (2026-12-22):** reuse/adapt `do_base`, `e-cf`, and supplied code. Final app license GPL v3; add NOTICE/provenance records.
- **ERPNext/HRMS scope:** ERPNext 16 plus matching HRMS 16 for payroll, TSS, IR-3, expenses, and statutory components.
- **Implementation scope:** Accounting/e-CF, payroll/expenses, and POS. Priority order is core foundation, NCF/e-NCF, DGII reports, outbound e-CF, and supplier exchange; proceed across bounded units.
- **DGII materials:** Current schemas, APIs, report layouts, certificates, and certification access were requested from the owner as workspace attachments. 0.4 remains blocked until supplied.

## Progress log

- **2026-12-22:** Completed item 0.1 repository/deployment establishment and preliminarily inventoried source modules.
- **2026-12-22:** Owner authorized reuse/adaptation of `do_base`, `e-cf`, and supplied code. Final app license selected: GPL v3 with a migration NOTICE. Master-data migration is in scope; historical transactions remain excluded.
- **2026-12-22:** Owner approved accounting/e-CF, payroll/TSS/IR-3/expenses, and POS scope. ERPNext 16 and matching HRMS 16 are installed and verified on `do.localhost`.
- **2026-12-22:** Added GPL-v3 metadata and migration NOTICE, and completed the baseline app installation. Item 1.1 is now in progress.
- **2026-12-22:** Added the first company-scoped `Dominican Republic Settings` DocType and production-disable validation. Direct Frappe server-context smoke validation passed. The standard test runner is currently blocked by an unrelated missing `Payment Gateway` fixture metadata, to be resolved in test infrastructure work.
- **2026-12-22:** Proceeding without DGII schemas, certificates, or keys. Added and migrated the ERPNext-native `NCF Range` DocType, then directly verified allocation, exhaustion, and remaining quantity.
- **2026-12-22:** Added RNC/Cédula formatting and common-length utilities with passing standalone unit tests. No DGII checksum or registry validation is asserted.
- **2026-12-22:** Added and migrated `Dominican Fiscal Document`, preserving separate accounting, fiscal workflow, and DGII states. Direct smoke tests passed for source records, duplicate fiscal-number rejection, and accepted/cancelled state separation.
- **Next action:** Complete item 2.1 low-range alerts and range cancellation/reconciliation, then map ERPNext Customer, Supplier, Sales Invoice, and Purchase Invoice fields for item 1.2.
