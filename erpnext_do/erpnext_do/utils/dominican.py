import re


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
