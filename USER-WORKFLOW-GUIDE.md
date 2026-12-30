# Dominican Fiscal and Payroll User Workflow Guide

Status: development and training reference. No workflow below creates a certified DGII submission or statutory payroll filing.

## Sales and purchase invoice workflow

1. Enter the ERP business transaction normally.
2. Add the Dominican fiscal document code and fiscal number.
3. Set Customer/Supplier RNC/Cédula and taxpayer classification as applicable.
4. Set goods/services and ITBIS indicators only from an approved Company configuration.
5. Enter withholding values only when independently approved calculation and account rules exist.
6. Submit the ERP invoice normally.
7. Review the Dominican Fiscal Document and Dominican ECF Submission records.
8. Do not report the invoice as DGII-accepted unless an official transport/status record confirms it.

## Credit and debit notes

1. Start from the ERP-native return or debit/credit workflow.
2. Link the original fiscal number.
3. Record the Dominican adjustment kind for local reference only.
4. Review the resulting GL entries.
5. Do not assume the historical 33/34 mapping is a final DGII rule.

## Supplier e-CF review

1. Receive and attach the XML to Dominican Supplier ECF.
2. Confirm the XML is private and no public file copy exists.
3. Run reference XSD validation.
4. Review validation status, RNC/e-NCF, and duplicate protection.
5. Create a draft Purchase Invoice if validation succeeds.
6. Review the invoice without submitting or posting it.
7. Record commercial acceptance/rejection locally only if authorized.
8. Do not describe the local response as a sent DGII or recipient acknowledgement.

## Reference report review

Use DGII 606/607/608/623 reports for internal reconciliation only unless official layouts and certification are independently completed.

Review:

- Period and Company
- RNC/Cédula
- Fiscal number
- ERP voucher reference
- Accounting, fiscal, and DGII state separation
- Original fiscal reference

## Payroll review

1. Keep Dominican TSS/IR-3 calculations disabled.
2. Use Employee RNC/Cédula, affiliate, and taxpayer-number fields as reference identifiers.
3. Use TSS/IR-3 reports only for internal mapping review.
4. Do not treat zero or blank statutory amounts as calculated payroll.
5. Escalate holiday, commission, expense, and statutory-account questions for independent approval.

## End-of-period checklist

- Reconcile ERP totals with reference reports.
- Record unresolved official-layout differences.
- Confirm no unsupported local state was presented as DGII acceptance.
- Confirm no reference withholding or payroll amount was posted as statutory.
- Escalate certificates, transport, signatures, and official evidence before production activation.
