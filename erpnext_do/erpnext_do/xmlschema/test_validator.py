from pathlib import Path

from erpnext_do.erpnext_do.xmlschema.validator import get_available_schemas, load_schema, validate_xml


EXPECTED_SCHEMAS = {
	"ACECF", "ANECF", "ARECF", "RFCE 32", "Semilla",
	"e-CF 31", "e-CF 32", "e-CF 33", "e-CF 34", "e-CF 41",
	"e-CF 43", "e-CF 44", "e-CF 45", "e-CF 46", "e-CF 47",
}


def test_reference_schemas_are_available():
	available = set(get_available_schemas())
	assert EXPECTED_SCHEMAS <= available


def test_reference_schemas_load():
	for name in EXPECTED_SCHEMAS:
		load_schema(name)


def test_semilla_validation_rejects_malformed_xml():
	valid, error = validate_xml("<wrong/>", "Semilla")
	assert not valid
	assert error
