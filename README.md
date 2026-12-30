### Erpnext Do

.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app erpnext_do
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/erpnext_do
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

GPL-3.0-only. Adapted source provenance and ownership notices are recorded in `NOTICE`.

### Dominican Republic Status

This app provides ERPNext mappings and reference scaffolding for Dominican accounting, fiscal documents, DGII reports, and supplier e-CF workflows. It is not a certified production implementation.

Before enabling localization:

1. Configure a Company and enable the Dominican Republic Settings record for that Company.
2. Use a Dominican RNC/Cédula consistently in Company, Customer, and Supplier records. RNC/Cédula handling currently validates common digit lengths only; it does not perform checksum or registry validation.
3. Configure approved fiscal document codes and NCF/e-NCF ranges. Range allocation does not replace DGII approval.
4. Keep `Enable Production` disabled until DGII certification, certificate review, signing, and live transport sign-off are complete.
5. Treat DGII 606/607/608/623 reports as internal reference reports, not official export layouts.
6. Treat bundled XSD and historical endpoint mappings as reference evidence only; verify current schemas and API contracts before use.

Official withholding, tax-account, rounding, report-layout, signing, transport, replay, and supplier acknowledgement behavior remains pending independent statutory review.

See `DEPLOYMENT-RUNBOOK.md` for staged install, upgrade, verification, rollback, backup, and production-blocker procedures.

See `OPERATIONS-MANUAL.md` for administrator workflows and `USER-WORKFLOW-GUIDE.md` for fiscal, supplier, report, and payroll user procedures.
