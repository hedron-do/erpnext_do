import re


REFERENCE_ECF_DOCUMENT_CODES = frozenset({"31", "32", "33", "34", "41", "43", "44", "45", "46", "47"})


def normalize_rnc(value):
	"""Normalize Dominican RNC/Cédula formatting only.

	This intentionally does not claim DGII checksum or taxpayer validation.
	"""
	if value is None:
		return ""
	return re.sub(r"[^0-9]", "", str(value).strip())


def is_possible_rnc(value):
	"""Return True for common Dominican RNC/Cédula digit lengths only."""
	normalized = normalize_rnc(value)
	return len(normalized) in (9, 11)


def normalize_dominican_document_code(value):
	"""Normalize a two-digit fiscal document code without claiming official coverage."""
	if value is None:
		return ""
	raw = str(value).strip()
	if not re.fullmatch(r"[0-9]{2}", raw):
		return ""
	return raw


def normalize_dominican_fiscal_number(value):
	"""Normalize visible whitespace and uppercase for a NCF/e-NCF identifier."""
	if value is None:
		return ""
	return re.sub(r"\s+", "", str(value).strip()).upper()


def is_reference_ecf_document_code(value):
	"""Return whether a code is in the historical/reference e-CF module map only."""
	return normalize_dominican_document_code(value) in REFERENCE_ECF_DOCUMENT_CODES
