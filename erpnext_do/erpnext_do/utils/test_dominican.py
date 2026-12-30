from unittest import TestCase

from erpnext_do.erpnext_do.utils.dominican import (
	is_possible_rnc,
	is_reference_ecf_document_code,
	normalize_dominican_document_code,
	normalize_dominican_fiscal_number,
	normalize_rnc,
)


class TestDominicanIdentifiers(TestCase):
	def test_normalizes_rnc(self):
		self.assertEqual(normalize_rnc(" 1-23-45678-9 "), "123456789")

	def test_accepts_only_common_lengths(self):
		self.assertTrue(is_possible_rnc("123-45678-9"))
		self.assertFalse(is_possible_rnc("123"))

	def test_normalizes_fiscal_number_and_document_code(self):
		self.assertEqual(normalize_dominican_fiscal_number(" e31-0000000001 "), "E31-0000000001")
		self.assertEqual(normalize_dominican_document_code("31"), "31")
		self.assertEqual(normalize_dominican_document_code(" 3A1 "), "")
		self.assertEqual(normalize_dominican_document_code("31-"), "")

	def test_reference_ecf_code_recognition_is_explicitly_limited(self):
		self.assertTrue(is_reference_ecf_document_code("31"))
		self.assertTrue(is_reference_ecf_document_code("47"))
		self.assertFalse(is_reference_ecf_document_code("01"))
		self.assertFalse(is_reference_ecf_document_code("999"))
