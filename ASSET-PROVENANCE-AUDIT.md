# Public Asset and Schema Review

Review date: 2026-12-29

## Scope

- ERP public assets
- HRMS public assets
- XML/XSD artifacts
- Script reports and sample fixtures
- Translations and templates

## Findings

- Both app `public/` directories contain only `.gitkeep`; no deployed logo, JavaScript, CSS, or other public artifact currently asserts a Dominican production asset.
- The ERP app bundles 15 named reference XSD assets plus `test.xsd`: E-CF 31/32/33/34/41/43/44/45/46/47, RFCE 32, ACECF, ANECF, ARECF, and Semilla. These assets are identified as historical/authorized reference evidence, not current DGII certification evidence.
- `xmlschema/validator.py` explicitly describes bundled schemas as historical/evidence references and requires source-version confirmation before certification.
- Supplier e-CF validation is allowed to use reference XSD validation only; authentication, signature verification, replay nonce/resource controls, and official transport remain blocked.
- DGII 606/607/608/623 and HRMS TSS/IR-3 reports are explicitly named or documented as reference reports and use zero/disabled statutory amounts where no official rule exists.
- Holiday, commission, expense, and payroll fixtures are explicitly reference-only or disabled and contain no claimed official calendar, threshold, formula, or statutory accounting treatment.
- Template and translation directories contain no additional Dominican statutory image, legal text, or production-only asset identified in the current repository inventory.
- No private key, password, DGII credential, or live certificate was found in the app assets. The production certificate field is an attachment workflow only.

## Production suitability

The following assets may be used only as development/reference evidence:

- Bundled historical XSD schemas
- DGII 606/607/608/623 reference reports
- Dominican TSS/IR-3 reference reports
- Holiday/payroll/commission/expense fixture helpers
- Historical e-CF endpoint/document-code mappings

Before release, each asset must be compared with current official source versions and independently approved. Existing `test.xsd` and test fixtures must not be presented as official DGII samples or certification evidence.

## Privacy and provenance

- Reference XML schemas and source mappings are preserved from the authorized supplied modules and documented in `DGII-SPECIFICATION-EVIDENCE.md`.
- The app contains no copied live certificate/private-key material.
- Fixture identifiers and examples are synthetic and must remain identifiable as tests or references.
