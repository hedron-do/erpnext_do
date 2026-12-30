# Dominican ERPNext Deployment and Rollback Runbook

Status: development and staging procedure only. Production enablement requires DGII/DT/statutory certification and approved credentials.

## Supported stack

- Frappe 16
- ERPNext 16
- HRMS 16
- `erpnext_do`
- `hrms_do`
- MariaDB 10.11.x
- Python 3.14-compatible Bench environment

## Pre-deployment checks

1. Confirm the release commit and branch for every app.
2. Confirm Frappe, ERPNext, HRMS, `erpnext_do`, and `hrms_do` versions and app dependencies.
3. Back up the database and private files.
4. Export a staging copy and restore it before production.
5. Confirm Dominican localization is disabled for production until statutory and DGII sign-off.
6. Confirm no live certificate, private key, credential, or transport secret is stored in Git.
7. Confirm reference DGII reports are labeled and not used as official declarations.
8. Confirm TSS/IR-3, holiday, commission, and withholding behavior remains disabled until approved.

## Installation

```bash
cd <bench-root>
bench get-app <erpnext_do-repository> --branch version-16
bench get-app <hrms_do-repository> --branch version-16
bench --site <site> install-app erpnext_do
bench --site <site> install-app hrms_do
bench --site <site> migrate
bench --site <site> clear-cache
```

Install `erpnext_do` before `hrms_do`. Confirm ERPNext and HRMS are installed first.

## Upgrade

1. Stop or drain scheduled submission work if local queue operations are active.
2. Create a database backup and private-file backup.
3. Put the deployment in maintenance mode if required.
4. Update app branches or release tags.
5. Run `bench update --pull --patch --build --requirements` or the organization-approved Bench upgrade procedure.
6. Run `bench --site <site> migrate`.
7. Run `bench --site <site> clear-cache`.
8. Run standalone and live fixture suites.
9. Verify custom fields, reports, DocTypes, hooks, and installed app inventory.
10. Smoke-test reference reports and queue behavior with no live network transport.
11. Return the site to normal service and monitor logs.

## Required post-migration verification

- `bench --site <site> list-apps` includes `frappe`, `erpnext`, `hrms`, `erpnext_do`, and `hrms_do`.
- Dominican invoice custom fields exist.
- Dominican Supplier ECF acknowledgement fields exist.
- Dominican ECF Submission audit fields exist.
- DGII 606/607/608/623 reports execute without network transport.
- TSS/IR-3 reference reports return disabled or zero statutory amounts.
- Production settings remain disabled.
- No unexpected public/private file changes occurred.

## Rollback

1. Stop scheduled jobs and worker processing.
2. Restore the pre-upgrade database backup.
3. Restore private files and public assets as required.
4. Revert app repositories to the verified release commit/tag.
5. Rebuild assets and run `bench --site <site> migrate` if required by the restored framework version.
6. Run `bench --site <site> clear-cache`.
7. Verify app inventory and record counts.
8. Verify submitted and queued fiscal records for duplicate or partial changes.
9. Resume workers only after the restored system passes smoke tests.

Do not roll back only the database or only the app code; record and restore the coordinated release package.

## Production blockers

- Independent RNC/checksum and registry validation.
- Verified withholding statutes and tax-account posting.
- Official credit/debit and rounding rules.
- DGII report layouts and certification evidence.
- Live certificate/signature, endpoint, polling, timeout, and Track ID contracts.
- Supplier recipient/authentication/acknowledgment contracts.
- Independent TSS/IR-3/holiday/payroll sign-off.
