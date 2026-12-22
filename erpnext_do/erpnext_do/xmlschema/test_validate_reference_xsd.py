# SPDX-License-Identifier: GPL-3.0-only

from unittest import TestCase

from erpnext_do.erpnext_do.xmlschema.validator import get_available_schemas, load_schema


class TestReferenceXSD(TestCase):
	def test_expected_document_schemas_exist(self):
		available = set(get_available_schemas())
		for name in ("e-CF 31", "e-CF 32", "e-CF 34", "RFCE 32", "ACECF", "ANECF", "ARECF", "Semilla"):
			self.assertIn(name, available)

	def test_document_schemas_parse(self):
		for name in get_available_schemas():
			load_schema(name)
