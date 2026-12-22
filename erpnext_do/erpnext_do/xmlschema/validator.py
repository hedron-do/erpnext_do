from pathlib import Path

from lxml import etree


XSD_DIR = Path(__file__).with_name("xsd")


def get_available_schemas():
	return sorted(
		path.stem for path in XSD_DIR.glob("*.xsd")
		if path.is_file() and path.stem != "test"
	)


def load_schema(schema_name):
	path = XSD_DIR / f"{schema_name}.xsd"
	if not path.is_file():
		raise ValueError(f"Unknown DGII XML schema: {schema_name}")
	return etree.XMLSchema(etree.parse(str(path)))


def validate_xml(xml, schema_name):
	"""Validate XML against a bundled reference XSD.

	The bundled schemas are historical/evidence references from the authorized
	e-CF module. They require source-version confirmation before certification.
	"""
	if isinstance(xml, str):
		xml = xml.encode("utf-8")
	parser = etree.XMLParser(resolve_entities=False, no_network=True)
	root = etree.fromstring(xml, parser=parser)
	schema = load_schema(schema_name)
	valid = schema.validate(root)
	return valid, str(schema.error_log) if not valid else ""
