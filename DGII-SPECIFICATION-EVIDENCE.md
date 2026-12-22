# DGII Specification Evidence — Authorized e-CF Module

Evidence date: 2026-12-22

Source: `/home/ubuntu/examples/e-cf/e-cf` and its bundled XSD assets.

## Bundled reference assets

- E-CF 31, 32, 33, 34, 41, 43, 44, 45, 46, and 47 XSD files.
- RFCE 32 XSD.
- ACECF commercial acceptance XSD.
- ANECF range cancellation XSD.
- ARECF receipt acknowledgement XSD.
- Semilla authentication seed XSD.

## Document types recorded

31, 32, 33, 34, 41, 43, 44, 45, 46, and 47.

## Endpoint fragments recorded

- Seed: `/autenticacion/api/autenticacion/semilla`
- Validate seed: `/autenticacion/api/autenticacion/validarsemilla`
- Reception: `/recepcion/api/facturaselectronicas`
- Consumer reception: `/recepcionfc/api/recepcion/ecf`
- Track ID status: `/consultatrackids/api/trackids/consulta`
- Result status: `/consultaresultado/api/consultas/estado`
- Directory lookup/listing endpoints

## Signature profile from module

- XMLSigner
- Canonical XML 1.0
- P12/PFX certificate loading
- SignatureValue and FechaHoraFirma extraction for QR/security code data

## Usage rule

These are historical implementation-reference assets from the authorized repository. They are not proof of current DGII compliance. Schema versions, endpoint behavior, enumeration rules, thresholds, signatures, certificates, and certification scenarios must be verified against current official DGII specifications before release.

No certificate, private key, password, token, or live credential was copied into the app.
